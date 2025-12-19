# Smart Object Tracking

Profesyonel ve esnek bir nesne takip uygulaması. Bu proje, OpenCV kullanarak çeşitli yerleşik ve gelişmiş takip algoritmaları aracılığıyla gerçek zamanlı nesne takibi gerçekleştirir. Kullanıcı ilk karede hedef bölgeyi (ROI) manuel olarak seçer veya otomatik tespit modlarından birini kullanır; seçilen hedef, video boyunca takip edilir. Proje eğitim, prototip oluşturma ve küçük-orta ölçekli uygulamalar için uygundur.

- Dil: Python
- Uyumluluk: Python 3.8+
- Desteklenen tracker'lar: KCF, MIL, BOOSTING, TLD, MEDIANFLOW, CSRT, MOSSE (OpenCV sürümünüze bağlı olarak fark edilebilir)

---

İçindekiler
- [Özeti](#özeti)
- [Özellikler](#özellikler)
- [Hızlı Başlangıç](#hızlı-başlangıç)
  - [Gereksinimler](#gereksinimler)
  - [Kurulum](#kurulum)
  - [Çalıştırma Örnekleri](#çalıştırma-örnekleri)
- [Kullanım ve Argümanlar](#kullanım-ve-argümanlar)
- [Nasıl Çalışır?](#nasıl-çalışır)
- [Performans İpuçları](#performans-ipuçları)
- [Hata Ayıklama & Yaygın Sorunlar](#hata-ayıklama--yaygın-sorunlar)
- [Kod Yapısı ve Mimari](#kod-yapısı-ve-mimari)
- [Katkıda Bulunma](#katkıda-bulunma)
- [Lisans](#lisans)
- [İletişim](#iletişim)
- [Teşekkürler / Acknowledgements](#teşekkürler--acknowledgements)

---

## Özeti
Smart Object Tracking; farklı takip algoritmalarını kolayca denemenize, video dosyalarını veya canlı kamerayı kullanarak takip denemeleri yapmanıza, sonuçları kaydetmenize ve takip performansını değerlendirmek için FPS/başarı metrikleri görüntülemenize olanak tanır. Hem eğitim amaçlı hem de prototipleme aşamasında hızlı sonuç almak için tasarlanmıştır.

## Özellikler
- Birden çok OpenCV tracker desteği (KCF, MIL, BOOSTING, TLD, MEDIANFLOW, CSRT, MOSSE)
- Webcam (canlı) ve video dosyası ile çalışma
- Manuel ROI seçimi (fare ile kare üzerinde seçim) ve otomatik tespit (opsiyonel, proje eklemelerine bağlı)
- Sonuçları ekranda gösterme ve isteğe bağlı video dosyası olarak kaydetme
- Basit komut satırı arayüzü ile tracker seçimi ve ayarları
- FPS ve takip durumu göstergesi
- İyileştirilebilir modüler mimari: yeni tracker veya ön-işleme adımları eklenebilir

## Hızlı Başlangıç

### Gereksinimler
- Python 3.8 veya daha yeni
- OpenCV (tercihen contrib sürümü) — bazı tracker'lar için gereklidir (örn. CSRT, SIFT tabanlı modüller)
- NumPy
- (Opsiyonel) imutils (video işleme yardımcıları)

Örnek:
```bash
python --version
# Python 3.8 veya üzeri olmalı
```

### Kurulum
1. Depoyu klonlayın:
```bash
git clone https://github.com/faikaktss/Smart_Object_Tracking.git
cd Smart_Object_Tracking
```

2. Sanal ortam oluşturun (önerilir):
```bash
python -m venv .venv
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows
```

3. Bağımlılıkları kurun:
- Eğer repository içinde `requirements.txt` varsa:
```bash
pip install -r requirements.txt
```
- Aksi halde temel paketleri elle kurun:
```bash
pip install opencv-contrib-python numpy
# opsiyonel:
pip install imutils
```

> Not: `opencv-contrib-python` paketini kullanmak, CSRT gibi daha yeni tracker'lara erişim sağlar. Normal `opencv-python` bazı durumlarda yeterli olabilir ama önerilmez.

### Çalıştırma Örnekleri
Aşağıdaki örnek komutlar genel kullanım içindir. Projedeki ana script adı farklıysa (`smart_track.py`, `track.py`, `main.py` vs.) ona göre değiştirin.

- Webcam (varsayılan kaynak) ile çalıştırma:
```bash
python smart_tracking.py --tracker KCF
```

- Video dosyası ile çalıştırma:
```bash
python smart_tracking.py --tracker CSRT --video path/to/video.mp4 --output results/out.mp4
```

- Yardım:
```bash
python smart_tracking.py --help
```

## Kullanım ve Argümanlar
(Aşağıdaki argümanlar örnektir; gerçek parametre isimleri script içindeki argparser'a göre değişebilir. Lütfen `--help` ile doğrulayın.)

- `--tracker`  : Kullanılacak tracker adı. Örnek: KCF, MIL, BOOSTING, TLD, MEDIANFLOW, CSRT, MOSSE
- `--video`    : (Opsiyonel) İşlenecek video dosyasının yolu; verilmezse webcam kullanılır
- `--output`   : (Opsiyonel) Takip sonucu videosunun kaydedileceği dosya yolu
- `--source`   : (Opsiyonel) Kamera index veya RTSP/URL kaynağı
- `--show-fps` : Ekranda FPS bilgisi gösterilsin mi? (True/False)
- `--width` `--height` : (Opsiyonel) Girdi çözünürlüğünü yeniden boyutlandırma
- `--display`  : (Opsiyonel) Çıktıyı ekranda göster/ gizle
- `--save-json`: (Opsiyonel) Takip bounding box zaman serisini JSON olarak kaydet

Çalışırken yaygın klavye kontrolleri (genellikle):
- Fare ile ROI seçimi: İlk karede `space` veya `enter` ile onay (kullandığınız uygulamaya göre değişebilir)
- `q` veya `Esc` : Çıkış
- `p` : Duraklat / devam
- `r` : ROI'yi yeniden seç / tracker'ı yeniden başlat

(tam davranış için script içindeki yardım metnini kontrol edin)

## Nasıl Çalışır?
1. Girdi (webcam veya video) açılır ve ilk kare alınır.
2. Kullanıcı mouse ile hedef bölgeyi seçer (cv2.selectROI veya özelleştirilmiş GUI).
3. Seçilen ROI, tercih edilen tracker ile başlatılır.
4. Her yeni karede tracker güncellenir, bounding box çizilir ve takip durumu gösterilir.
5. İsteğe bağlı olarak çıktı video dosyasına yazılır ve/veya takip metrikleri kaydedilir.
6. Takip başarısız olursa (tracker drift, görünürlük kaybı vb.) ekrana uyarı verilir; kullanıcı yeniden ROI seçebilir veya farklı tracker deneyebilir.

## Performans İpuçları
- Tracker seçimi video içeriğine göre değişir:
  - KCF: Genel amaçlı ve hızlı
  - CSRT: Daha yüksek doğruluk, fakat daha yavaş
  - MOSSE: Çok hızlı, fakat düşük doğruluk
  - MEDIANFLOW: Pürüzsüz hareketlerde iyi, ani hareketlerde başarısız olabilir
- Daha yüksek FPS için:
  - Girdi çözünürlüğünü küçültün (ör. 640x480)
  - Daha hafif tracker (MOSSE, KCF) kullanın
  - Görüntü ön-işleme (ROI kırpma) ile işlem hacmini azaltın
- GPU hızlandırma: OpenCV tracker'ların çoğu CPU tabanlıdır; daha büyük ölçekli gerçek zamanlı uygulamalarda özel GPU tabanlı modeller düşünün (örn. DeepSort + YOLO).

## Hata Ayıklama & Yaygın Sorunlar
- Kamera açılamıyor:
  - Başka bir uygulama kamerayı kullanıyor olabilir.
  - Farklı kamera index deneyin (0, 1, 2...).
- OpenCV import hatası:
  - `pip install opencv-contrib-python` ile tekrar kurun.
- Belirli tracker çalışmıyor:
  - Bazı tracker'lar yalnızca contrib paketinde mevcut olabilir (CSRT).
  - OpenCV sürümünüzü kontrol edin.
- Takip sık sık kaybediliyor:
  - ROI çok küçük veya hedef hızla hareket ediyor olabilir.
  - Arka planda benzer görüntü desenleri varsa tracker karıştırabilir.
  - Daha uygun bir tracker veya tekrar tanımlama (re-detection) mekanizması ekleyin.

## Kod Yapısı ve Mimari
(Depodaki gerçek dosya isimleri değişebileceği için buradaki yapı önerisel ve örnektir.)

- smart_tracking.py — Ana çalıştırma scripti, CLI argümanları, giriş/çıkış yönetimi
- trackers/
  - factory.py — Desteklenen tracker'ları oluşturur
  - kcf.py, csrt.py, mosse.py — Tracker sarmalayıcıları (opsiyonel)
- utils/
  - video.py — Video okuma/yazma yardımcıları
  - viz.py — Görselleştirme (bounding box, FPS)
- requirements.txt — Proje bağımlılıkları
- examples/ — Örnek kullanım ve demo videoları

Bu modüler yapı, yeni tracker, ön-işleme adımı veya kayıt formatı eklemeyi kolaylaştırır.

