# Teknede mevcut donanım

23.12.2026. **Geometri STEP dosyasından alınır.** Atölye fotoğrafları yalnızca elektronik kutuların ne olduğunu
anlamak için kullanıldı; fotoğraflarda dümen yukarı çekilmiş durumda ve konum için esas alınmaz.

Ağırlık: STEP'teki tekne **50 kg** (yelken ve direk hariç). Simülasyon: 50 kg + 5,2 kg yelken donanımı (v2, tahmin) = 55,2 kg.

## Elektronik kutular (fotoğraflardan)

| Kutu | Yeri | Görülen | Ne olduğu |
|---|---|---|---|
| Şeffaf kapaklı büyük kutu | Sancak kıç | Kablolu kartlar, iki röleli kart, soğutuculu kart, yeşil klemens, sarı 3B baskı kapak, yuvarlak gri modül; yanında mavi su geçirmez konnektörler | Ana kontrol kutusu |
| İki beyaz kapalı kutu | Her gövdede birer tane, önde | Her birinden tek kalın kablo çıkıyor | Büyük olasılıkla batarya (varsayım) |
| Gri kapalı kutu | İskele orta | Üstünde kollu devre kesici, kırmızı güç kabloları | Büyük olasılıkla ana güç dağıtımı (varsayım) |
| Üç renkli ikaz lambası | İskele kıç | Kırmızı, sarı, yeşil | Durum ışığı |

Kart, GNSS, IMU ve telsiz modelleri fotoğraflardan okunamıyor.
Elektronik sıfırdan tasarlanmayacak. Yelken için eklenecekler: **ıskota vinç servosu** ve **rüzgâr yön sensörü**.

## Motor ve bumba (STEP'ten)

- Motor borusu direğin 445 mm arkasında, üstü iskeletten 39 mm yüksek.
- Bumba ekseni iskeletin 170 mm üstünde, borusu Ø20 mm. Aradaki boşluk 170 − 10 − 39 = **121 mm**; bumba serbest geçer.
- Motor yukarı çekilirse borusu da yükselir. 20 mm pay bırakmak için boru iskeletin en çok 190 mm üstünde olabilir (bumba altı v1'de 210 mm);
  yani motor bumba takılıyken **en çok 151 mm** yukarı çekilebilir.

Motor suda kalırsa tekneyi yavaşlatır. Kişi 1'in hesabı (yeni C_L/C_D eğrisi, 0,50 m² yelken, 10 kt rüzgâr;
motorun sürükleme alanı varsayım, ölçülmedi):

| Motorun sürükleme alanı | 60° pruvada hız | 90° pruvada hız | Düz gidilebilen en dar açı |
|---|---|---|---|
| Motor yok | 2,1 kt | 2,8 kt | 41° |
| 0,01 m² | 1,4 kt | 1,9 kt | 48° |
| 0,02 m² | 1,1 kt | 1,5 kt | 55° |
| 0,03 m² | düz gidemiyor | 1,3 kt | 64° |

**Öneri:** yelken denemesinde motor sökülür. Yukarı çekmek yetmez, çünkü boru bumbanın yoluna girer.
**Güncelleme (25 Ara 2026):** motor suda kalacak. Direnci artık simülasyonda (`CDA_motor`; pervane kilitli 0,020 m²). Yukarıdaki tablo v1 içindir;
v2 sayıları: `detay/yelken/v2_kontrol.md`.

## Dümen (STEP'ten)

Pala 220 × 130 mm, mil x = −0,533 m, Ø16 mm; palanın tümü milin arkasında. CAD'deki servo adı MG996R.
Tork hesabı: `iskota_ve_sensor.md`, 5. bölüm.

## Hâlâ gereken bilgiler

1. Ana kutunun kapağı açıkken yakın fotoğrafı (kart yazıları okunacak kadar yakın).
2. Beyaz ve gri kutuların içi.
3. Batarya, motor ve dümen servosu etiketleri.