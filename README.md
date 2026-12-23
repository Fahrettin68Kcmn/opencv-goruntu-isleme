# Görüntü İşleme Workshop Çalışmaları

Bu depo, OpenCV ve NumPy kullanarak gerçekleştirdiğimiz görüntü işleme workshop uygulamalarını ve ders dosyalarının açıklamalarını içerir.

## Kurulum
```bash
pip install opencv-python numpy
```

Ek dersler için isteğe bağlı paketler:
```bash
pip install customtkinter pillow ultralytics lap
```

## Kod Dosyaları ve Açıklamaları

### ders1.py
`resim/renk2.gif` dosyasını `cv2.imread` ile okur; dosya bulunamazsa 300x400 siyah bir matris üzerinde turuncu dikdörtgen ve yeşil çember çizer. Görüntünün yükseklik, genişlik ve kanal (`shape`) bilgilerini yazdırıp `1. Gorsel` penceresinde gösterir.

### ders2.py
Resim yükleme ve künye yazdırma işini `resim_alma()` fonksiyonunda toplar; `kamera_alma()` ile `VideoCapture(0)` üzerinden canlı kamera akışı açar. Kareleri 400x300 boyutlandırır, aynalar ve `q` tuşuyla çıkış yapar.

### ders3.py
Örnek veya sentetik test görüntüsü üzerinde ROI (ilgi bölgesi) seçer, seçili alana `51x51` Gaussian bulanıklaştırma uygular, `warpAffine` ile 30 derece döndürür ve 2x dijital zoom yapar. Tüm adımları 2x2 panel halinde tek pencerede karşılaştırır.

### ders4.py
`uint8` veri tipinde NumPy toplama taşması ile `cv2.add` doyma farkını gösterir. Canlı kamera veya yedek videoda filigran üretir; `+`/`-` ile saydamlık, `w`/`s` ile parlaklık ayarı yapar ve `k` tuşuyla kareyi `ciktilar/` klasörüne kaydeder.

### ders5.py
Kamera veya video kaynağından okunan karelere gri tonlama, `5x5` Gaussian bulanıklaştırma ve Canny kenar tespiti uygular. Kenarları yeşil kanalda renklendirip orijinal kareyle birleştirir ve `mp4v` kodeğiyle `ciktilar/islenmis_video.mp4` dosyasına kaydeder.

### ders6.py
Karanlık, düşük kontrast, normal ve parlak sentetik görüntüler için 256 kutulu histogram çizer. Ortalama ve standart sapma değerlerine bakarak pozlama teşhisi koyar ve görüntü-histogram panellerini yan yana sunar.

### ders7.py
Düşük kontrastlı ve dengesiz ışıklı örneklerde normalizasyon (germe), `equalizeHist` ve CLAHE yöntemlerini kıyaslar; global ve yerel kontrast metriklerini yazdırır. Renkli görüntülerde BGR kanallarına doğrudan eşitleme yapmanın hatalı olduğunu, LAB uzayında L kanalına CLAHE uygulanması gerektiğini gösterir.

### ders8.py
Canlı kamera veya yedek video akışı üzerinde `o` (orijinal), `g` (germe), `e` (eşitleme) ve `c` (CLAHE) tuşlarıyla geçiş yapar. İşlenen kareyi anlık histogramı ve ortalama/kontrast teşhisiyle birlikte gösterir.

### ders9.py
Test görüntüsüne Gaussian ve tuz-biber gürültüsü ekleyip ortalama, Gauss ve medyan filtreleri PSNR değerine göre değerlendirir. Hangi gürültü tipinde hangi filtrenin daha iyi koruma sağladığını karşılaştırmalı panellerle sunar.

### ders10.py
Canlı görüntüde filtre yok, ortalama, Gauss, medyan ve bilateral filtreleri `1`–`5` tuşlarıyla değiştirir; `+`/`-` ile çekirdek boyutunu günceller. Orijinal kare, filtrelenmiş kare ve silinen fark görüntüsünü FPS ile Laplacian keskinlik ölçümü eşliğinde gösterir.

