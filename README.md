# Bilgisayarlı Görü ile Yorgunluk ve Dikkat Takip Sistemi

Kamera görüntüsü üzerinden gerçek zamanlı göz açıklık oranını (**EAR - Eye Aspect Ratio**) hesaplayarak yorgunluk ve uykuya dalma belirtilerini tespit eden Python tabanlı prototip.

## Özellikler
- **Gerçek Zamanlı Yüz ve Göz Tespiti:** MediaPipe FaceLandmarker ile yüzdeki göz referans noktalarının (landmark) anlık takibi.
- **EAR Hesaplaması:** Göz kapakları arasındaki Öklid uzaklığı ile göz açıklık oranının ölçülmesi.
- **Sesli ve Görsel Uyarı:** Belirlenen eşik değerin altında belirli bir kare sayısı boyunca kalındığında ekranda kırmızı çerçeve/uyarı metni ve Pygame üzerinden sesli alarm tetiklenmesi.
- **Modüler Yapı:** Ayarlar (`config.py`), tespit mekanizması (`detector.py`), alarm (`alarm.py`) ve ana akış (`main.py`) ayrı modüller halinde düzenlenmiştir.

## Kurulum ve Çalıştırma

1. Repoyu klonlayın:
   ```bash
   git clone [https://github.com/merveyariz-ui/yorgunluk-takip-sistemi.git](https://github.com/merveyariz-ui/yorgunluk-takip-sistemi.git)
   cd yorgunluk-takip-sistemi
