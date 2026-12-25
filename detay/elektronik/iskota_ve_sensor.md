# Iskota, vinç servosu ve rüzgâr sensörü (Kişi 3, Aşama 1)

23.12.2026 – yelken v1 (0,50 m²; ön kenar 1,43 m, alt kenar 0,70 m) ve **B ıskota düzeni** ile. Montaj ölçüleri: `detay/cad/CAD_Cizim_Paketi_v1.pdf`.
> **v2 (25 Ara 2026):** Bu belge v1 içindir. `iskota.py` varsayılanları artık v2 düzenidir (0,742 m alt kenar, makara direğin 55 cm, ip bağlantısı
> 49 cm gerisinde, Ø32 mm tambur). Yeni sayılar: `detay/yelken/v2_kontrol.md`. PWM uçları RMG vinci gelince ölçülmeli.

İşaretler: **[Ö]** ölçüldü, **[H]** hesaplandı, **[V]** varsayım, **[S]** satıcı/üretici sayfası, **[A]** yalnızca arama sonucunda görüldü; sayfa açılıp doğrulanmadı.

## Öneri

| Konu | Öneri | Sipariş/v1 öncesi yapılacak |
|---|---|---|
| Vinç servosu | Kingmax 22HV sınıfı, 7 turluk yelken vinci | Teknik föyden tork, hız ve su geçirmezlik doğrulanacak |
| Yedek seçenek | goBILDA 2000-0025-0502, 5 tur | Su geçirmez kutu ve mil keçesi gerekir |
| Tambur | İp merkezine çapı 28,9 mm, 6,8 tur | Yerli tambur 55 cm sarıyor; bize 62 cm gerekiyor |
| Rüzgâr sensörü | Direk başında AS5600'lü rüzgâr gülü; bütçe yeterse Calypso ULP | Bütçe kararı |
| Dümen servosu | CAD'deki kol oranıyla MG996R yetiyor (bölüm 5) | Takılı servonun modeli ve kol boyları kontrol edilecek |

## 1. Iskota kuvveti ve sarılacak ip

Yelken kuvveti `F_N = ½·ρ·V²·A·C_N`; C_L = 1,40 ve C_D = 0,25 [V, yük için bilerek yüksek; simülasyondaki yeni eğrinin tepesi 1,22], C_N = 1,39.
Bumba momenti `M = F_N · 0,35 · 0,70 m`; ip kuvveti `T = M / k(δ)`:

    l(δ) = √(d² + a² − 2·d·a·cos δ + h²)      ip boyu
    k(δ) = d·a·sin δ / l(δ)                   moment kolu

Düzen: d = a = 0,50 m, h = 0,085 m (halka z = 120 mm, bumbadaki göz z = 205 mm).
Aynı hesap h = 0,10 m alınınca Kişi 2'nin A ve B tablolarındaki sekiz değerin hepsini ±%5 içinde veriyor (`tests/test_iskota.py`).

| Durum | F_N | En büyük ip kuvveti (bumba 5°) |
|---|---|---|
| 15 kt rüzgâr, 45° seyir (görünür rüzgâr 17 kt) [H] | 33 N | 35 N |
| 25 kt hamle, tekne duruyor [H] | 72 N | 77 N |
| 25 kt hamle, tekne 3 kt gidiyor [H] | 85 N | 91 N |

Halkadaki sürtünme (µ = 0,2 [V]) bu kuvveti vinçte yaklaşık %10 artırır. Sarılacak ip 5–90° için **0,62 m** [H]. A düzeninde (330 mm) ip 0,37 m'ye iner ama kuvvet 189 N'a çıkar. Bu yüzden B öneriliyor.

## 2. Vinç servosu

Gereken tork = ip kuvveti × tambur yarıçapı. Emniyet payı = durma torku / gereken tork; hedef 15 kt'ta en az 2.

