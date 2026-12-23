"""Kişi 1 – yelken alanı, direk konumu, devrilme ve baş batma analizi (Aşama 1).
Çalıştırma:  python detay/yelken/analiz.py      Çıktı: sonuc.json, yelken_acisi.csv
Fizik: app.py. Mekanik girdiler: Kişi 2, detay/mekanik/direk_bumba.md."""
import csv, json, math, os
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from cozucu import app, np, duz, en_dar_aci

BURASI = os.path.dirname(os.path.abspath(__file__))
KT, G = app.KT2MS, app.G
# --- Kişi 2'nin CAD ölçüleri (z = 0 iskelet üstü) ---
M = app.Params().mass        # kg, 50 kg tekne (batarya dahil, Kişi 2) + 2,4 kg direk, bumba ve yelken (Kişi 3)
T = 0.142                    # m, bu kütlede su çekimi (ortak plan, CAD hacminden)
Z_SU = -(0.270 - T)          # m, su hattı; kaideden iskelete 270 mm
Z_YELKEN_ALTI = 0.190        # m, basınç merkezi 0,667 − 1,43/3 (A seçeneği); B seçeneğinde +0,03
FRIBORD = 0.200 - T              # m, sudan güverte kenarının altına
X_DIREK = 0.27               # m, öndeki enine kiriş
ALANLAR = {0.35: (1.17, 0.60), 0.40: (1.23, 0.65), 0.50: (1.43, 0.70), 0.60: (1.60, 0.75), 0.75: (1.88, 0.80)}

NOMINAL = (list(app._SOFT_A), list(app._SOFT_CL), list(app._SOFT_CD))
EGRI = {
    "nominal": NOMINAL,
    # esnek windsurf yelkeni, 8 m/s: CLmax 0,96 / 1,22 = 0,79 (Zhang 2025); sürükleme düşürülmedi (kötümser)
    "dusuk": (NOMINAL[0], [0.79 * c for c in NOMINAL[1]], NOMINAL[2]),
    # repodaki eski eğri; CLmax 1,40, ORC 2026 ana yelken tablosunun 1,35–1,43'üne yakın
    "yuksek": ([8, 15, 22, 30, 45, 60, 90], [0, 1.15, 1.40, 1.30, 1.00, 0.65, 0.0],
               [0.10, 0.15, 0.25, 0.40, 0.75, 1.00, 1.25]),
}


def kol(luff, ek=0.0):
    """Basınç merkezi (ön kenarın 1/3'ü) ile yanal direnç merkezi (T/2) arası dikey kol."""
    return Z_YELKEN_ALTI + ek + luff / 3 - Z_SU + T / 2


def tekne(S, x=X_DIREK, ek=0.0):
    luff, foot = ALANLAR[S]
    return replace(app.Params(), A_soft=S, boom_len=foot, x_mast=x, h_CE=kol(luff, ek))


def _is(a):
    """Bir (eğri, alan, direk, rüzgâr, açı) noktası; h = "dar" ise düz gidilebilen en dar açı."""
    ad, S, x, tws, h = a
    for hedef, kaynak in zip((app._SOFT_A, app._SOFT_CL, app._SOFT_CD), EGRI[ad]):
        hedef[:] = kaynak
    # Trim tablosu önbelleği Params değerleriyle anahtarlanır; hesaba girmeyen zeta_deg eğriyi ayırt eder.
    p = replace(tekne(S, x), zeta_deg=45.0 + 1e-3 * list(EGRI).index(ad))
    return en_dar_aci(tws, p) if h == "dar" else duz(h, tws, p)


def duran(S, tws, ek=0.0):
    """Duran tekneye hamle: yelken en çok kuvvet veren açıda, 'yüksek' eğri + gövdenin rüzgâr direnci.
    Kuvvetin tamamı tek yönde (yana → devrilme, öne → baş batması) sayılır; güvenli taraftadır."""
    q = 0.5 * app.RHO_AIR * (tws * KT) ** 2
    A, CL, CD = EGRI["yuksek"]
    cn = max(float(np.hypot(np.interp(a, A, CL), np.interp(a, A, CD))) for a in range(8, 91))
    F = q * (S * cn + app.Params().CDA_windage)
    return F, F * kol(ALANLAR[S][0], ek)


