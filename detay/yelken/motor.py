"""Kişi 1 – suda duran itki motorunun tekne hızına etkisi.
Çalıştırma:  python detay/yelken/motor.py      Çıktı: motor.json
app.py değiştirilmez: app.body_forces'a motorun sürüklemesi dışarıdan eklenir.
C_D·A = 0,01–0,03 m² Kişi 3'ün varsayımıdır (mevcut_donanim.md), ölçülmedi."""
import json, math, os
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from analiz import EGRI, tekne
from cozucu import app, duz, en_dar_aci

BURASI = os.path.dirname(os.path.abspath(__file__))
X_MOTOR = -0.05                      # m, direğin 0,25–0,40 m arkası (fotoğraftan tahmin, Kişi 3)
CDA = (0.0, 0.01, 0.02, 0.03)        # m²
_asil = app.body_forces
_cda = 0.0


def _motorlu(u, v, r, *a, **k):
    """Sürükleme, motorun yerel su hızının tersi yönünde; her yönden aynı C_D·A."""
    b = _asil(u, v, r, *a, **k)
    vm = v + r * X_MOTOR
    c = 0.5 * app.RHO_WATER * _cda * math.hypot(u, vm)
    b["X"] -= c * u
    b["Y"] -= c * vm
    b["N"] -= c * vm * X_MOTOR
    return b


app.body_forces = _motorlu


def hesap(a):
    """(eğri, alan, direk, rüzgâr, açı, C_D·A); açı = "dar" ise düz gidilebilen en dar açı."""
    global _cda
    ad, S, x, tws, h, _cda = a
    for hedef, kaynak in zip((app._SOFT_A, app._SOFT_CL, app._SOFT_CD), EGRI[ad]):
        hedef[:] = kaynak
    p = replace(tekne(S, x), zeta_deg=45.0 + 1e-3 * list(EGRI).index(ad))
    if h == "dar":
        return en_dar_aci(tws, p)
    s = duz(h, tws, p)
    return None if s is None else dict(kt=round(s["kt"], 3), dumen=round(s["dumen"], 1), kayma=round(s["lam"], 1))


if __name__ == "__main__":
    isler = [("nominal", 0.50, 0.27, w, h, c) for w in (5, 10, 15) for h in (45, 50, 55, 60, 65, 70, 90, 110, 135, "dar") for c in CDA]
    isler += [("nominal", 0.60, 0.27, w, h, c) for w in (5, 10) for h in (45, 60, 90) for c in CDA]
    isler += [("yuksek", 0.50, 0.27, 10, h, c) for h in (45, 60, 90) for c in CDA]
    isler += [("dusuk", 0.50, 0.27, 10, h, c) for h in (60, 90) for c in CDA]
    with ProcessPoolExecutor() as ex:
        cik = list(ex.map(hesap, isler, chunksize=1))
    with open(os.path.join(BURASI, "motor.json"), "w", encoding="utf-8") as f:
        json.dump([dict(egri=a[0], alan=a[1], ruzgar_kt=a[3], aci=a[4], CdA=a[5], sonuc=s) for a, s in zip(isler, cik)],
                  f, ensure_ascii=False, indent=0)
    satir = {}
    for a, s in zip(isler, cik):
        satir.setdefault((a[0], a[1], a[3], a[4]), []).append(s)
    for k, v in satir.items():
        print(*k, "|", *[f"{s['kt']:.2f} ({s['dumen']:.1f}°)" if isinstance(s, dict) else s for s in v])
