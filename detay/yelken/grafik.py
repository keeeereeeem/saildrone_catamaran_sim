"""Rapordaki iki grafik: cl_cd.png ve hiz.png (önce analiz.py çalıştırılır: sonuc.json)."""
import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cozucu import app, np
from analiz import EGRI

B = os.path.dirname(os.path.abspath(__file__))
M, A2, A3, INK, MUT, GRD = "#257de0", "#f47230", "#00b894", "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.edgecolor": GRD, "axes.labelcolor": MUT, "xtick.color": MUT,
                     "ytick.color": MUT, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": GRD, "grid.linewidth": .6, "axes.axisbelow": True, "figure.facecolor": "#ffffff", "axes.facecolor": "#ffffff"})
# Zhang ve ark. 2025, Şekil 8a-b (vektör çizimden okundu): Mok ve ark. 2023 noktaları ve esnek yelken, 4 ve 8 m/s
MOK = np.array([[0, .117, .076], [3, .360, .080], [6, .583, .096], [9, .814, .127], [12, 1.034, .173], [15, 1.186, .237],
                [18, 1.216, .299], [21, 1.173, .365], [24, 1.024, .509]])
ESNEK = np.array([[8.10, .549, .047], [12.25, .805, .064], [16.70, 1.004, .127], [19.91, 1.092, .224], [24.35, .988, .333],
                  [7.55, .424, .026], [12.12, .687, .047], [16.33, .891, .086], [20.15, .961, .149], [24.17, .904, .246]])
# ORC 2026 ana yelken tablosu AWA 120/150/180: (CL, CD) → α = atan(CD/CL)
ORC = np.array([[np.degrees(np.arctan2(d, max(c, 0))), max(c, 0), d] for c, d in ((.931, .969), (.388, 1.316), (-.112, 1.345))])


def cl_cd():
    f, ax = plt.subplots(1, 2, figsize=(10, 4.1), constrained_layout=True)
    a, cl, cd = EGRI["nominal"]; ae, cle, cde = EGRI["yuksek"]
    for k, (yeni, eski, ad) in enumerate(((cl, cle, "Kaldırma katsayısı CL"), (cd, cde, "Sürükleme katsayısı CD"))):
        x = ax[k]
        x.plot(ae, eski, color=MUT, lw=1.4, ls=(0, (4, 3)), label="Eski eğri (kaynaksız)")
        x.plot(a, yeni, color=M, lw=2, label="Yeni eğri (simülasyonda)")
        x.scatter(MOK[:, 0], MOK[:, k + 1], s=38, color=M, edgecolor="#ffffff", lw=1.2, zorder=4, label="Mok 2023, rijit yelken")
        x.scatter(ESNEK[:, 0], ESNEK[:, k + 1], s=42, marker="^", color=A2, edgecolor="#ffffff", lw=1.2, zorder=3, label="Zhang 2025, esnek yelken")
        x.scatter(ORC[:, 0], ORC[:, k + 1], s=42, marker="s", color=A3, edgecolor="#ffffff", lw=1.2, zorder=4, label="ORC 2026, geniş açı")
        x.set(xlabel="Hücum açısı (°)", xlim=(0, 92), ylim=(0, 1.5)); x.set_title(ad, loc="left", fontsize=11)
    ax[1].legend(frameon=False, loc="lower right", fontsize=9, labelcolor=INK)
    f.savefig(os.path.join(B, "cl_cd.png"), dpi=170); plt.close(f)


def hiz():
    s = json.load(open(os.path.join(B, "sonuc.json"), encoding="utf-8"))
    f, ax = plt.subplots(figsize=(7.4, 4.2), constrained_layout=True)
    al = lambda e, S: (lambda d: (np.array([int(h) for h, v in d.items() if v]), np.array([v for v in d.values() if v])))(s["egri"][f"{e}_{S}"]["hiz"])
    (xd, yd), (xy, yy) = al("dusuk", 0.5), al("yuksek", 0.5)
    ort = [h for h in xd if h in xy]
    ax.fill_between(ort, [yd[list(xd).index(h)] for h in ort], [yy[list(xy).index(h)] for h in ort], color=M, alpha=.15, lw=0,
                    label="0,50 m² için eğri belirsizliği")
    for S, c in ((0.5, M), (0.6, A2)):
        x, y = al("nominal", S); ax.plot(x, y, color=c, lw=2, marker="o", ms=5, label=f"{S:.2f} m²".replace(".", ","))
    ax.axhline(2.55, color=MUT, lw=1, ls=(0, (4, 3))); ax.text(166, 2.49, "Froude 0,40: üstü iyimser", ha="right", va="top", fontsize=9, color=MUT)
    ax.set(xlabel="Gerçek rüzgâr açısı (°)", ylabel="Tekne hızı (kt)", xlim=(42, 168), ylim=(0, 3.5), xticks=range(45, 166, 15))
    ax.set_title("10 kt rüzgârda düz giden teknenin hızı", loc="left", fontsize=11)
    ax.legend(frameon=False, loc="lower right", labelcolor=INK, fontsize=9)
    f.savefig(os.path.join(B, "hiz.png"), dpi=170); plt.close(f)


cl_cd(); hiz()
