# 🎯 Smart Object Tracking (Akıllı Nesne Takibi)

Gerçek zamanlı nesne takibi ve hareket algılama sistemi. OpenCV kullanarak webcam'den alınan görüntülerde hareketli nesneleri tespit eder, izler ve benzersiz ID'lerle işaretler.

## 📋 İçindekiler

- [Özellikler](#-özellikler)
- [Gereksinimler](#-gereksinimler)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Modüller](#-modüller)
- [Teknik Detaylar](#-teknik-detaylar)
- [Katkıda Bulunma](#-katkıda-bulunma)

## ✨ Özellikler

- **🎥 Gerçek Zamanlı İzleme**: Webcam üzerinden anlık nesne takibi
- **🔍 Otomatik Nesne Tespiti**: Arka plan çıkarma ile hareket eden nesneleri algılama
- **🏷️ Benzersiz ID Atama**: Her nesneye kalıcı kimlik numarası verme
- **📊 Centroid Hesaplama**: Nesne merkezlerini hesaplama ve izleme
- **📐 Bounding Box Çizimi**: Tespit edilen nesnelerin etrafına yeşil kutular
- **🎨 Görsel Feedback**: Frame sayısı, nesne sayısı ve ID bilgileri
- **⚡ Performanslı**: MOG2 algoritması ile hızlı işleme

## 📦 Gereksinimler

Projeyi çalıştırmak için aşağıdaki kütüphanelere ihtiyacınız var:

```
Python 3.7+
OpenCV (cv2)
NumPy
```

## 🚀 Kurulum

1. **Repoyu klonlayın:**
```bash
git clone https://github.com/faikaktss/Smart_Object_Tracking.git
cd Smart_Object_Tracking
```

2. **Gerekli kütüphaneleri yükleyin:**
```bash
pip install opencv-python numpy
```

veya:
```bash
pip install opencv-contrib-python numpy
```

## 💻 Kullanım

### 1. Temel Görüntü İşleme
Temel görüntü işleme operasyonlarını görmek için:

```bash
cd project_files
python temel_islem.py
```

**Gösterir:**
- Orijinal görüntü
- Grayscale (gri tonlama)
- Gaussian Blur (bulanıklaştırma)
- Threshold (eşikleme)

### 2. Arka Plan Çıkarma (Background Subtraction)
MOG2 algoritması ile arka plan öğrenme:

```bash
python background_subtraction.py
```

**Özellikler:**
- İlk 30 frame'de arka plan öğrenimi
- Beyaz = Hareket eden nesne
- Siyah = Arka plan

### 3. Kontur Tespiti (Contour Detection)
Nesneleri tespit edip çerçeveleme:

```bash
python contour_detection.py
```

**Gösterir:**
- Yeşil kutular = Tespit edilen nesneler
- Alan bilgisi (piksel²)
- Toplam nesne sayısı

### 4. Tam Nesne Takibi (Object Tracking) ⭐
Ana tracking sistemi:

```bash
python main.py
```

**Özellikler:**
- ✅ Nesne tespiti
- ✅ Benzersiz ID atama
- ✅ Centroid hesaplama ve takip
- ✅ Nesne sayısı gösterimi
- ✅ Frame bilgisi

**Görsel Elementler:**
- 🟢 Yeşil kutular = Nesneler
- 🔴 Kırmızı noktalar = Merkez (centroid)
- 🏷️ ID = Nesne numarası (sabit kalır)

### Programdan Çıkış
Tüm programlarda `Q` tuşuna basarak çıkabilirsiniz.

## 📂 Modüller

### `temel_islem.py`
Temel görüntü işleme operasyonları:
- Webcam'den görüntü alma
- Grayscale dönüşümü
- Gaussian Blur uygulama
- Threshold işlemi
- Birden fazla görüntüyü yan yana gösterme

### `background_subtraction.py`
Arka plan çıkarma modülü:
- MOG2 (Mixture of Gaussians 2) algoritması
- Gölge algılama (detectShadows=True)
- Morfolojik işlemler (MORPH_OPEN)
- Arka plan öğrenme süreci

### `contour_detection.py`
Kontur tespiti ve bounding box:
- Kontur bulma (findContours)
- Alan hesaplama (contourArea)
- Minimum alan filtresi (500 piksel²)
- Bounding rectangle çizimi
- Nesne sayma

### `main.py` ⭐
Ana object tracking sistemi:
- Centroid hesaplama
- Öklid mesafesi ile nesne eşleştirme
- Benzersiz ID yönetimi
- Maximum mesafe kontrolü (50 piksel)
- Çoklu nesne takibi

## 🔧 Teknik Detaylar

### Algoritma Akışı

1. **Görüntü Alma**
   - Webcam'den frame okuma
   - 640x480 boyutuna resize

2. **Arka Plan Modelleme**
   - MOG2 ile arka plan öğrenme
   - Foreground mask oluşturma

3. **Gürültü Azaltma**
   - Morfolojik açma (opening) işlemi
   - 5x5 eliptik kernel

4. **Kontur Tespiti**
   - Binary mask üzerinde kontur bulma
   - Minimum alan filtresi (>500 piksel²)

5. **Centroid Hesaplama**
   - Moment analizi (cv2.moments)
   - Merkez koordinatları: cx = M10/M00, cy = M01/M00

6. **Nesne Eşleştirme**
   - Öklid mesafesi hesaplama
   - En yakın centroid bulma
   - Max mesafe kontrolü (50 piksel)

7. **ID Yönetimi**
   - Yeni nesne = Yeni ID
   - Mevcut nesne = Eski ID korunur

### Parametreler

| Parametre | Değer | Açıklama |
|-----------|-------|----------|
| Frame boyutu | 640x480 | Görüntü çözünürlüğü |
| Minimum alan | 500 px² | Nesne tespiti için minimum alan |
| Max mesafe | 50 px | ID eşleştirme için maksimum mesafe |
| Kernel boyutu | 5x5 | Morfolojik işlem kernel'i |
| Kernel şekli | ELLIPSE | Eliptik yapılandırma elemanı |

### Kullanılan OpenCV Fonksiyonları

- `cv2.VideoCapture()` - Webcam erişimi
- `cv2.createBackgroundSubtractorMOG2()` - Arka plan çıkarma
- `cv2.morphologyEx()` - Morfolojik işlemler
- `cv2.findContours()` - Kontur bulma
- `cv2.contourArea()` - Alan hesaplama
- `cv2.moments()` - Moment analizi
- `cv2.boundingRect()` - Bounding box
- `cv2.rectangle()` - Dikdörtgen çizimi
- `cv2.circle()` - Daire çizimi
- `cv2.putText()` - Metin ekleme

## 🎓 Öğrenme Kaynakları

Bu proje aşağıdaki bilgisayarlı görü konularını içerir:

- **Background Subtraction**: Hareketli nesneleri statik arka plandan ayırma
- **MOG2 Algorithm**: Gaussian karışım modeli ile arka plan modelleme
- **Contour Detection**: Kenar tespiti ve şekil analizi
- **Morphological Operations**: Gürültü azaltma ve görüntü iyileştirme
- **Centroid Tracking**: Nesne merkezlerini takip etme
- **Object Tracking**: Çoklu nesne izleme ve ID yönetimi

## 🐛 Sorun Giderme

### Webcam Açılmıyor
```
Hata: "Webcam açılmadı!"
Çözüm: Webcam izinlerini kontrol edin veya başka bir kamera indeksi deneyin:
cap = cv2.VideoCapture(1)  # veya 2, 3, ...
```

### Görüntü Kalitesi Düşük
```
Çözüm: Frame boyutunu artırın:
frame = cv2.resize(frame, (1280, 720))
```

### Fazla Gürültü Var
```
Çözüm: Minimum alan değerini artırın:
if area > 1000:  # 500 yerine 1000
```

### Nesneler Kaybolup Tekrar Beliriyor
```
Çözüm: Maximum mesafe değerini artırın:
find_closest_centroid(centroid, objects, max_distance=100)
```

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyoruz! Lütfen:

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/YeniOzellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/YeniOzellik`)
5. Pull Request açın

## 📝 Notlar

- Proje eğitim amaçlı geliştirilmiştir
- Gerçek zamanlı işleme için yeterli işlemci gücü gereklidir
- Aydınlatma koşulları nesne tespitini etkileyebilir
- İyi sonuçlar için düz renkli arka plan önerilir

## 👨‍💻 Geliştirici

[@faikaktss](https://github.com/faikaktss)

## 📄 Lisans

Bu proje açık kaynaklıdır ve eğitim amaçlı kullanılabilir.

---

⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!

**🚀 İyi kodlamalar!**
