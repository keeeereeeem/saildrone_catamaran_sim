"""v2 yelken donanımı kontrolü (0,75 m², 55,2 kg): hız, dümen, devrilme, baş batması ve tramola; v1 ile yan yana.
Çalıştırma:  python detay/yelken/v2_kontrol.py      Çıktı: v2_sonuc.json
Gövde değerleri Sail_Boat_Katamaran_red_v2.SLDASM yüzeyinden, 55,2 kg'da."""
import json, math, os
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, replace
from cozucu import V1, app, np, duz, en_dar_aci
import analiz

KT, G = app.KT2MS, app.G
V2 = app.Params()                                              # motor suda, pervane kilitli
MOTOR = {"yok": 0.0, "serbest": 0.009, "kilitli": 0.020}        # m², CD·A TAHMİN (alanlar CAD'den)
TEKNE = {"v1": V1, "v1_55.2kg": replace(V1, mass=55.2, hull_B=0.330, Cb=0.515), **{"v2_motor_" + k: replace(V2, CDA_motor=c) for k, c in MOTOR.items()}}
RUZGAR, ACI = (5, 10, 13.6), (45, 50, 55, 60, 75, 90, 105, 120, 135, 150, 165)      # 13,6 kt = 7 m/s
KG = 0.25                                                     # m, ağırlık merkezinin kaideden yüksekliği, VARSAYIM
GOVDE = {"v1": (0.0564, 0.597, 0.142), "v2": (0.0567, 0.597, 0.1475)}   # su hattı düzleminin I (m4), merkezi (m), T (m)


def hesap(a):
    ad, t, h = a
    p = TEKNE[ad]
    if h == "dar":
        return en_dar_aci(t, p)
    r = duz(h, t, p)
    return r and {k: round(float(r[k]), 3) for k in ("kt", "dumen", "lam", "HM", "Fx", "Fy")}


def hamle(p, t):
    """Duran tekneye hamle (analiz.duran yöntemi, güvenli taraf: CL en çok 1,40)."""
    A, CL, CD = analiz.EGRI["yuksek"]
    cn = max(float(np.hypot(np.interp(x, A, CL), np.interp(x, A, CD))) for x in range(8, 91))
    F = 0.5 * app.RHO_AIR * (t * KT) ** 2 * (p.A_soft * cn + p.CDA_windage)
    return F, F * p.h_CE


def devrilme(ad):
    p = {"v1": V1, "v2": V2}[ad]; I, xf, T = GOVDE[ad]
    K = app.RHO_WATER * G * I - p.mass * G * (KG - 0.664 * T)
    HM10, fb = hamle(p, 10)[1], 0.200 - T
    return dict(RM=p.righting_moment, yan_sinir_kt=10 * math.sqrt(p.righting_moment / HM10), fribord_mm=1000 * fb,
                bas_sinir_kt=10 * math.sqrt(fb * K / xf / HM10),
                bas_mm={t: 1000 * hamle(p, t)[1] / K * xf for t in (10, 13.6, 15, 18)}, F={t: hamle(p, t)[0] for t in (10, 13.6, 18)})


def tramola(a):
    """(direk x, motor CD·A, orsa açısı, motor yardımı N, rüzgâr, mesafe): rüzgâr üstündeki noktaya varıyor mu. sim_physics.js ile (Python'la aynı sonuç)."""
    import py_mini_racer
    x, c, up, T, t, B = a
    p, tk, ap = replace(V2, x_mast=x, CDA_motor=c), app.Tacker(twa_up=float(up), motor=float(T)), app.Autopilot(rud_max=app.RUD_MAX_BOAT)
    js = py_mini_racer.MiniRacer()
    js.eval(open(os.path.join(os.path.dirname(app.__file__), "sim_physics.js"), encoding="utf-8").read())
    rt = app.tack_start((0, 0), (0, B), up, t, "opt", 0, "soft", p, tk)
    tk = replace(tk, t_max=min(1500.0, app.tack_time_limit(rt["L"], rt["V_up"])))
    arg = (rt, asdict(tk), asdict(ap), app.sim_env(t, "opt", 0, "soft", p))
    o = json.loads(js.eval("(()=>{const o=SIM.simulateTack(%s);return JSON.stringify([o.status,o.n_tack+o.n_irons,o.t_end,"
                           "o.rec.mot.filter(q=>q>0).length*0.25])})()" % ",".join(json.dumps(q) for q in arg)))
    return dict(vardi=o[0] == "reached", manevra=o[1], sure_s=round(o[2]), motor_s=o[3])


def main():
    isler = [(ad, t, h) for ad in TEKNE for t in RUZGAR for h in ACI] + [(ad, 10, "dar") for ad in TEKNE]
    X, W, M = (0.19, 0.236, 0.27, 0.29, 0.31), (6, 10, 13.6), (100, 150, 200)       # x: direk, basınç merkezi yüksekliğinde
    D = (("yok", 55, 0), ("serbest", 60, 0), ("kilitli", 65, 0), ("serbest", 70, 10), ("kilitli", 70, 10))
    zz = [(x, MOTOR[m], up, T, t, B) for m, up, T in D for x in X for t in W for B in M]
    with ProcessPoolExecutor(9) as ex:
        Z = ex.map(tramola, zz, chunksize=2)
        R = dict(zip(isler, ex.map(hesap, isler, chunksize=3)))
        Z = dict(zip(zz, Z))
    s = dict(polar={ad: {t: {h: R[ad, t, h] for h in ACI} for t in RUZGAR} for ad in TEKNE},
             dar={ad: R[ad, 10, "dar"] for ad in TEKNE}, devrilme={ad: devrilme(ad) for ad in GOVDE},
             tramola_3te={"%s_%d_%dN" % (m, up, T): {x: {t: sum(Z[x, MOTOR[m], up, T, t, B]["vardi"] for B in M) for t in W} for x in X} for m, up, T in D},
             yardimli_200m={m: {t: Z[0.236, MOTOR[m], 70, 10, t, 200] for t in W} for m in ("serbest", "kilitli")})
    json.dump(s, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v2_sonuc.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return s


if __name__ == "__main__":
    s = main()
    for ad, q in s["polar"].items():
        print(ad, "en dar", s["dar"][ad])
        for t, r in q.items(): print("  %s kt" % t, {h: v and (round(v["kt"], 2), round(v["dumen"], 1), round(v["HM"], 1)) for h, v in r.items()})
    print({ad: {k: v if isinstance(v, dict) else round(v, 1) for k, v in d.items()} for ad, d in s["devrilme"].items()})
    for k, v in s["tramola_3te"].items(): print("tramola", k, v)
    print("yardımlı, 200 m", s["yardimli_200m"])
