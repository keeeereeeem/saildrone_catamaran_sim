# v1 ile hız, direnç ve devrilme analizi (görev 2.3)

24 Ara 2026. İşaretler: **[Ö]** ölçüldü, **[H]** hesaplandı (`v1_analiz.py`), **[V]** varsayım.
Tekne: 0,50 m² bez yelken, 52,4 kg, direk 0,27 m önde, basınç merkezi kolu 0,91 m. İtki motoru suda değil, dalga ve akıntı yok.

## Sonuç

| Soru | Cevap |
|---|---|
| 10 kt rüzgârda hız | Orsada (55°) 1,9 kt, apazda (90°) 2,8 kt [H] |
| Rüzgâr üstündeki noktaya gidiş | Tramolayla oluyor: 200 m yukarıdaki noktaya 10 kt'ta 8 dakikada, 6 tramolayla [H] |
| Devrilme | Duran tekneye yandan 29 kt hamle; tekne 60 kg olursa 26 kt [H] |
| En dar sınır | **Pruvanın suya girmesi:** duran tekneye arkadan 18,3 kt hamle [H] |
| Yeni ister | **Iskota vinci 0 → 90°'yi en çok 7,5 s'de salmalı**, yoksa 18 kt'ta tramola atılamıyor [H] |

15 kt ortalama ve 18 kt hamle sınırı değişmiyor. 18 kt'ta pay yok; ilk denemeler 10 kt'ın altında yapılmalı.

## 1. Hız

![v1 hız eğrileri](v1_hiz.png)

| Rüzgâr | 45° | 55° | 60° | 90° | 105° | 135° | 165° | Düz gidilebilen en dar açı |
|---|---|---|---|---|---|---|---|---|
| 5 kt | 0,66 | 0,92 | 1,02 | 1,32 | 1,35 | 1,29 | 1,25 | 42° |
| 10 kt | 1,41 | 1,94 | 2,14 | 2,76 | 2,82 | 2,68 | 2,59 | 41° |
| 15 kt | 2,19 | 2,99 | 3,29 | 4,24 | 4,33 | 4,10 | 3,95 | 41° |
| 18 kt | 2,66 | 3,63 | 3,98 | 5,14 | 5,25 | 4,97 | 4,78 | 42° |

Hızlar kt, hepsi [H]. **2,55 kt'ın (Froude 0,40) üstü kesin değer sayılmaz.** Bu kısa ve dolgun gövdede dalga direnci orada hızla büyür, model ise sabit alıyor (bölüm 2).

## 2. Direnç

![Direnç bileşenleri](v1_direnc.png)

- 10 kt'ta direnç orsada 4,9 N, apazda 8,8 N. Yarıdan biraz fazlası sürtünme, %37–42'si artık (dalga) direnci [H].
- Yan kayma ve dümenin payı orsada %10, apazda %4 [H].
- **En büyük belirsizlik artık direnç katsayısı C_R.** Simülasyondaki 0,004 varsayımdır [V]. Daha büyük değerlerle hız şöyle düşüyor:

| C_R [V] | 10 kt, 55° | 10 kt, 90° | 15 kt, 55° | 15 kt, 90° |
|---|---|---|---|---|
| 0,004 (simülasyon) | 1,94 | 2,76 | 2,99 | 4,24 |
| 0,010 | 1,50 | 2,16 | 2,29 | 3,29 |
| 0,020 | 1,15 | 1,69 | 1,74 | 2,55 |

0,020'de tekne 45°'de düz gidemiyor. Bunu masa başında çözmek mümkün değil; **çekme denemesi** gerekir: tekne sakin suda sabit hızda çekilir, ip kuvveti el terazisiyle okunur. 1, 1,5, 2 ve 2,5 kt yeter. Modele göre beklenen değer 1,9 kt'ta yaklaşık 4,4 N, 2,8 kt'ta yaklaşık 8,4 N [H].

## 3. Devrilme

| Kütle | Doğrultucu moment | Yandan hamle sınırı (duran tekne) |
|---|---|---|
| 50 kg | 116 N·m | 30,0 kt |
| **52,4 kg** | **109 N·m** | **29,1 kt** |
| 55 kg | 101 N·m | 28,1 kt |
| 60 kg | 87 N·m | 26,0 kt |

