# v2 kontrolü: 55,2 kg, 0,75 m² yelken

25 Ara 2026. Sayılar `v2_kontrol.py` çıktısıdır (`v2_sonuc.json`). Model: dalga ve akıntı yok; itki motoru suda; düz bacaklarda kapalı, tramolada kısa süre az itiş veriyor.

## Sonuç

- Ağırlığın 52,4 kg'dan 55,2 kg'a çıkması tek başına sorun değil: hız en çok %2 düşüyor.
- **Kararlar:** itki motoru suda kalıyor, direk tabanı ön kirişin ortasında, **Z −854** (belgedekinden 4,4 cm önde; simülasyonda 0,236 m), tramolada motordan az yardım alınıyor.
- **10 N motor yardımı ve 70° orsa açısıyla tekne, pervane kilitli olsa bile tramola atıyor.** Motor her tramolada yaklaşık 8 s çalışıyor.
- Yardımsız ve pervane kilitliyken bu direkle modelde tramola atamıyor.
- Kilitli pervane hızı yaklaşık %45 düşürüyor ve düz gidilebilen en dar açıyı 40°'den 61°'ye çıkarıyor.
- **Baş batması payı 7 m/s'de yalnız 4 mm.** Çalışma sınırı aşılmamalı.

## Simülasyona girilen değerler

| Parametre | v1 | v2 | Kaynak |
|---|---|---|---|
| Kütle | 52,4 kg | 55,2 kg | 50 kg tekne + 5,2 kg donanım (tahmin) |
| Su hattı genişliği, tek gövde | 0,326 m | 0,330 m | SLDASM yüzeyi, 55,2 kg'da |
| Blok katsayısı | 0,513 | 0,515 | SLDASM yüzeyi |
| Su çekimi (hesaplanan) | 142 mm | 147,5 mm | SLDASM yüzeyi |
| Yelken alanı | 0,50 m² | 0,75 m² | Yelken ve vinç belgesi |
| Alt kenar | 0,70 m | 0,742 m | Belge |
| Basınç merkezi kolu | 0,91 m | 1,04 m | Belge: su hattından 0,97 m + su çekiminin yarısı |
| Direk, basınç merkezi yüksekliğinde | 0,27 m | 0,236 m | Karar: taban Z −854 → 0,266 m; 2° yatıklık 0,85 m yukarıda 0,03 m geri alır (belgede Z −810 → 0,19 m) |
| İtki motorunun sürükleme alanı | 0 | 0,020 m² | Alanlar SLDASM'den, katsayılar tahmin |

Değişmeyenler SLDASM ile doğrulandı: boy 1,10 m, gövde aralığı 0,58 m, tek gövde hacmi 45,2 L (modelde 45,3).

## Hız (kt), bez yelken, düz seyir

| Rüzgâr | Açı | v1 (motorsuz) | v2, motorsuz | v2, pervane serbest | **v2, pervane kilitli** |
|---|---|---|---|---|---|
| 5 kt | 60° / 90° | 1,02 / 1,32 | 1,28 / 1,58 | 0,91 / 1,14 | gidemiyor / 0,90 |
| 10 kt | 60° / 90° | 2,14 / 2,76 | 2,69 / 3,30 | 1,87 / 2,33 | gidemiyor / 1,84 |
| 13,6 kt (7 m/s) | 60° / 90° | 2,96 / 3,82 | 3,72 / 4,57 | 2,57 / 3,20 | 1,98 / 2,51 |

2,55 kt'ın üstündeki hızlar iyimserdir (dalga direnci sabit alınıyor).

## Devrilme ve baş batması (duran tekneye hamle)

| | v1 | v2 |
|---|---|---|
| Doğrultucu moment | 109 N·m | 101 N·m |
| Yandan hamle sınırı | 29,1 kt | 22,1 kt |
| Arkadan hamle sınırı (pruva suya girer) | 18,9 kt | 14,2 kt (7,3 m/s) |
| 7 m/s'de pruvanın inişi / güverte kenarına pay | 30 / 58 mm | 48 / 52,5 mm |

