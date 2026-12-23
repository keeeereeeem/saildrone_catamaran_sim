# Yelken boyutlandırma – Aşama 1 (Kişi 1)

23 Ara 2026 · v1 önerisi. Kesinleşmesi için üç kişinin onayı gerekir.

İşaretler: **[Ö]** ölçülmüş veri, **[H]** hesaplandı (`analiz.py`), **[K2]** Kişi 2'den ve **[K3]** Kişi 3'ten (ortak plan, `detay/elektronik`), **[P]** ortak plandan, **[S]** tasarım seçimi, **[V]** varsayım.

> **v1 kararı sonrası not (23 Ara 2026).** Yelken alanı, ön ve alt kenar, direk konumu bu rapordaki gibi kaldı. CAD paketinde bumba iskeletin 220 mm üstüne alındı; basınç merkezi kolu 0,87 m yerine 0,91 m oldu. Aynı hesap v1 ölçüleriyle yinelendi:
>
> | Büyüklük | Rapordaki A düzeni | v1 |
> |---|---|---|
> | Yandan hamlede devrilme sınırı, 52,4 kg / 60 kg | 29,8 / 26,7 kt | 29,1 / 26,1 kt |
> | Arkadan 18 kt hamlede pruvanın inişi (sınır 58 mm) | 53 mm | 56 mm |
> | Baş batma sınırı | 18,8 kt | 18,4 kt |
>
> **18 kt hamle sınırında pay kalmadı:** pruva güverte kenarına 2 mm yaklaşıyor. Dalga ve ağırlık merkezi bu hesapta yok; ilk denemeler daha hafif rüzgârda yapılmalı. Hızlar değişmedi. Direk, bumba ve ayak ölçüleri için `detay/cad/CAD_Cizim_Paketi_v1.pdf` geçerlidir.

## Sonuç

**0,50 m² yelken önerilir.** 0,60 m² daha hızlı, ama 18 kt hamlede pruvası suya giriyor ve direğin emniyeti hedefin altına iniyor. Hesap kütlesi 52,4 kg: 50 kg tekne (batarya dahil [K2]), 2,4 kg direk, bumba ve yelken [K3].

