# Smart Object Tracking

Akıllı nesne takip sistemi — Hem manuel hem de otomatik nesne seçimi yapabilen, çoklu algoritma destekli, performans kaydı alabilen gelişmiş bir takip projesi.  OpenCV ile gerçek zamanlı çalışır.

## 🧠 Neden "Smart"?

Bu sadece basit bir takip projesi değil.  Akıllı özellikleriyle öne çıkıyor:

- 🖱️ **Esnek Seçim**: Fareyle manuel seçim veya otomatik algılama
- 📊 **Performans Kaydı**: Takip başarısını ölçüp kayıt altına alın
- 🎯 **Çoklu Algoritma**:  Farklı senaryolar için farklı algoritmalar
- 💾 **Sonuç Kaydetme**: Video çıktısı ve istatistikler
- ⚡ **Optimize Edilmiş**: Gerçek zamanlı performans için ayarlanmış

## ✨ Özellikler

### Temel Özellikler
- ✅ Gerçek zamanlı nesne takibi
- ✅ Video dosyası ve webcam desteği
- ✅ 5 farklı takip algoritması (KCF, MIL, BOOSTING, TLD, MEDIANFLOW)
- ✅ Fare ile kolay ROI (Region of Interest) seçimi
- ✅ Otomatik nesne algılama modu

### Gelişmiş Özellikler
- 📹 **Video Kayıt**: Takip sonuçlarını videoya kaydedin
- 📈 **FPS Göstergesi**: Anlık performans bilgisi
- 🎨 **Görsel Geri Bildirim**: Renkli sınırlayıcı kutular
- 📝 **Log Sistemi**: Detaylı performans logları
- ⏱️ **Süre Hesaplama**: Takip ne kadar sürdü? 

## 🔧 Kurulum

### Gereksinimler

```bash
pip install opencv-python
pip install opencv-contrib-python
pip install numpy
```

İsteğe bağlı (gelişmiş özellikler için):
```bash
pip install pandas  # İstatistik kayıtları için
pip install matplotlib  # Grafik çizimi için
```

### Projeyi İndirin

```bash
git clone https://github.com/faikaktss/Smart_Object_Tracking.git
cd Smart_Object_Tracking
```

## 🚀 Hızlı Başlangıç

### Temel Kullanım

```bash
python smart_tracking.py
```

### Video Dosyası ile Kullanım

```bash
python smart_tracking.py --video your_video.mp4
```

### Özel Algoritma ile Başlatma

```bash
python smart_tracking.py --tracker KCF
```

## 🎮 Kullanım Kılavuzu

### Manuel Seçim Modu

1. Program başladığında ilk kare durur
2. Fareyle takip etmek istediğiniz nesneyi çerçeveleyin
3. **SPACE** veya **ENTER** ile onaylayın
4. Takip otomatik başlar

### Otomatik Algılama Modu

Otomatik mod ile başlatın: 
```bash
python smart_tracking.py --auto-detect
```

Sistem en belirgin nesneyi otomatik seçer ve takibe başlar.

### Klavye Kısayolları

| Tuş | İşlev |
|-----|-------|
| **SPACE** | Seçimi onayla / Duraklat |
| **R** | ROI'yi yeniden seç |
| **S** | Ekran görüntüsü kaydet |
| **V** | Video kaydını başlat/durdur |
| **Q / ESC** | Çıkış |
| **1-5** | Algoritma değiştir (çalışırken) |

## 🎯 Takip Algoritmaları

### KCF (Varsayılan) - ⭐ Önerilen
```python
tracker = cv2.TrackerKCF_create()
```
- **Hız**: Çok hızlı
- **Doğruluk**:  Yüksek
- **Kullanım**: Genel amaçlı, çoğu senaryo için ideal

### MIL
```python
tracker = cv2.TrackerMIL_create()
```
- **Hız**: Orta
- **Doğruluk**: İyi
- **Kullanım**: Kısmi oklüzyon (nesne gizlenme) durumları

### BOOSTING
```python
tracker = cv2.TrackerBOOSTING_create()
```
- **Hız**: Yavaş
- **Doğruluk**: Çok yüksek
- **Kullanım**: Doğruluğun kritik olduğu yerler

### TLD
```python
tracker = cv2.TrackerTLD_create()
```
- **Hız**: Orta
- **Doğruluk**: Yüksek
- **Kullanım**:  Nesne kaybolup tekrar görünüyor

### MEDIANFLOW
```python
tracker = cv2.TrackerMedianFlow_create()
```
- **Hız**: Hızlı
- **Doğruluk**: Orta
- **Kullanım**: Yavaş ve tahmin edilebilir hareketler