- Seyirde en büyük devrilme momenti 15 kt'ta 26 N·m (sınırın %24'ü), 18 kt'ta 37 N·m (%34) [H].
- Plandaki yelken donanımı kütlesi 3,1 kg, simülasyondaki 2,4 kg. Fark 0,7 kg; sınır yaklaşık 0,3 kt iner. Tartım gelince güncellenecek.

## 4. Baş batması

| Arkadan hamle (duran tekne) | 10 kt | 15 kt | 18 kt | 20 kt |
|---|---|---|---|---|
| Pruvanın inişi (sınır 58 mm) | 17 mm | 39 mm | 56 mm | 69 mm |

Sınır 18,3 kt [H]. Ağırlık merkezi kaideden 0,25 m yukarıda varsayıldı [V]. Devrilmeden çok önce geliyor; batarya olabildiğince kıça konmalı.

## 5. Tramola

Tekne A'dan 200 m rüzgâr üstündeki B'ye gidiyor. Bacaklar 55°, koridor ±25 m, dümen sınırı 29°, ıskota hızı 15°/s [V]:

| Rüzgâr | Varış | Tramola | Bir tramolanın süresi | B'ye ortalama hız | Tramolada en çok geri kayma |
|---|---|---|---|---|---|
| 5 kt | 1012 s | 6 | 43 s | 0,37 kt | 0,08 kt |
| 10 kt | 483 s | 6 | 22 s | 0,78 kt | 0,11 kt |
| 15 kt | 318 s | 6 | 15 s | 1,19 kt | 0,15 kt |
| 18 kt | 263 s | 6 | 13 s | 1,44 kt | 0,17 kt |

15 ve 18 kt satırlarında bacak hızı 2,55 kt'ı aşıyor, bu yüzden süreler iyimserdir.

**Yalnız dümenle tramola olmuyor.** Pruva rüzgârı geçtikten sonra yelken dolup tekneyi geri çeviriyor. Bu yüzden ıskota geçişte boşlanıyor, tekne hız alınca yeniden toplanıyor. Vincin bunu yetiştirmesi gerekiyor:

| Iskota hızı | 0 → 90° süresi | 10 kt | 15 kt | 18 kt |
|---|---|---|---|---|
| 4°/s | 22 s | olmuyor | olmuyor | olmuyor |
| 6°/s | 15 s | zor, 2 kez takılıyor | olmuyor | olmuyor |
| 8°/s | 11 s | oluyor | zor, 2 kez takılıyor | olmuyor |
| 10°/s | 9 s | oluyor | oluyor | zor, 2 kez takılıyor |
| **12°/s** | **7,5 s** | oluyor | oluyor | **oluyor** |

60 m rüzgâr üstüne, 400 s içinde [H]. goBILDA vinci yüksüz yaklaşık 4,6 s ile uygun; Kingmax'ın hızı bilinmiyor.

**Dümen:** suyla yaptığı açı 20° civarında tutulmalı. Daha fazlasında dümen tutunmayı kaybediyor ve tekne ölü açıda kalıyor. Kontrolcü dümeni 21° hücum açısıyla sınırlıyor.

## 6. Modelde olmayanlar

Dalga, akıntı, rüzgâr hamlesi, yatmanın yelken kuvvetine etkisi ve motorun sürüklemesi yok. Dalga tramolayı zorlaştırır: hafif bir tekne burnunu dalgaya vurunca hızını kaybeder. Suda ilk deneme tek tramola, 5–10 kt rüzgâr ve elle kumandayla yapılmalı.

## 7. Elle kontrol

1. Doğrultucu moment: (2 × 45,3 − 52,4) × 9,81 × 0,29 = 109 N·m
2. 15 kt duran tekne, yandan: ½ × 1,225 × 7,72² × (0,50 × 1,42 + 0,16) = 31,8 N; × 0,91 m = 28,9 N·m
3. Sınır rüzgârı: 15 × √(108,7 / 28,9) = 29,1 kt