| Servo | Durma torku | Tur | Tambur yarıçapı | 15 kt payı | 25 kt payı | Ağırlık | Fiyat |
|---|---|---|---|---|---|---|---|
| **Kingmax HV yelken vinci (RAKM22HV)** | 24 kg·cm, 8,4 V [A] | 7 [A] | 14,4 mm | 4,2 | 1,9 | 68 g [A] | 86,80 € [A] |
| goBILDA 2000-0025-0502 | 25,2 kg·cm, 7,4 V [S] | 5 [S] | 21,8 mm | 2,9 | 1,3 | 64 g [S] | 49,99 $ [S] |
| Hitec HS-785HB | 13,2 kg·cm [S] | 2826° (≈7,8) [S] | 14,4 mm | 2,3 | 1,1 | 110 g [S] | 56,99 $ [S] |

- **Kingmax neden önde:** çok tur küçük tambur, o da az tork demek. Bir satıcı 22 kg·cm yazıyor; o değerle 25 kt payı 1,8 olur. Tekne 3 kt giderken (85 N) Kingmax'ın payı 1,6'dır.
- **Su geçirmezlik:** Kingmax satıcı başlıklarında "waterproof" geçiyor [A], IP sınıfı doğrulanmadı. goBILDA sayfasında koruma sınıfı yok [S].
- **Hız:** goBILDA yüksüz 0,17 s/60° [S]; 4,5 tur ≈4,6 s [H]. Kingmax hızı bulunamadı. **Düzeltme (24.12.2026):** tramolada ıskota tam boşaltılıyor. 18 kt'ta tramola atabilmek için vinç, ipin tamamını (0,62 m) en çok **7,5 s**'de salmalı, 10 kt'ta 11 s yetiyor [H] (`detay/yelken/v1_analiz.md`, bölüm 5). goBILDA yüksüz hızıyla uygun; Kingmax alınmadan önce hızı satıcıdan öğrenilmeli.
- **Kural:** 15 kt üstünde ıskota boşaltılmalı. 25 kt değeri yelken gergin kalırsa oluşan en kötü durumdur.
- **Akım:** goBILDA kilitlenince 7,4 V'ta 3 A çeker [S]. Güç bütçesinde vinç için 3 A ayrılmalı; Kingmax değeri föyden alınacak.

## 3. Servo konumu ↔ bumba açısı

`detay/elektronik/iskota.py`: `pwm_from_boom(açı)` ve tersi `boom_from_pwm(pwm)`. Tambur doğrusal sarar, bumba açısı doğrusal değildir:

| En büyük bumba açısı | 5° | 10° | 20° | 30° | 45° | 60° | 75° | 90° |
|---|---|---|---|---|---|---|---|---|
| Salınan ip [H] | 0 | 3 cm | 10 cm | 18 cm | 30 cm | 41 cm | 52 cm | 62 cm |
| PWM (µs) [V] | 550 | 626 | 835 | 1066 | 1415 | 1752 | 2065 | 2350 |

Iskota yalnızca çeker: servo bumbanın **en fazla** ne kadar açılacağını belirler, açıya rüzgâr getirir. Simülasyondaki ip modeli de böyle.
PWM uçları (550 ve 2350 µs) servo gelince ölçülüp düzeltilecek.

## 4. Rüzgâr sensörü

| Sensör | Ne ölçer | Arayüz, besleme | Ağırlık | Fiyat |
|---|---|---|---|---|
| **AS5600 rüzgâr gülü (kendimiz yaparız)** | Yalnızca yön; 12 bit, 0,4° doğruluk [S] | I²C (0x36) / analog, 3–5 V [S] | ≈14 g, bir ArduPilot kullanıcısının yapımı [A] | Bulunmadı; kart ucuz sınıfta [V] |
| Calypso ULP STD (CMI1018) | Yön (±1°) ve hız [A] | UART / I²C, 3,3–18 V [A] | 210 g [A] | 499,99 $ [A] |