| Büyüklük | v1 önerisi | v0 |
|---|---|---|
| Yelken alanı | 0,50 m² | 0,50 m² |
| Ön kenar × alt kenar | 1,43 × 0,70 m | aynı |
| Direk konumu | merkezin 0,27 m önü [K2] | 0,33 m |
| Basınç merkezi, su hattından | 0,80 m (B ıskotasında 0,83 m) [H] | 0,78 m |
| Basınç merkezi – yanal direnç merkezi kolu | 0,87 m (B'de 0,90 m) [H] | 0,85 m |
| Basınç merkezi, direğin arkasına | 0,25 m (alt kenarın %35'i) [V] | – |
| Çalışma rüzgârı | ortalama 15 kt'a kadar | 15 kt |
| İzin verilen en yüksek hamle | 18 kt | – |
| Mukavemet rüzgârı ve yelken kuvveti | 25 kt, 72 N | aynı |

Kişi 2'nin direk ve bumba hesabı bu öneriyle geçerli kalır.

## 1. İsterler

| No | İster | Sınır | 0,50 m² sonucu (52,4 kg) |
|---|---|---|---|
| Y1 | Çalışma rüzgârı (ortalama) | 0–15 kt [P] | uygun |
| Y2 | En yüksek hamle; üstünde yelken indirilir | 18 kt [S] | uygun, Y5'e bakın |
| Y3 | Arma mukavemeti | 25 kt [P] | 72 N |
| Y4 | Devrilme: duran tekneye yandan hamlede sınır rüzgârı, 60 kg'da bile | en az 25 kt [S] | 26,7 kt [H] |
| Y5 | Baş batması: duran tekneye arkadan 18 kt'lık hamlede pruvanın inişi | en çok 58 mm, güverte kenarına kalan yükseklik [K2] | 53 mm [H] |
| Y6 | Hafif rüzgâr: 5 kt'ta en yüksek hız | en az 1,0 kt [S] | 1,35 kt [H] |
| Y7 | Rüzgâr üstü: 10 kt'ta 60° açıda hız | en az 1,5 kt [S] | 2,14 kt; kötümser eğride 1,71 kt [H] |
| Y8 | Düz gitmek için dümen açısı, 45–165° | en çok 10° [S] | 7,3° [H] |

## 2. Ekibin bilmesi gerekenler

1. **Ağırlık en kritik bilinmeyen.** 45 kg'ın üstündeki her ek kilo devrilme payını azaltıyor. 52,4 kg'da doğrultucu moment 109 N·m, 60 kg'da 87 N·m [H]. Kişi 2'ye göre 50 kg'a yelken dışında her şey dahil; yine de tekne yelkeniyle birlikte tartılmalı. 60 kg değerleri ağırlık payı olarak duruyor.
2. **Baş batması devrilmeden önce geliyor.** Duran tekneye arkadan 19 kt'lık hamle gelirse pruva güvertesi suya iniyor; yandan devrilme sınırı yaklaşık 30 kt [H]. Batarya mümkün olduğunca kıça konmalı (Kişi 2).
3. **Rüzgâr üstü rota en az 55° olmalı (Kişi 3).** En iyi açı 54° [H]. Kötümser eğride tekne 48°'nin altında düz gidemiyor. Otopilotta ölü açı sınırı olarak 50° kullanılabilir.
4. **Iskotada B seçeneği yelken açısından sorunsuz (Kişi 2 ve 3).** Yelkeni 30 mm yükseltmek devrilme sınırını yalnızca 29,8 kt'tan 29,3 kt'a indiriyor [H].
5. **Kalıptaki 10 mm ön kenar kavisi uygun (Kişi 2).** Yelkenin yarı yüksekliğinde (kord 0,35 m) yaklaşık %10 torluk verir [H]: `torluk = √(3·e / 8·c)`.

## 3. CL/CD eğrisi

Repodaki eski eğri kaynaksızdı ve kaldırmayı fazla gösteriyordu: en yüksek CL 1,40. Ölçülen tek yelkenlerde bu değer 0,96–1,22 arasında.

![CL ve CD eğrileri](cl_cd.png)

| Hücum açısı | CL | CD | Nereden |
|---|---|---|---|
| 8° | 0 | 0,10 | Çırpma eşiği [V], eski koddan |
| 12° | 1,03 | 0,17 | [Ö] Mok 2023 [1] |
| 15° | 1,19 | 0,24 | [Ö] Mok 2023 [1] |
| 18° | 1,22 | 0,30 | [Ö] Mok 2023 [1] |
| 21° | 1,17 | 0,37 | [Ö] Mok 2023 [1] |
| 24° | 1,02 | 0,51 | [Ö] Mok 2023 [1] |
| 46° | 0,93 | 0,97 | ORC 2026 [3]; açı hesaplandı [H] |
| 74° | 0,39 | 1,32 | ORC 2026 [3]; açı hesaplandı [H] |
| 90° | 0 | 1,34 | ORC 2026 [3] |

- **Neden Mok 2023?** Direğe bağlı tek yelken, açıklık oranı 3,36; bizimki 4,1. Sayılar Zhang 2025'in [2] 8. şeklindeki çizim koordinatlarından okundu; özgün makale açılamadı.
- **Geniş açılar:** ORC tablosu hücum açısını değil görünür rüzgâr açısını verir (120°, 150°, 180°). Ayrılmış akışta kuvvet yelkene dik kabul edildi, açı `atan(CD/CL)` ile bulundu. Aynı kabul Mok'un 24° noktasında 26,5° veriyor.
- **Belirsizlik:** Hız sonuçları iki eğriyle daha hesaplandı. Kötümser eğride CL %21 düşük (Zhang, esnek yelken, 8 m/s). İyimser eğri eski eğridir ve ORC'nin 1,35–1,43 değerlerine yakındır.
- **Zhang'ın sürükleme değerleri kullanılmadı.** Yazarlar da bu değerleri şaşırtıcı ölçüde küçük buluyor ve ölçüm hatasını dışlamıyor.
- **Yükler için iyimser eğri kullanıldı** (CL 1,40). Bu, devrilme ve mukavemette güvenli taraftır.
- **Ölçek farkı:** Ölçümlerde Reynolds sayısı 5×10⁵ ve üstü. Bizim yelkende 10 kt'ta yaklaşık 1,2×10⁵ [H]; gerçek CL biraz daha düşük olabilir.

## 4. Alan karşılaştırması

52,4 kg tekne, direk 0,27 m önde, düz giden tekne, en çok itki veren yelken açısı [H].

| Alan (m²) | Ön × alt kenar (m) | 5 kt'ta en yüksek hız (kt) | 10 kt'ta 45° hızı (kt) | 10 kt'ta 60° hızı (kt) | Devrilme sınırı 52,4 / 60 kg (kt) | Baş batma sınırı (kt) | 25 kt yükü (N) |
|---|---|---|---|---|---|---|---|
| 0,35 | 1,17 × 0,60 | 1,13 | gidemiyor | 1,63 | 36 / 32 | 23 | 50 |
| 0,40 | 1,23 × 0,65 | 1,21 | 1,05 | 1,81 | 34 / 30 | 21 | 58 |
| **0,50** | **1,43 × 0,70** | **1,35** | **1,41** | **2,14** | **30 / 27** | **19** | **72** |
| 0,60 | 1,60 × 0,75 | 1,48 | 1,69 | 2,43 | 27 / 24 | 17 | 86 |
| 0,75 | 1,88 × 0,80 | 1,66 | 2,05 | 2,82 | 23 / 21 | 15 | 108 |

Devrilme ve baş batma sınırları **duran tekneye** gelen hamle içindir. Plandaki tablo (0,50 m² için 31 kt) seyreden tekne içindir; iki sayı doğrudan karşılaştırılamaz. Hız farkları da yeni CL/CD eğrisinden geliyor.

![10 kt rüzgârda hız](hiz.png)

### 0,50 mi, 0,60 mı?

- **0,60'ın kazancı:** 5 kt rüzgârda %10, 10 kt'ta 60°'de %14, 45°'de %20 daha hızlı.
- **0,60'ın bedeli:** Baş batma sınırı 17 kt olur ve Y5 sağlanmaz. Devrilme sınırı 52,4 kg'da 27 kt'tır; 60 kg'lık ağırlık payında 24 kt'a iner ve Y4 sağlanmaz.
- **Direk yeniden hesaplanmalı.** Direk momenti yaklaşık %30 artar; seçilen Ø30×2 borunun emniyeti 3,7'den yaklaşık 2,8'e, 3,0 hedefinin altına iner [H, kaba].
- **Geniş açılarda kazanç kâğıt üzerinde.** 10 kt'ta iki yelken de 2,5 kt'ı (Froude 0,40) aşıyor. Model dalga direncini sabit aldığı için bu bölgede iyimser.

Tekne yelkeniyle birlikte tartılıp 55 kg'ı geçmezse Y4 sağlanır (26 kt). 0,60 m² ancak hamle sınırı 18 kt'ın altına çekilir ve direk büyütülürse seçilebilir.

## 5. Direk konumu

0,27 m uygun: hız kaybı yok, gereken dümen 0,12 m'ye göre belirgin az. 0,33 m biraz daha iyi, ama orada kiriş yok [K2].

| Direk (merkezin önü) | 45°'de dümen | 60°'de dümen | 90°'de dümen | 60°'de hız |
|---|---|---|---|---|
| 0,12 m | düz gidemiyor | 6,0° | 3,1° | 2,11 kt |
| 0,20 m | 9,8° | 4,6° | 2,7° | 2,13 kt |
| **0,27 m** | **6,6°** | **3,5°** | **2,3°** | **2,14 kt** |
| 0,33 m | 4,1° | 2,5° | 2,0° | 2,14 kt |

0,50 m², 10 kt [H]. Dümen ortada bırakılırsa tekne yine rüzgâra dönüp ölü açıda kalıyor: 90°'den başlayınca 14. saniyede. Kişi 2'nin ayrı hesabı (5,6°, eski eğriyle) aynı eğilimi veriyor.

## 6. Devrilme ve baş batması

- **Doğrultucu moment sınırı 109 N·m** [H]: rüzgâraltı gövde en çok 45,3 kg taşır [K2], moment `(2·45,3 − m)·g·0,29`.
- **Seyirde:** 15 kt'ta en büyük devrilme momenti sınırın %23'ü.
- **Duran tekneye yandan 15 kt'lık hamle:** 27,5 N·m, sınırın %25'i.
- **Pruvanın inişi:** seyirde 15 kt'ta 24 mm; duran tekneye arkadan 15 kt'lık hamlede 37 mm, 18 kt'ta 53 mm, 20 kt'ta 66 mm. Güverte kenarının altına 58 mm var [K2].

Baş batması hesabındaki varsayımlar: ağırlık merkezi kaideden 0,25 m yukarıda [V], tekne başta düz yüzüyor [V], su hattı düzlemi CAD ölçülerinden [K2]. Dalga hesaba katılmadı. Kişi 2'nin ağırlık merkezi gelince yenilenecek.

## 7. Yelken açısı tablosu (Kişi 3 için)

Bumba açısı, görünür rüzgâr açısı β'dan bulunur:

- β ≤ 60° ise bumba = β − 15°
- β > 60° ise bumba = β − 18°, en çok 90°

β 25°'nin altındaysa yelken dolmaz. Tablo `yelken_acisi.csv` dosyasında. En iyi açı 110°'den sonra sıçramalı değiştiği için bu kural seçildi; itki kaybı 110–130° arasında en çok %9, diğer açılarda en çok %4 [H].

## 8. Simülasyonda değişenler

Bu dal, Kişi 3'ün `elektronik` dalını içerir: gövde, kütle ve dümen onun değerleri, yelken ve direk bu raporun. `app.py` ve `sim_physics.js` birlikte değişti. Testler: 110 geçti, 2 beklenen hata; Python–JS eşitlik ve ıskota testleri dahil.

| Parametre | Eski | Yeni |
|---|---|---|
| Bez yelken CL/CD | kaynaksız | bölüm 3 |
| Kütle | 25 kg | 52,4 kg [K3] |
| Su hattı genişliği, blok katsayısı | 0,22 m; 0,48 | 0,326 m; 0,513 [K3] |
| Doğrultucu moment | m·g·b/2 | tek gövdenin 45,3 L hacmiyle sınırlı [K3] |
| Dümen alanı, açıklık oranı | 0,027 m²; 1,6 | 0,0286 m²; 1,7 [K3] |
| Bez yelken alanı, bumba | 0,75 m²; 0,55 m | 0,50 m²; 0,70 m |
| Bez yelken direği | 0,12 m | 0,27 m |
| Basınç merkezi kolu | 0,75 m | 0,87 m |
| Sert kanat ekseni | direkle ortak | ayrı parametre, 0,12 m'de kaldı (`x_mast_wing`) |

- Yeni tekneyle tutmayan testler tek tek incelendi ve beklenen değerleri yeni tekneye göre yazıldı. Hiçbiri silinmedi.
- **Bilinen sınır:** Bu ağırlıkta sert kanat, ölü açıdan dümensiz çıkamıyor. Kanat seçilirse ekseni yeniden belirlenmeli.

## 9. Elle kontrol

Hocaya anlatmadan önce bir kişi şu üç hesabı elle doğrulasın:

1. **Alan:** 1,43 × 0,70 / 2 = 0,50 m²
2. **25 kt yükü:** 25 kt = 12,86 m/s; ½ × 1,225 × 12,86² × 0,50 × √(1,40² + 0,25²) = 72 N
3. **Doğrultucu moment:** (2 × 45,3 − 52,4) × 9,81 × 0,29 = 109 N·m

## 10. Açık işler

- Yelkenle birlikte tartım ve ağırlık merkezi (Kişi 2). İkisi de bölüm 6'yı değiştirir.
- v1 onayı: üç kişi.
- İtki motorunun sürüklemesi ve borusunun yüksekliği ölçülmeli (bölüm 11).
- Aşama 2: dalga direnci modeli. 2,5 kt'ın üstündeki hızlar o zamana kadar rapora kesin değer olarak girmemeli.
- [1] ve [3]'ün özgün metinlerini açıp sayıları doğrulamak.

## 11. İtki motoru suda kalırsa

**Motor yelken denemesinde sudan çıkarılmalı.** Suda kalırsa tekne yalnızca yavaşlamıyor, dar açılarda dümenle düz tutulamıyor. Bu raporun diğer bölümlerindeki hızlar motorsuz tekne içindir.

Motorun sürükleme alanı C_D·A = 0,01–0,03 m² [V, K3]; ölçülmedi. Tablo 0,50 m² yelken ve 10 kt rüzgâr içindir [H]; parantezde gereken dümen.

| C_D·A | 45° | 55° | 60° | 90° | Düz gidilebilen en dar açı |
|---|---|---|---|---|---|
| Motor yok | 1,41 kt (6,6°) | 1,94 kt (4,0°) | 2,14 kt (3,5°) | 2,76 kt (2,3°) | 41° |
| 0,01 m² | gidemiyor | 1,29 kt (8,2°) | 1,43 kt (7,1°) | 1,87 kt (5,1°) | 48° |
| 0,02 m² | gidemiyor | gidemiyor | 1,13 kt (10,7°) | 1,51 kt (7,8°) | 55° |
| 0,03 m² | gidemiyor | gidemiyor | gidemiyor | 1,30 kt (10,6°) | 64° |

- **Hız kaybı:** 60°'de %33–47, 90°'de %32–53. Kişi 3'ün %30–55 sonucunu doğruluyor; eski eğriyle onun 60° ve 90° hızları 0,01–0,02 m² için aynen çıktı.
- **Neden düz gidemiyor:** Yelken kuvveti neredeyse aynı kalırken tekne yavaşlıyor. Dümenin kuvveti hızın karesiyle azaldığı için yelkenin döndürmesini karşılayamıyor. Dümen açısını artırmak ya da yelkeni 5–20° boşlamak düzeltmiyor.
- **Rota sınırı:** Motor suda kalacaksa rüzgâr üstü rota 55° yerine 70° alınmalı; 0,03 m²'de bile düz gidilebiliyor.
- **Yelken alanı:** 0,60 m² sorunu çözmüyor; 45°'de o da düz gidemiyor. 0,50 m² önerisi değişmez.
- **Kontrol:** "Gidemiyor" sonucu, farklı başlangıçlardan yapılan bağımsız denge taramasıyla ve 180 saniyelik rota tutma simülasyonuyla doğrulandı.

Motor konumu (merkezin 0,05 m arkası) fotoğraftan tahmindir. CAD'de boru direğin 445 mm, yani merkezin yaklaşık 0,18 m arkasında [K2]; bu konumla da sonuç aynı. Sürükleme `app.py`'ye eklenmedi; motorun suda kalmasına karar verilirse ölçülen değerle eklenecek.

## Kaynaklar

- [1] K. P. Mok ve ark., "Performance of a windsurfing sail under steady condition", *Ocean Engineering* 289 (2023) 116295. Özgün metin açılmadı; veriler [2]'nin şeklinden.
- [2] J. Zhang ve ark., ["Flying shape and aerodynamics of a full-scale flexible Olympic windsurf sail"](https://arxiv.org/abs/2501.13254), arXiv:2501.13254v1 (2025). PDF okundu; Şekil 8a–b.
- [3] ORC VPP 2026, Tablo 5.2, ana yelken. Resmî belge açılamadı; değerler açık kaynaklı [Python-VPP](https://github.com/marinlauber/Python-VPP) deposundaki `orc/main.dat` dosyasından (commit 9b9fe8f).

## Dosyalar

- `analiz.py`: bütün sayılar → `sonuc.json`, `yelken_acisi.csv` (yaklaşık 15 s)
- `cozucu.py`: düz giden teknenin dengesi; kuvvetler `app.py`'den. Plandaki v0 tablosunu aynı girdilerle yeniden üretiyor.
- `grafik.py`: `cl_cd.png`, `hiz.png`
- `motor.py`: bölüm 11 → `motor.json`