def kural(beta):
    """Bumba açısı kuralı: yelken 15–18° hücum açısında tutulur, 90°'de sınırlanır."""
    return float(min(90, max(0, beta - (15 if beta <= 60 else 18))))


def rm(kg):
    return replace(app.Params(), mass=kg).righting_moment


def boyuna(kg=0.25):
    """Su hattı düzleminden boyuna doğrultma katsayısı (N·m/rad) ve pruvanın yüzme merkezine uzaklığı.
    Plan biçimi CAD'den: pruvada R 445 mm yay (ilk 350 mm), sonrası sabit genişlik 0,326 m. kg: ağırlık
    merkezinin kaideden yüksekliği, VARSAYIM."""
    B, L = 0.326, 1.097
    x = np.linspace(0, L, 2001)
    y = np.where(x < 0.35, np.sqrt(np.clip(0.445 ** 2 - (0.35 - x) ** 2, 0, None)) - (0.445 - B / 2), B / 2).clip(0)
    ig = lambda f: float(((f[1:] + f[:-1]) / 2 * np.diff(x)).sum())
    A = 2 * ig(2 * y); xf = 2 * ig(2 * y * x) / A
    I = 2 * ig(2 * y * (x - xf) ** 2)
    kb = 0.62 * T                       # dolgun V kesit için yaklaşık yüzdürme merkezi, VARSAYIM
    return app.RHO_WATER * G * I - M * G * (kg - kb), xf, A


