"""Görev 2.3 – v1 yelken ve tekneyle hız, direnç, devrilme ve rüzgâr üstü ilerleme analizi.
Çalıştırma:  python detay/yelken/v1_analiz.py     Çıktı: v1_sonuc.json, v1_hiz.png, v1_direnc.png
Fizik app.py'den; düz giden teknenin dengesi cozucu.duz, devrilme ve baş batması analiz.py yöntemiyle."""
import json, math, os, sys
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from cozucu import V1, app, np, duz, en_dar_aci
import analiz

BURASI = os.path.dirname(os.path.abspath(__file__))
KT, P = app.KT2MS, V1                      # v1: 0,50 m², 52,4 kg, kol 0,91 m
RUZGAR, ACI = (5, 10, 15, 18), (45, 55, 60, 75, 90, 105, 120, 135, 150, 165)
KUTLE = (50.0, 52.4, 55.0, 60.0)
CR = (0.004, 0.010, 0.020)                 # artık direnç katsayısı: simülasyondaki değer ve iki kötümser deneme
VINC = (4, 6, 8, 10, 12, 15, 20)           # °/s


def direnc(V, lam, dumen, h, tws, p):
    """Düz giden teknede direnç bileşenleri (N), app.body_forces formülleriyle."""
    b = app.body_forces(V * math.cos(lam), V * math.sin(lam), 0.0, h, tws, math.radians(dumen), "opt", 0, "soft", p)
    q = 0.5 * app.RHO_WATER * V * V
    sur = q * (1 + p.form_k) * app.friction_coeff(V, p) * p.S_wet
    art = q * p.C_R * p.S_wet
    CL = p.CLa_hull * math.sin(lam) * abs(math.cos(lam))
    ind = q * p.A_hull_lat * CL ** 2 / (math.pi * p.AR_hull)
    return dict(surtunme=sur, artik=art, yan_kayma=ind, dumen=-b["X_r"], itki=b["Fx"])


def polar(a):
    tws, h, cr = a
    p = replace(P, C_R=cr)
    if h == "dar":
        return en_dar_aci(tws, p)
    r = duz(h, tws, p)
    if r:
        r = {k: float(v) for k, v in r.items()}
        r["direnc"] = direnc(r["V"], math.radians(r["lam"]), r["dumen"], h, tws, p)
        r["Fr"] = r["V"] / math.sqrt(app.G * P.L)
    return r


def zikzak(a):
    """200 m rüzgâr üstündeki noktaya tramolayla gidiş (app.simulate_tack)."""
    tws, vinc, B, tmax = a
    tk = app.Tacker(twa_up=55.0, motor=0.0, sheet_rate=float(vinc))
    ap = app.Autopilot(rud_max=app.RUD_MAX_BOAT, kd_h=0.8)      # v1 raporundaki sönüm; varsayılan artık 1.2
    rt = app.tack_start((0, 0), (0, B), 55, tws, "opt", 0, "soft", P, tk)
    tk = replace(tk, t_max=tmax or app.tack_time_limit(rt["L"], rt["V_up"]))
    r = app.simulate_tack(rt, tk, ap, tws, "opt", 0, "soft", P)
    ev, sure = r["events"], []
    for i, e in enumerate(ev):
        if e[1] == 2:
            s = next((q for q in ev[i + 1:] if q[1] <= 1), None)
            if s:
                sure.append(s[0] - e[0])
    yol = float(np.hypot(np.diff(r["x"]), np.diff(r["y"])).sum())
    return dict(varis=r["status"] == "reached", t=r["t_end"], tramola=r["n_tack"], takilma=r["n_irons"], yol=yol,
                sure=float(np.mean(sure)) if sure else None, vmg=(B - tk.arrive) / r["t_end"] / KT,
                V_up=rt["V_up"] / KT, geri=float(-r["u"].min() / KT))


def devrilme():
    ek = P.h_CE - analiz.kol(1.43)         # v1'de basınç merkezi rapordakinden bu kadar yukarıda
    K, xf, _ = analiz.boyuna()
    o = dict(kol=P.h_CE, RM={m: analiz.rm(m) for m in KUTLE}, duran={}, bas_mm={})
    for t in (10, 15, 18, 20, 25):
        F, HM = analiz.duran(0.50, t, ek)
        o["duran"][t] = dict(F=F, HM=HM, oran=HM / analiz.rm(52.4))
        o["bas_mm"][t] = 1000 * HM / K * xf
    HM10 = analiz.duran(0.50, 10, ek)[1]
    o["sinir_kt"] = {m: 10 * math.sqrt(analiz.rm(m) / HM10) for m in KUTLE}
    o["bas_sinir_kt"] = 10 * math.sqrt(analiz.FRIBORD * K / xf / HM10)
    return o


