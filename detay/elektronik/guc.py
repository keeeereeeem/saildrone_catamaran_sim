"""Yelken denemesi için güç bütçesi (görev 2.4). Çalıştırma: python detay/elektronik/guc.py
İtki motoru dahil değildir (yelken denemesinde sökülü). Kaynak ve varsayımlar: guc_ve_baglanti.md"""
# (ad, gerilim V, ortalama akım A, tepe akım A)
YUKLER = (("Kontrol kartı, GNSS, IMU, telsiz", 5.0, 0.50, 1.00),
          ("Dümen servosu (MG996R)", 6.0, 0.35, 2.50),       # yarı süre çalışır, 0,7 A
          ("Iskota vinci (goBILDA sınıfı)", 7.4, 1.00, 3.00),  # 15 kt'ta gergin ipi tutma: 3 A / tork payı 2,9
          ("Rüzgâr sensörü (AS5600)", 3.3, 0.0065, 0.0065),
          ("Röleler", 5.0, 0.15, 0.15),
          ("İkaz lambası", 12.0, 0.10, 0.10))
VERIM, SURE_H, KULLANILIR = 0.85, 2.0, 0.80


def butce():
    ort = sum(v * i for _, v, i, _ in YUKLER) / VERIM
    tepe = sum(v * i for _, v, _, i in YUKLER) / VERIM
    return dict(ort_W=ort, tepe_W=tepe, enerji_Wh=ort * SURE_H / KULLANILIR)


if __name__ == "__main__":
    for ad, v, i, t in YUKLER:
        print(f"{ad:34s} {v:5.1f} V  ort {v * i:5.2f} W  tepe {v * t:5.2f} W")
    b = butce()
    print({k: round(x, 1) for k, x in b.items()})
    for v in (11.1, 12.0, 14.8, 22.2):
        print(f"{v:4.1f} V batarya: ort {b['ort_W'] / v:.1f} A, tepe {b['tepe_W'] / v:.1f} A, {SURE_H:.0f} saat için {b['enerji_Wh'] / v:.1f} Ah")
