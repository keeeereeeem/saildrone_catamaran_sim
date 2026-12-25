"""Düz rota dengesi: r = 0 iken ΣX = ΣY = ΣN = 0; bilinmeyenler hız V, yan kayma λ ve dümen δ.
Kuvvetler app.body_forces'tan gelir (fizik burada tekrar yazılmadı). app.solve_equilibrium sabit dümenle
çözer ve tekne dönüyorsa dönüşlü dengeyi verir; yelken boyutlandırması için düz giden tekne gerekir."""
import logging, math, os, sys
logging.disable(logging.WARNING)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
import numpy as np
import app

# Eski raporların (yelken_boyutlandirma.md, v1_analiz.md) teknesi; app.py varsayılanı artık v2 (0,75 m², 55,2 kg).
V1 = app.Params(mass=52.4, hull_B=0.326, Cb=0.513, A_soft=0.50, x_mast=0.27, boom_len=0.70, h_CE=0.91, S_corr=1.0, CDA_motor=0.0)
DMAX = 30.0        # °, bu açıdan büyük dümen gerekiyorsa "düz gidemez" sayılır


def _yn(V, h, tws, p, lam, d):
    """Verilen V'de ΣY = ΣN = 0 (Newton)."""
    f = lambda l, d_: app.body_forces(V * math.cos(l), V * math.sin(l), 0.0, h, tws, d_, "opt", 0, "soft", p)
    b = f(lam, d)
    for _ in range(40):
        F = np.array([b["Y"], b["N"]])
        if np.abs(F).max() < 1e-7:
            return lam, d, b
        e = 1e-6
        b1, b2 = f(lam + e, d), f(lam, d + e)
        J = np.array([[b1["Y"] - F[0], b2["Y"] - F[0]], [b1["N"] - F[1], b2["N"] - F[1]]]) / e
        try:
            s = np.linalg.solve(J, -F)
        except np.linalg.LinAlgError:
            return None
        t, n0 = 1.0, np.linalg.norm(F)
        while t > 1e-3:
            l2, d2 = lam + t * s[0], d + t * s[1]
            if abs(l2) < 1.2 and abs(d2) < math.radians(60):
                bn = f(l2, d2)
                if np.linalg.norm([bn["Y"], bn["N"]]) < n0:
                    break
            t *= 0.5
        else:
            return None
        lam, d, b = l2, d2, bn
    return None


def duz(h, tws, p):
    """Düz giden tekne; yol alamıyorsa None. En yüksek hızlı kararlı kök."""
    prev, lam, d = None, 0.0, 0.0
    for V in np.geomspace(0.05, 0.9 * tws * app.KT2MS, 26)[::-1]:
        s = _yn(V, h, tws, p, lam, d) or _yn(V, h, tws, p, 0.0, 0.0)
        if s is None:
            prev = None
            continue
        lam, d, b = s
        if b["X"] > 0 and prev is not None:
            lo, hi = V, prev
            for _ in range(22):
                m = 0.5 * (lo + hi)
                s2 = _yn(m, h, tws, p, lam, d)
                if s2 is None:
                    return None
                lam, d, b = s2
                lo, hi = (m, hi) if b["X"] > 0 else (lo, m)
            if abs(b["X"]) > 1e-2 or abs(math.degrees(d)) > DMAX:
                return None
            return dict(V=m, kt=m / app.KT2MS, lam=math.degrees(lam), dumen=math.degrees(d), Fx=b["Fx"], Fy=b["Fy"],
                        HM=abs(b["Fy"]) * p.h_CE, bumba=abs(b["delta_s"]), beta=abs(b["beta"]), alpha=b["sf"]["alpha"],
                        aaw=b["sf"]["aaw"])
        prev = V
    return None


def en_dar_aci(tws, p):
    """Düz gidilebilen en dar gerçek rüzgâr açısı (°)."""
    lo, hi = 25.0, 90.0
    if duz(hi, tws, p) is None:
        return None
    while hi - lo > 0.5:
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if duz(m, tws, p) else (m, hi)
    return hi