def main():
    isler = [(t, h, CR[0]) for t in RUZGAR for h in ACI + ("dar",)] + [(t, h, c) for c in CR[1:] for t in (10, 15) for h in ACI]
    zz = [(t, 15, 200, None) for t in RUZGAR] + [(t, v, 60, 400.0) for t in (10, 15, 18) for v in VINC]
    with ProcessPoolExecutor() as ex:
        Z = ex.map(zikzak, zz)
        R = dict(zip(isler, ex.map(polar, isler, chunksize=3)))
        Z = dict(zip(zz, Z))
    s = dict(polar={t: {h: R[t, h, CR[0]] for h in ACI} for t in RUZGAR}, dar={t: R[t, "dar", CR[0]] for t in RUZGAR},
             CR={c: {t: {h: (lambda v: v and v["kt"])(R[t, h, c]) for h in ACI} for t in (10, 15)} for c in CR},
             devrilme=devrilme(), zikzak={t: Z[t, 15, 200, None] for t in RUZGAR},
             vinc={t: {v: Z[t, v, 60, 400.0] for v in VINC} for t in (10, 15, 18)})
    s["seyir_HM"] = {t: max(v["HM"] for v in s["polar"][t].values() if v) for t in RUZGAR}
    json.dump(s, open(os.path.join(BURASI, "v1_sonuc.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False, default=float)
    return json.loads(json.dumps(s, default=float))


def grafikler(s):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    INK, MUT, GRD = "#191919", "#666666", "#e4e4e4"
    C = ["#257de0", "#f47230", "#00b894", "#f2a600"]
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.edgecolor": GRD, "axes.labelcolor": MUT, "xtick.color": MUT,
                         "ytick.color": MUT, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                         "grid.color": GRD, "grid.linewidth": .6, "axes.axisbelow": True})
    v = lambda x, d=1: f"{x:.{d}f}".replace(".", ",")
    # 1) hız: sıralı tek renk (rüzgâr hızı bir büyüklük)
    f, ax = plt.subplots(figsize=(7.4, 4.3), constrained_layout=True)
    for t, c in zip(RUZGAR, ("#84b9f3", "#338ced", "#1b64be", "#0e3d7e")):
        q = [(h, s["polar"][str(t)][str(h)]["kt"]) for h in ACI if s["polar"][str(t)][str(h)]]
        ax.plot(*zip(*q), color=c, lw=2, marker="o", ms=5)
        ax.text(q[-1][0] + 2, q[-1][1], f"{t} kt rüzgâr", va="center", fontsize=9, color=INK)
    FR = 0.40 * math.sqrt(app.G * P.L) / KT
    ax.axhspan(FR, 5.8, color="#efefef", lw=0, zorder=0)
    ax.text(43, 5.62, "Gri bölge: Froude 0,40 üstü, hızlar iyimser", va="top", fontsize=9, color=MUT)
    ax.set(xlabel="Gerçek rüzgâr açısı (°)", ylabel="Tekne hızı (kt)", xlim=(42, 188), ylim=(0, 5.8), xticks=range(45, 166, 15))
    ax.set_title("v1: düz giden teknenin hızı (0,50 m², 52,4 kg)", loc="left", fontsize=11)
    f.savefig(os.path.join(BURASI, "v1_hiz.png"), dpi=170); plt.close(f)
    # 2) direnç bileşenleri, 10 kt
    f, ax = plt.subplots(figsize=(7.4, 3.6), constrained_layout=True)
    acilar = (55, 90, 135); y = range(len(acilar)); sol = np.zeros(len(acilar))
    for (k, ad), c in zip((("surtunme", "Sürtünme"), ("artik", "Artık (dalga)"), ("yan_kayma", "Yan kayma"), ("dumen", "Dümen")), C):
        w = np.array([s["polar"]["10"][str(h)]["direnc"][k] for h in acilar])
        ax.barh(y, w, left=sol, height=.5, color=c, edgecolor="#ffffff", lw=2, label=ad)
        for yy, a, b in zip(y, sol, w):
            if b > .35:
                ax.text(a + b / 2, yy + .33, v(b), ha="center", va="bottom", fontsize=9, color=INK)
        sol += w
    ax.set(yticks=list(y), yticklabels=[f"{h}°  ({v(s['polar']['10'][str(h)]['kt'])} kt)" for h in acilar], xlabel="Direnç (N)", ylim=(-.5, 2.75))
    ax.grid(axis="y", visible=False)
    ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(.5, -.2), fontsize=9)
    ax.set_title("v1: su direncinin bileşenleri, 10 kt rüzgâr", loc="left", fontsize=11)
    f.savefig(os.path.join(BURASI, "v1_direnc.png"), dpi=170); plt.close(f)


if __name__ == "__main__":
    s = main(); grafikler(s)
    for t in RUZGAR:
        q = s["polar"][str(t)]
        print(t, "kt dar", s["dar"][str(t)], {h: r and (round(r["kt"], 2), round(r["dumen"], 1), round(r["lam"], 1), round(r["HM"], 1), round(r["Fr"], 2)) for h, r in q.items()})
    print("direnç", {h: {k: round(x, 2) for k, x in s["polar"]["10"][h]["direnc"].items()} for h in ("55", "90", "135")})
    print("CR", {c: {t: {h: x and round(x, 2) for h, x in d.items()} for t, d in q.items()} for c, q in s["CR"].items()})
    print("devrilme", json.dumps(s["devrilme"], ensure_ascii=False)); print("seyir HM", s["seyir_HM"])
    for t, z in s["zikzak"].items(): print("zikzak", t, z)
    for t, q in s["vinc"].items(): print("vinç", t, {v: (z["varis"], round(z["t"]), z["takilma"]) for v, z in q.items()})