Ağırlık merkezi kaideden 0,25 m yukarıda ve tekne başta düz yüzüyor varsayıldı. İkisi de ölçülmedi.

## İtki motorunun direnci

Motorun su hattının altında kalan kısmı SLDASM'den ölçüldü (55,2 kg, su çekimi 147,5 mm). Önden görünen alan 199 cm²:

| Parça | Alan | Katsayı (tahmin) | Sürükleme alanı |
|---|---|---|---|
| Boru, Ø25 mm | 35 cm² | 1,1 | 0,004 m² |
| Motor gövdesi, Ø66 mm | 34 cm² | 0,3 | 0,001 m² |
| Pervane kanatları, kilitli | 125 cm² | 1,2 | 0,015 m² |
| **Toplam, pervane kilitli (simülasyondaki)** | | | **0,020 m²** |
| Toplam, pervane serbest dönüyor (kanatlar 0,3) | | | 0,009 m² |

Katsayılar ölçülmedi; motor CAD'deki yükseklikte sayıldı. Ölçmek için tekneyi durgun suda sabit hızda, motorlu ve motorsuz çekip ip
kuvvetlerinin farkını almak yeter: 1 m/s'de kilitli pervane yaklaşık 10 N, serbest pervane 4,5 N fark eder.
Uygulamada: Model parametreleri → Direnç → "İtki motoru CD·A".

## Tramolada motor yardımı

Motor yalnız pruva rüzgârın önünden geçerken, ardından yeni kontrada hız alırken ve ölü açıdan çıkıştan sonra çalışır; hız gelince ya da
20 s sonra kapanır. Düz bacaklarda kapalıdır. Çalışırken pervane kanatları fren yapmaz (sürükleme alanı 0,005 m²).
İtiş tekne ekseninde ve ileridir; pervane suyunun dümene katkısı sayılmadı. Motorun hemen açıldığı varsayıldı.

En az itiş (ilk deneme, direk 0,23 m = Z −850, pervane kilitli; 12 rüzgâr üstü gidiş (4–15 kt), 3 ölü açıdan başlama, 20 rastgele senaryo):

| İtiş | 65° orsa | 70° orsa |
|---|---|---|
| 0 N | 9 / 35 | – |
| 6 N | 26 / 35 | 35 / 35 |
| 8 N | 31 / 35 | 35 / 35 |
| **10 N (simülasyondaki)** | 35 / 35 | **35 / 35** |

10 N yaklaşık 1 kg kuvvettir; 18 lb'lik motorun tam itişinin (80 N) sekizde biri. Hangi gaz ayarının 10 N verdiği ölçülmeli
(tekneyi iskeleye bir el kantarıyla bağlayıp motoru çalıştırmak yeter).

200 m rüzgâr üstü gidiş, 10 N ve 70° orsa:

| Rüzgâr | Pervane kilitli | Pervane serbest | Motorun toplam çalışması |
|---|---|---|---|
| 6 kt | 1000 s | 832 s | 65–67 s |
| 10 kt | 622 s | 518 s | 62–68 s |
| 13,6 kt | 471 s | 394 s | 64–70 s |

Direk yeri, 10 N ve 70° orsayla (45 senaryo: yukarıdakiler ve 10 rastgele daha):

| Direk | Pervane serbest (0,009 m²) | Pervane kilitli (0,020 m²) | Direnç tahminden %25 fazla (0,025 m²) |
|---|---|---|---|
| 0,19 m (belgedeki Z −810) | 45 / 45 | **31 / 45** | 18 / 45 |
| **0,23 m (Z −850)** | 45 / 45 | **45 / 45** | 45 / 45 |

Direnç 0,030 m² olursa 0,23 m'de de yetmiyor (13 / 35); bu yüzden motorun direnci suda ölçülmeli.