## 📊 Performans ve Kayıt

### Video Kaydetme

Program çalışırken **V** tuşuna basın.  Takip edilen nesne ile birlikte video kaydedilir: 

```python
# Kayıt otomatik olarak output/ klasörüne kaydedilir
output/tracked_video_20260115_143022. avi
```

### Performans Logları

Her oturum otomatik olarak kaydedilir: 

```
logs/tracking_session_20260115_143022.txt
```

Log içeriği:
- Başlangıç zamanı
- Kullanılan algoritma
- Ortalama FPS
- Toplam işlenen frame sayısı
- Başarısız frame sayısı
- Takip başarı oranı (%)

### İstatistik Görüntüleme

```bash
python view_stats.py
```

Tüm takip oturumlarının grafiklerini gösterir. 

## 🎨 Özelleştirme

### Renk Değiştirme

```python
# config.py dosyasında
BBOX_COLOR = (0, 255, 0)  # Yeşil
TEXT_COLOR = (255, 255, 255)  # Beyaz
```

### FPS Limiti

```python
# Sistem performansını korumak için
MAX_FPS = 30
```

### Kayıt Ayarları

```python
# Video codec seçimi
FOURCC = cv2.VideoWriter_fourcc(*'XVID')
```

## 💡 Kullanım Senaryoları

### Güvenlik ve Gözetim
- 🏢 Şüpheli hareketlerin takibi
- 🚗 Otopark araç izleme
- 👤 İnsan akışı analizi

### Spor Analizi
- ⚽ Top takibi
- 🏃 Sporcu performans analizi
- 🎾 Oyun istatistikleri

### Otomasyon ve Robotik
- 🤖 Hedef takip sistemleri
- 🚁 Drone navigasyonu
- 🏭 Üretim hattı kalite kontrol

### Araştırma ve Eğitim
- 📚 Bilgisayar görüsü laboratuvarları
- 🎓 Akademik projeler
- 🔬 Algoritma karşılaştırma çalışmaları

## 🛠️ Gelişmiş Kullanım

### Çoklu Nesne Takibi (Yakında)

```python
# Birden fazla nesne için
python smart_tracking.py --multi-object --max-objects 5
```

### ROI Önceden Tanımlama

```python
# Belirli bir bölgeyi takip et
python smart_tracking.py --roi 100,100,200,200
```

### Batch İşleme

```python
# Klasördeki tüm videoları işle
python batch_tracking.py --input videos/ --output results/
```

## 🐛 Sorun Giderme

**"Tracker oluşturulamadı" hatası?**  
→ `opencv-contrib-python` kurulu olduğundan emin olun.

**Takip çok yavaş?**  
→ KCF veya MEDIANFLOW algoritmasını deneyin.  
→ Video çözünürlüğünü düşürün:  `--scale 0.5`

**Nesne sık kayboluyor?**  
→ TLD algoritmasını kullanın.  
→ Aydınlatma koşullarını iyileştirin.

**Video kaydedilmiyor?**  
→ `output/` klasörünün var olduğundan emin olun.  
→ Disk alanınızı kontrol edin. 

## 📈 Performans İpuçları

1. **Doğru algoritma seçin**:  Senaryonuza uygun olanı kullanın
2. **Çözünürlüğü ayarlayın**: Düşük çözünürlük = daha hızlı
3. **ROI boyutunu optimize edin**: Çok büyük veya küçük seçmeyin
4. **İyi aydınlatma**:  Net görüntü = iyi takip
5. **Karmaşık arka plandan kaçının**: Sade arka plan daha iyi

## 🤝 Katkıda Bulunun

Bu proje açık kaynaklıdır ve katkılarınızı bekliyoruz! 

- ⭐ Beğendiyseniz yıldız verin
- 🐛 Hata raporu:  [Issue açın](https://github.com/faikaktss/Smart_Object_Tracking/issues)
- 💡 Yeni özellik önerisi: Discussion başlatın
- 🔧 Kod katkısı: Pull request gönderin

## 📚 Dokümantasyon

Detaylı dokümantasyon için: 
- [Wiki sayfası](https://github.com/faikaktss/Smart_Object_Tracking/wiki)
- [API Referansı](https://github.com/faikaktss/Smart_Object_Tracking/wiki/API)
- [Örnek projeler](https://github.com/faikaktss/Smart_Object_Tracking/tree/main/examples)

## 📄 Lisans

Bu proje açık kaynak kodludur. Eğitim, araştırma ve ticari olmayan kullanım için özgürce kullanabilirsiniz.

## 🙏 Teşekkürler


