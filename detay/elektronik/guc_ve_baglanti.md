# Bağlantı şeması, güç bütçesi ve yelken yazılımı (görev 2.4 ve 2.5)

24 Ara 2026. İşaretler: **[H]** hesaplandı, **[V]** varsayım, **[S]** satıcı sayfası, **[A]** yalnız arama sonucunda görüldü.
Teknedeki kart, batarya ve regülatör modelleri bilinmiyor. Bu yüzden şema **yelken için neyin nereye ekleneceğini** gösterir; kesikli kutular teknede bakılıp doldurulacak.

## 1. Bağlantı şeması

![Bağlantı şeması](baglanti_semasi.svg)

Kurallar:

1. **Vinç kendi regülatöründen beslenir.** Vinç kilitlenince 3 A çekiyor. Kontrol kartıyla aynı hattaysa gerilim düşer ve kart yeniden başlayabilir. Pixhawk türü kartlar servo hattını zaten beslemez [A].
2. **Vinç hattında 5 A sigorta** [V]. İp sıkışırsa kablo değil sigorta gitsin.
3. **Bütün eksiler ortak.** Ortak olmazsa servo sinyali çalışmaz.
4. **Rüzgâr sensörü analog bağlanır, I²C ile değil.** Kablo direğin içinden yaklaşık 2,5 m iniyor [H]. Sensörün analog çıkışı en çok 1 nF kablo sığası kaldırıyor [A]; 2,5 m kablo yaklaşık 0,25 nF [V]. I²C bu uzunlukta gürültüye açık.
5. **Dümen hattı değişmez.** Yeni yalnız vinç ve sensör ekleniyor.
6. Kutu geçişlerinde mevcut mavi su geçirmez konnektörlerin aynısı kullanılır.

## 2. Güç bütçesi

Hesap `guc.py`. İtki motoru yok (yelken denemesinde sökülü).

| Yük | Gerilim | Ortalama | Tepe | Dayanak |
|---|---|---|---|---|
| Kontrol kartı, GNSS, IMU, telsiz | 5 V | 2,5 W | 5,0 W | [V]; benzer eski bir sette 0,28 A ölçülmüş [A] |
| Dümen servosu (MG996R) | 6 V | 2,1 W | 15,0 W | Çalışırken 0,5–0,9 A, kilitliyken 2,5 A [A]; yarı süre çalışır [V] |
| Iskota vinci (goBILDA) | 7,4 V | 7,4 W | 22,2 W | Kilitliyken 3 A [S]; 15 kt'ta ipi gergin tutarken 1 A [H] |
| Rüzgâr sensörü | 3,3 V | 0,02 W | 0,02 W | 6,5 mA [A] |
| Röleler ve ikaz lambası | 5 / 12 V | 2,0 W | 2,0 W | [V] |
| **Bataryadan çekilen (regülatör verimi %85 [V])** | | **16 W** | **52 W** | [H] |

2 saatlik deneme için, bataryanın %80'i kullanılırsa **41 Wh** gerekir [H]:

| Batarya gerilimi | Gereken kapasite | Tepe akımı |
|---|---|---|
| 11,1–12 V | 3,7 Ah | 4,7 A |
| 14,8 V | 2,8 Ah | 3,5 A |
| 22,2 V | 1,9 Ah | 2,3 A |

Teknedeki batarya itki motorunu besliyorsa büyük olasılıkla bundan çok büyüktür [V]. Etiketinden Wh değerini okuyup 41 ile karşılaştırmak yeter.

## 3. Yelken yazılımı

Tramola kontrolcüsü simülasyonda çalışıyor (`app.py` içinde `_tack_pilot`, sitede **Tramola** sayfası). Teknede aynı mantık şu girdi ve çıktılarla kurulur:

| Girdi | Sensör | Çıktı | Eyleyici |
|---|---|---|---|
| Konum, B'ye yön ve uzaklık | GNSS | Dümen açısı, ±29° | Dümen servosu, PWM |
| Pruva ve dönüş hızı | IMU / pusula | Iskota sınırı, 0–90° | Vinç, PWM (`iskota.py`, `pwm_from_boom`) |
| Rüzgâr yönü | Rüzgâr gülü | Durum bilgisi | Telsiz, ikaz lambası |
| İleri hız (yere göre) | GNSS | | |

| Kip | Ne yapar | Ne zaman biter |
|---|---|---|
| Rota | B'ye doğru düz gider | Rota ölü açıya girerse |
| Orsa | Rüzgâra 70° ile zikzak bacağı (motor suda; motorsuz 55°) | B öbür kontradan tutulunca ya da koridor kenarında |
| Tramola | Dümeni kırar, pruva geçince ıskotayı boşlar | Yeni tarafta pruva yeterince açılınca |
| Ölü açıdan çıkış | Iskota boş, geri kayarken dümeni ters kullanır | Pruva rüzgârdan açılınca |
| Hızlanma | Açık rüzgârla hız alır, sonra orsaya çıkar | Hız, orsa hızının %80'ine gelince |

**Simülasyondan tekneye geçerken fark edecekler:**

- **Rüzgâr gülü görünür rüzgârı ölçer.** Simülasyon gerçek rüzgâr yönünü biliyor. Teknede gerçek yön, tekne hızıyla hesaplanıp 10–20 s ortalanmalı.
- **Düşük hızda GNSS geri kaymayı göstermez;** hız işareti, gidiş yönü ile pruva karşılaştırılarak bulunur.
- **Elle kumanda her an devralabilmeli.** Bağlantı koparsa ıskota boşlanmalı.

**Kart ArduPilot kullanıyorsa** yelkenli desteği hazır: `SAIL_NO_GO_ANGLE` (ölü açı, 55), `SAIL_ANGLE_MIN` / `SAIL_ANGLE_MAX` (5 / 90), `WNDVN_TYPE` (analog rüzgâr gülü). ArduPilot'un tramolada ıskotayı boşlayıp boşlamadığı **denenmedi**. Boşlamıyorsa bez yelkenle bizim simülasyondaki gibi ölü açıda kalabilir; suya inmeden önce ıskotanın tramoladaki hareketi karada izlenmeli.

## 4. Teknede bakılacaklar

| Bakılacak | Neyi kesinleştirir |
|---|---|
| Kontrol kartının modeli, boş PWM ve analog girişi var mı | Vinç ve sensör bağlantısı |
| Batarya etiketi: gerilim ve Wh | Güç bütçesi |
| Dümen servosu nereden besleniyor | 6 V regülatör gerekip gerekmediği |
| Devre kesicinin akımı | Sigorta seçimi |
| Vincin yüksüz ve yük altında 0 → 90° süresi (en çok 7,5 s) | Tramola |

## Kaynaklar

- goBILDA vinç: https://www.servocity.com/2000-series-5-turn-dual-mode-servo-25-2-torque/
- MG996R (arama sonucu): https://thepihut.com/collections/new-products-maker/products/servo-motor-mg996r-high-torque-metal-gear
- AS5600 veri föyü (arama sonucu): https://www.infineon.com/assets/row/public/documents/24/49/infineon-as5600-datasheet-en.pdf
- Pixhawk beslemesi (arama sonucu): https://ardupilot.org/rover/docs/common-powering-the-pixhawk.html
- Eski sette ölçülen 0,28 A: ArduPilot forumundaki bir kullanıcı ölçümü, arama özetinde görüldü; sayfası açılıp doğrulanmadı.
- ArduPilot yelkenli ayarları (arama sonucu): https://ardupilot.org/rover/docs/sailboat-configure.html ve https://ardupilot.org/rover/docs/wind-vane.html