**Karar verilen yer, Z −854** (basınç merkezi yüksekliğinde 0,236 m), 70° orsa, 57 senaryo: 14 rüzgâr üstü gidiş (4–15 kt), 3 ölü açıdan başlama, 40 rastgele.

| İtiş | Serbest (0,009 m²) | Kilitli (0,020 m²) | %25 fazla (0,025 m²) | %50 fazla (0,030 m²) |
|---|---|---|---|---|
| 6 N | 57 / 57 | 57 / 57 | 57 / 57 (sık takılarak) | 25 / 57 |
| **10 N** | 57 / 57 | **57 / 57** | 57 / 57 (sık takılarak) | 25 / 57 |
| 20 N | 57 / 57 | 57 / 57 | 57 / 57 (sık takılarak) | 25 / 57 |

Bu tablo, otopilotun dönüş sönümü 0,8'den 1,2'ye çıkarıldıktan sonra yenilendi (Rota düzeltmesi). Aynı ayarla Z −810 hâlâ yetmiyor:
10 N ile 47 / 57, 20 N ile 51 / 57. Yukarıdaki 35 ve 45 senaryoluk iki ilk deneme tablosu eski sönümledir.

10 N, kilitli pervaneyle tramola başına ortalama 8–9 s çalışıyor. Direnç 0,030 m² ise itişi artırmak da çözmüyor: 10 kt'ta
düz gidilebilen en dar açı 77°'ye çıkıyor (0,020 m²'de 61°, 0,025 m²'de 68°), yani 70°'lik orsa tutmuyor. 80° orsa ve 10 N ile
200 m'yi yine tamamlıyor (5 / 10 / 12 kt: 28 / 16 / 14 dakika).

## Direk konumu nereden geliyor

`x_mast`, direğin tekne ortasından ne kadar önde olduğudur; belgede yazmaz, belgedeki Z'den hesaplanır:

1. Tekne ortası SolidWorks'te Z −588. Belgedeki direk Z −810: 810 − 588 = 222 mm, yani tabanda ortanın 0,222 m önünde.
2. Direk 2° kıça yatık. Yelken kuvvetinin etki ettiği yükseklikte (tabandan 0,85 m yukarıda) eksen 0,85 · tan 2° = 0,03 m geriye kayar: 0,222 − 0,03 = **0,19 m**.
3. Karar verilen yer Z −854: 854 − 588 = 266 mm; 0,266 − 0,03 = **0,236 m**. İlk denemelerdeki 0,23 m, Z −850'ye karşılıktır.

## Direk için yer var mı (CAD kontrolü)

Var. Ön enine kirişin (Sigma p3-1) ekseni **Z −854**; direk tam bu kirişin ortasına oturur.
v1 CAD paketi de direği Z −854'e koyuyordu. Belgedeki Z −810'da ise direk ekseninin tam altında kiriş yok.

- **Taban plakası (260 × 150 mm):** genişliği iki boyuna kirişin dış kenarlarıyla aynı (X 474–734). Direk ekseni plakanın ortasında değil,
  ön kenardan 35, arka kenardan 115 mm içeride olmalı. Ortada kalırsa plakanın önü 56 mm boşa çıkar.
- **Delikler (v1 düzeni):** ön kirişte orta çizgiden ±75 ve ±115 mm; boyuna kirişlerde direğin 95 mm gerisinde ±115 mm.
- **Boşluklar:** plakadan küçük kutulara 35 mm; bumbanın altından en yüksek parçaya (EC-2828 kapağı) 122 mm. Çakışma bulunmadı.
- CAD'de köşe bağlantıları ve cıvatalar yok, yelken vinci kulesi de çizilmemiş; bunlar teknede kontrol edilmeli.

![Direk tabanının yeri](../cad/direk_yeri_v2.png)

## Motor yardımı olmadan tramola