def main():
    acilar = list(range(45, 166, 15))
    isler = [("nominal", S, X_DIREK, t, h) for S in ALANLAR for t in (5, 10, 15) for h in acilar + ["dar"]]
    isler += [(e, S, X_DIREK, 10, h) for e in ("dusuk", "yuksek") for S in (0.50, 0.60) for h in acilar + ["dar"]]
    isler += [("nominal", S, x, 10, h) for S in (0.50, 0.60) for x in (0.12, 0.20, 0.33) for h in acilar]
    with ProcessPoolExecutor() as ex:
        R = dict(zip(isler, ex.map(_is, isler, chunksize=9)))
    K, xf, Aw = boyuna()
    RM = app.Params().righting_moment
    s = {"RM": RM, "K_boyuna": K, "xf": xf, "Aw": Aw, "alan": {}, "egri": {}, "direk": {}}
    for S, (luff, foot) in ALANLAR.items():
        o = {"luff": luff, "foot": foot, "kol": kol(luff), "kol_B": kol(luff, 0.03), "AR": luff ** 2 / S}
        for t in (5, 10, 15):
            r = {h: R["nominal", S, X_DIREK, t, h] for h in acilar}
            g = [v for v in r.values() if v]
            hiz = max(g, key=lambda v: v["kt"])
            fx = max(v["Fx"] for v in g)
            o[t] = dict(hiz={h: v and round(v["kt"], 2) for h, v in r.items()}, enhizli=hiz["kt"], dar=R["nominal", S, X_DIREK, t, "dar"],
                        HM=max(v["HM"] for v in g), HM_oran=max(v["HM"] for v in g) / RM, Fx=fx,
                        dumen=max(abs(v["dumen"]) for v in g),
                        bas_mm=1000 * fx * kol(luff) / K * xf)
        o["duran"] = {t: dict(zip(("F", "HM"), duran(S, t))) for t in (10, 15, 20, 25)}
        o["sinir_kutle"] = {m: 10 * math.sqrt(rm(m) / duran(S, 10)[1]) for m in (50, 52.4, 55, 60)}
        o["bas_duran_mm"] = {t: 1000 * duran(S, t)[1] / K * xf for t in (10, 15, 18, 20, 25)}
        o["sinir_bas_kt"] = 10 * math.sqrt(FRIBORD * K / xf / duran(S, 10)[1])
        o["yuk25"] = 0.5 * app.RHO_AIR * (25 * KT) ** 2 * S * math.hypot(1.40, 0.25)
        o["sinir_duran_kt"] = 10 * math.sqrt(RM / duran(S, 10)[1])
        o["sinir_duran_B_kt"] = 10 * math.sqrt(RM / duran(S, 10, 0.03)[1])
        s["alan"][S] = o
    for e in EGRI:
        for S in (0.50, 0.60):
            r = {h: R[e, S, X_DIREK, 10, h] for h in acilar}
            s["egri"][f"{e}_{S}"] = dict(dar=R[e, S, X_DIREK, 10, "dar"], hiz={h: v and round(v["kt"], 2) for h, v in r.items()})
    for x in (0.12, 0.20, 0.27, 0.33):
        for S in (0.50, 0.60):
            s["direk"][f"{x}_{S}"] = {h: (lambda v: v and [round(v["dumen"], 1), round(v["kt"], 2)])(R["nominal", S, x, 10, h]) for h in acilar}
    # Kişi 3 için yelken açısı tablosu. En iyi açı 110° sonrasında birkaç kez sıçrar (düz tepe); servo için
    # sıçramasız kural kullanılır, itki kaybı tabloda.
    p = tekne(0.50)
    b, d = app._opt_trim_table("soft", p)
    def itki(x, aci):
        r = math.radians(x)
        return app.sail_forces(-np.array([math.cos(r), math.sin(r)]), -aci, "soft", p)["Fx"]
    with open(os.path.join(BURASI, "yelken_acisi.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["gorunur_ruzgar_acisi_deg", "bumba_acisi_deg", "en_iyi_aci_deg", "itki_kaybi_yuzde"])
        for x in range(25, 181, 5):
            en = float(np.interp(x, b, d)); ku = kural(x)
            w.writerow([x, ku, round(en, 1), round(max(0.0, 100 * (1 - itki(x, ku) / itki(x, en))), 1)])
    # en iyi rüzgâr üstü (VMG) açısı, 0,50 m², 10 kt
    ince = [(e, 0.50, X_DIREK, 10, h) for e in EGRI for h in range(42, 67, 2)]
    with ProcessPoolExecutor() as ex:
        Q = dict(zip(ince, ex.map(_is, ince, chunksize=5)))
    s["vmg"] = {e: max((round(v["kt"] * math.cos(math.radians(k[4])), 2), k[4], round(v["kt"], 2))
                       for k, v in Q.items() if k[0] == e and v) for e in EGRI}
    s["bumba_twa"] = {t: {h: round(float(R["nominal", 0.50, X_DIREK, t, h]["bumba"]), 1) for h in acilar} for t in (5, 10, 15)}
    s["cozum_0.5"] = {t: {h: {k: round(float(v), 3) for k, v in R["nominal", 0.50, X_DIREK, t, h].items()} for h in acilar} for t in (5, 10, 15)}
    json.dump(s, open(os.path.join(BURASI, "sonuc.json"), "w"), indent=1, ensure_ascii=False, default=float)
    return s


if __name__ == "__main__":
    s = main()
    print("RM %.0f  boyuna K %.0f N·m/rad  xf %.3f" % (s["RM"], s["K_boyuna"], s["xf"]))
    for S, o in s["alan"].items():
        print(f"\nS={S} kol={o['kol']:.3f} AR={o['AR']:.2f} duran sınır {o['sinir_duran_kt']:.1f} kt (B {o['sinir_duran_B_kt']:.1f})", {t: round(v['F']) for t, v in o['duran'].items()}, {t: round(v['HM']) for t, v in o['duran'].items()})
        for t in (5, 10, 15):
            v = o[t]; print(f"  {t} kt dar={v['dar'] and round(v['dar'],1)} max={v['enhizli']:.2f} HM/RM={v['HM_oran']:.2f} Fx={v['Fx']:.1f} dümen={v['dumen']:.1f} baş={v['bas_mm']:.0f}mm", v["hiz"])
        print("  kütle", o["sinir_kutle"], "baş duran", o["bas_duran_mm"], "baş sınırı", o["sinir_bas_kt"], "25 kt yük", o["yuk25"])
    print(s["vmg"], s["bumba_twa"])
    print(); [print(k, v) for k, v in s["egri"].items()]; [print(k, v) for k, v in s["direk"].items()]