### ders11.py
Bulanıklaştırma yapılmadan ve `5x5` Gaussian bulanıklaştırma sonrası Canny kenar piksellerini sayarak gürültü etkisini gösterir. Sobel X/Y yönlü türevlerini ve farklı `(alt, üst)` Canny eşik değerlerini yan yana kıyaslar.

### ders12.py
Canlı kamera veya yedek video üzerinde sabit eşikleme, Otsu otomatik eşikleme ve adaptif (`GAUSSIAN` / `MEAN`) eşiklemeyi 2x2 panelde gösterir. `w`/`s`, `e`/`d`, `r`/`f` ve `m` tuşlarıyla eşik, blok boyutu, `C` sabiti ve yöntem ayarlarını anlık değiştirir.

### ders13.py
Lekeli, delikli ve çatlaklı sentetik maske üzerinde aşınma, genişleme, açma (`MORPH_OPEN`), kapama (`MORPH_CLOSE`) ve açma+kapama reçetesini uygular. Kontur hiyerarşisine göre parça ve delik sayılarını raporlar.

### ders14.py
HSV renk uzayında trackbar ile H/S/V aralığı ve çekirdek boyutu ayarı sunar; `p` tuşuyla ekran merkezindeki rengi öğrenir, `m` ile morfolojiyi açıp kapatır. Ham maske, morfoloji sonrası maske ve maskelenmiş sonucu dörtlü panelde gösterir.

### ders15.py
Sahnedeki görüntüyü eşikleyip morfolojik temizleme ardından dış konturları çıkarır ve `ASGARI_ALAN` filtresiyle gürültüyü eler. Nesneleri alana göre sıralayıp bounding box, ağırlık merkezi ve en-boy oranını çizer.

### _16_Ders.py
Öklid mesafesine dayalı `MerkezIzleyici` ile çoklu nesne kimlik takibi yapar, yörünge izi çizer ve `CizgiSayaci` ile çizgiyi aşağı/yukarı geçen nesneleri sayar. Kaynak verilmezse hareketli sentetik sahne üzerinde çalışır.

### _17_Ders.py
`customtkinter` ve `PIL` tabanlı masaüstü kontrol paneli sunar; video/kamera açma, parlaklık/kontrast/eşik ayarları, fareyle yeşil/kırmızı ROI çizimi, ekran görüntüsü alma ve `ciktilar/` altına MP4 kayıt özelliklerini içerir.

### _18_Ders.py
Haar Cascade yüz tespiti ve kenar/kontur tabanlı plaka adayı bulma ile KVKK anonimleştirme yapar; bulanıklaştırma, mozaikleme ve düz kapatma yöntemlerini canlı kamera, resim veya sentetik sahnede karşılaştırır.

### _19_Ders.py
LAB+CLAHE dengeleme, HSV su rengi öğrenme, ufuk maskeleme ve MOG2 arka plan çıkarıcıyı birleştirerek su üstü hedef tespiti yapar; renk, hareket ve kesişim kipleri arasında geçiş sunar.

### _20_Ders.py
Su üstü hedef takibi üzerine `KomutUretici`, `Kalibrasyon`, `HizTakipcisi` ve `YasakBolge` modüllerini ekler; ihlal alarmı, HUD ve `ciktilar/telemetri.json` kaydı üretir.

### _21_Ders.py
`ultralytics` YOLOv8 (`yolov8s.pt`) ile kamera, resim ve videoda nesne tespiti yapar; güven eşiği deneyi, `yolov8n.pt`/`yolov8s.pt` hız kıyaslaması ve trafik sınıfı filtresi sunar.

### _22_Ders.py
YOLOv8 + ByteTrack (`lap` bağımlılığı ile) kullanarak sol/sağ şerit poligonlarında anlık ve toplam araç yoğunluğunu analiz eder; sonuçları `ciktilar/trafik_analizi.json` dosyasına kaydeder.