Üç mesafede (100, 150, 200 m) rüzgâr üstüne gidiş; 3 = hepsinde vardı, 0 = hiçbirinde varamadı. Sütunlar 6 / 10 / 13,6 kt rüzgâr.

| Direk (basınç merkezi yüksekliğinde) | Motor sudan çıkmış, 55° orsa | Pervane serbest, 60° orsa | Pervane kilitli, 65° orsa |
|---|---|---|---|
| 0,19 m | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| **0,236 m** | 3 / 3 / 3 | 3 / 3 / 3 | **0 / 0 / 0** |
| 0,27 m | 3 / 3 / 3 | 3 / 3 / 3 | 0 / 3 / 3 |
| 0,29 m | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |

Neden: tekne tramolada yavaşlıyor, yelken onu yeniden rüzgâra döndürüyor ve dümen bunu karşılayamıyor. Motorun direnci tekneyi daha da yavaşlatıyor.

Motor yardımı yalnız Tramola sayfasındadır. A→B Rota sayfasında otopilot pruvayı rüzgâra en çok, dümenin 11°'yi aşmadığı açıya kadar
yaklaştırır (motor sudayken 4 / 5 / 10 / 13,6 kt'ta 68,2° / 67,5° / 65,5° / 64,9°) ve dümenin suyla açısını 21°'de tutar. 200 m'lik 80–160° rotalarda,
çizginin 30 m dışına kadar başlayan tekne çizgiye oturuyor. 70° rotada rüzgâraltından başlarsa manevra payı çok az: 15 m'den ancak 7 kt ve
üstünde, 30 m'den hiçbir rüzgârda 200 m içinde çizgiye yetişemiyor; orada Tramola sayfası kullanılmalı.

`tests/test_tramola.py`: tramola mantığı motorsuz ve 0,25 m direkle, varsayılan tekne `test_motor_assist_*` ile sınanır; yardımsız kilitli pervane beklenen hatadır.

## Ağırlıkla birlikte değişenler ve değişmeyenler

| Büyüklük | v1 | v2 | Nasıl |
|---|---|---|---|
| Islak alan (su sürtünmesi) | 0,90 m² | 0,98 m² | Su çekiminden; %6 düzeltmeyle SLDASM yüzeyine eşitlendi |
| Yanal alan | 0,266 m² | 0,276 m² | Su çekiminden |
| Yanal ek kütle | 59,6 kg | 64,0 kg | Su çekiminden |
| Dönme eylemsizliği | 9,7 kg·m² | 10,2 kg·m² | Kütleden |
| Doğrultucu moment | 109 N·m | 101 N·m | Kütle ve gövde hacminden |
| Sürtünme katsayısı | – | – | Her an hızdan (ITTC-1957) |
| Artık (dalga) direnci C_R | 0,004 | 0,004 | **Varsayım, ölçülmedi.** Çekme denemesi gerekir |
| Su üstü rüzgâr direnci | 0,16 m² | 0,16 m² | Uzun direğin etkisi hızda %1'in altında |

Islak alan düzeltmesi hızı yaklaşık %3 düşürdü. v1 sütunu eski raporlarla aynı kalsın diye düzeltilmedi.

## Iskota (`detay/elektronik/iskota.py`)

Makara belgedeki yerinde (Z −300, Y 295), bumba ekseni Y 380. Direk 4,4 cm öne alınınca makara direğin 55,4 cm gerisinde kalıyor.
İpin bumbadaki yeri belgede yazmıyor; belgedeki 58 cm ip boyundan geriye hesaplandı: **direkten 49 cm**. Yeni direkle ip 60 cm oluyor;
Ø32 mm tambur 5,9 tur sarıyor (vinçte 10 tur var).
87 N yelken kuvvetinde ip 20–85° arasında 49–60 N, 10°'de 67 N çekiyor; 5°'ye kadar sıkılırsa 110 N (18,1 kg·cm; vinçte 36,5 var).