- **Yön şart, hız ikincil:** otopilotun ölü açı sınırı ve ıskota ayarı görünür rüzgâr yönünü kullanır. Hız, 15 kt sınırı için gerekir; ilk denemede kıyıdaki el anemometresinden okunabilir.
- **ArduPilot kullanılırsa:** analog rüzgâr gülü ve NMEA 0183 destekleniyor; NMEA sayfasında adı geçen tek model Calypso Wired Standard.
- **Direk eğilir:** gerçek yön, IMU'nun yatma ve dönme verisiyle düzeltilmeli.

## 5. Dümen servosu

**Düzeltme:** ilk hesap servo kolu ile dümen kolunu eşit saymıştı. Montaj dosyasında servo kolu 31,0 mm, dümen kolu 55,0 mm [Ö]. Bu oran servoya gelen torku yaklaşık yarıya indiriyor.
Pala tümüyle milin arkasında (dengesiz) [Ö]. CAD'deki servo MG996R; durma torku 6 V'ta 11 kg·cm [S/A].
Milin torku simülasyondaki dümen katsayılarıyla, basınç merkezi kordun %25'inde alınarak hesaplandı [V]; servo torku kol oranıyla çarpıldı:

| Tekne hızı | Mil, 10° | Mil, 20° | Servo, 10° | Servo, 20° |
|---|---|---|---|---|
| 2,0 kt | 2,5 | 5,1 | 1,4 | 2,4 kg·cm |
| 2,5 kt | 4,0 | 8,0 | 2,2 | 3,8 kg·cm |
| 3,0 kt | 5,7 | 11,5 | 3,1 | 5,5 kg·cm |
| 3,5 kt | 7,8 | 15,7 | 4,2 | 7,5 kg·cm |

- MG996R 3 kt'ta 20° dümende yaklaşık 2 kat paylı; değiştirmek şart değil. Su geçirmezliği ve modelin gerçekten MG996R olduğu kontrol edilmeli.
- **Dümen açısı sınırlı:** bu kollarla servo ±60° dönünce dümen yaklaşık ±29° döner; geometrik sınır 34°. Simülasyonda Rota ve Tramola ±29° kullanıyor; yalnız kokpit kaydırıcısı ±35°'ye kadar gidiyor.

## 6. Montaj ölçüleri

- Halka: direğin 500 mm gerisinde (x = −234 mm), iskeletin 120 mm üstünde. Yeni 200 mm sigma kiriş ve iki dikme üzerinde durur.
- Vinç: tambur halkanın tam altında; mil ekseni z = 45 mm, y = +14,5 mm. İp düşey çıkar, ayrı makara gerekmez.
- Tambur: 8 oluk, 2 mm adım, iç genişlik 16 mm [H].
- Sensör: direk başında, yelkenin üst köşesinden yukarıda. Kablo Ø30×2 borunun içinden iner ve dipteki Ø10 delikten çıkar.

## Kaynaklar

- goBILDA/ServoCity 2000-0025-0502: https://www.servocity.com/2000-series-5-turn-dual-mode-servo-25-2-torque/
- Hitec HS-785HB: https://www.robotshop.com/products/hitec-hs-785hb-winch-servo-motor
- Kingmax HV yelken vinci (arama sonucu): https://www.tecnimodel.com/en/sail-servos/22153-copy-of-windforce-2207hv-24kgcm-sail-servo.html
- AS5600: https://learn.adafruit.com/adafruit-as5600-magnetic-angle-sensor.md?view=all
- Calypso CMI1018 (arama sonucu, sayfa açılamadı): https://citimarinestore.com/526-calypso-marine-wind-instruments
- ArduPilot rüzgâr sensörleri: https://ardupilot.org/rover/docs/wind-vane.html ve https://ardupilot.org/rover/docs/wind-vane-NMEA.html
- MG996R: https://waveshare.com/MG996R-Servo.htm