# Otonom Katamaran — Modül 1: Statik Kuvvet Dengesi & Rota Tahmini

Streamlit uygulaması. Yerelde çalıştırma:

```
pip install -r requirements.txt
streamlit run app.py
```

Dayanak: Morge et al., IEEE Access 2022 (Eq. 1-2); Jaulin & Le Bars, IEEE T-RO 2013 (Eq. 11-12).
Makalelerde verilmeyen katsayılar uygulamada "VARSAYIM" olarak işaretlidir.

## Sayfalar

- **Kokpit:** sabit pruva ve dümenle kuvvet dengesi, kısa rota tahmini.
- **A→B Rota:** kaskad PID otopilotla düz rota takibi.
- **Tramola:** B ölü açıdaysa ya da yolda rüzgâr dönerse zikzakla gidiş, ölü açıdan çıkış. Haritada A ve B sürüklenerek rota değiştirilir.
- **Kumanda ile sür:** tekneyi kumanda ya da klavyeyle kullanma.

Fizik Python'dadır (`app.py`); tarayıcıdaki karşılığı `sim_physics.js`. Testler ikisinin aynı sonucu verdiğini sınar:
`pip install pytest mini-racer`, sonra `python -m pytest tests`.

## Tasarım belgeleri

| Konu | Dosya |
|---|---|
| Yelken boyutu | `detay/yelken/yelken_boyutlandirma.md` |
| v1 hız, direnç, devrilme, tramola analizi | `detay/yelken/v1_analiz.md` |
| **v2 kontrolü (güncel tekne: 55,2 kg, 0,75 m²)** | `detay/yelken/v2_kontrol.md` |
| Iskota, vinç, rüzgâr sensörü | `detay/elektronik/iskota_ve_sensor.md` |
| Bağlantı şeması, güç bütçesi, yelken yazılımı | `detay/elektronik/guc_ve_baglanti.md` |
| CAD çizim paketi | `detay/cad/CAD_Cizim_Paketi_v1.pdf` |
