# Teknede mevcut donanım (Kişi 3)

23.12.2026 – atölye fotoğraflarından çıkarıldı. Ölçü alınmadı; konumlar CAD ölçülerine göre fotoğraftan tahmindir.
Tekne yelkensiz ve direksiz **50 kg** (ekip tartımı). Simülasyon: 50 kg + 2,4 kg direk, bumba ve yelken = 52,4 kg.

## Fotoğraflarda görülenler

| Parça | Yeri | Görülen | Bilinmeyen |
|---|---|---|---|
| Elektrikli itki motoru | Orta hat, tekne ortasına yakın; pervane korumalı | Uzun siyah dikey borulu; gövdesinde "18" yazıyor | Model, gerilim, itki (18 lb olabilir), borunun boyu |
| Dümen | Kıçta, orta hat | Yamuk sac pala, rulmanlı mil; siyah diskten rotilli çubukla sürülüyor | Servo modeli, disk ve kol yarıçapları |
| Ana elektronik kutusu | Sancak (siyah gövde) kıç | Şeffaf kapak, röle kartı, soğutuculu kart, sarı 3B baskı kapak, yuvarlak gri modül | Kontrol kartı, GNSS, IMU, telsiz |
| İki beyaz kutu | Her gövdede birer tane, öne yakın | Kalın kablo rakorlu | İçindekiler (batarya olabilir) |
| Gri kutu ve devre kesici | İskele (turuncu gövde), ortada | Kesici kutunun üstünde | Kesicinin akımı, kutunun içi |
| Üç renkli ikaz lambası | İskele kıç | Kırmızı, sarı, yeşil | Yüksekliği |
| Kablolama | Orta iskelet | Mavi su geçirmez konnektörler; bazıları boşta | Boş hatların görevi |

Elektronik sıfırdan tasarlanmayacak. Yelken için eklenecekler: **ıskota vinç servosu** ve **rüzgâr yön sensörü**.

## Yelkenle ilgili iki sorun

### 1. Motor borusu bumbanın yolunda

Boru orta hatta ve direğin yaklaşık 0,25–0,40 m arkasında; bumba ise 0,70 m geriye uzanıyor ve iskeletin yalnızca 170 mm üstünde.
Boru bumbadan yüksek kaldıkça bumba ortadan geçemez, yani **tekne kontra değiştiremez**. CAD'de motor borusu olmadığı için önceki açıklık kontrolü bunu görmedi.

- **Öneri:** borunun üstü, iskeletin en çok 140 mm üstünde kalacak şekilde kısaltılır ya da motor başka yere alınır.
- Kesmeden önce borunun içindeki kablo ve boruyu tutan kelepçe kontrol edilmeli.
- İkaz lambası ve gri kutunun üstündeki kesici de bumba ve ıskota açıklığı için ölçülmeli.

### 2. Motor suda kalırsa sürükler

Yelkenle giderken duran motorun sürükleme alanı (C_D·A) 0,01–0,03 m² varsayıldı; ölçülmedi. Yelken 0,50 m², eski C_L eğrisi (tepe 1,40):

| Motor C_D·A | 10 kt rüzgâr, 45° | 60° | 90° |
|---|---|---|---|
| 0 (motor sudan çıkmış) | 1,8 kt | 2,4 kt | 3,0 kt |
| 0,01 m² | 1,1 kt | 1,6 kt | 2,0 kt |
| 0,02 m² | 0,8 kt* | 1,3 kt | 1,6 kt |
| 0,03 m² | 0,7 kt* | 1,1 kt | 1,4 kt |

\* Çözücü tam yakınsamadı; değer yaklaşıktır.

Hız yaklaşık %30–55 düşüyor. Simülasyonda motor sürüklemesi **yok**; şu anki hızlar motor sudan çıkarılmış tekne içindir.

- **Öneri:** yelken denemesinde motor yukarı alınır ya da sökülür.
- Motor suda kalacaksa simülasyona sürükleme eklenmeli (Kişi 1). Karşılığında tramola yarıda kalırsa kısa süreli itkiyle ölü açıdan çıkılabilir.

## Dümen

- Fotoğraflarda pala güvertenin üstünde, yani mil ters takılı duruyor. Suya inmeden önce doğru konuma alınmalı.
- Palanın tamamı milin arkasında; `iskota_ve_sensor.md` 5. bölümdeki tork uyarısı geçerli. Servo torku şu oranla değişir:
  `servo torku = mil torku × (disk deliğinin yarıçapı / dümen kolunun yarıçapı)`. Rapordaki hesap bu oranı 1 alıyor.
- Pala yamuk; CAD ölçüsü 220 × 130 mm dikdörtgen kabulüyle kullanılıyor. Gerçek alan ölçülmeli.

## Ölçülecekler

1. Motor borusunun iskeletten yüksekliği ve direk yerine (x = +0,27 m) uzaklığı.
2. Motorun etiketi: gerilim, akım, itki. Pervane çapı.
3. Diskteki delik ile disk merkezi arası; dümen kolunun boyu; servo etiketi.
4. Palanın üst ve alt genişliği, boyu.
5. Ana kutunun kapağı açıkken yakın fotoğraf; beyaz ve gri kutuların içi.
6. Batarya etiketi. 50 kg tartılırken bataryalar takılı mıydı?