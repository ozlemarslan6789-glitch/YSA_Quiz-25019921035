# Yapay Sinir Ağı ile El Yazısı Rakam Tanıma (MNIST)

## Öğrenci Bilgileri
- **Ad Soyad:** [Adın Soyadın]
- **Öğrenci Numarası:** [Öğrenci Numaran]

## Projenin Amacı
MNIST veri setini kullanarak 0–9 arasındaki el yazısı rakamları sınıflandırabilen bir Yapay Sinir Ağı (YSA) modeli geliştirmek, eğitmek, test etmek ve sonuçları görselleştirip yorumlamak.

## Kullanılan Veri Seti
- **MNIST** (60.000 eğitim, 10.000 test görüntüsü, 28×28 piksel gri tonlamalı rakam görüntüleri).

## Kullanılan Teknolojiler ve Kütüphaneler
- Python
- TensorFlow / Keras
- NumPy
- Matplotlib

## Model Mimarisi ve Eğitim Parametreleri
- **Giriş Katmanı:** Flatten (28×28 → 784)
- **Gizli Katman 1:** Dense (128 nöron, ReLU)
- **Gizli Katman 2:** Dense (64 nöron, ReLU)
- **Çıkış Katmanı:** Dense (10 nöron, Softmax)
- **Optimizer:** Adam
- **Loss Function:** Sparse Categorical Crossentropy
- **Metrik:** Accuracy
- **Epoch:** 5
- **Batch Size:** 64

## Model Başarı Oranı
- **Test Loss:** [Çıktıdaki değeri yaz]
- **Test Accuracy:** [Çıktıdaki % değerini yaz]

## Görseller
- Eğitim Setinden Örnekler: `ornek_egitim_goruntuleri.png`
- Eğitim Doğruluk ve Kayıp Grafikleri: `egitim_grafikleri.png`
- Test Seti Tahminleri: `test_tahminleri.png`

## Aşama 5 – Soruların Cevapları
1. **Görüntüleri neden normalize ettiniz?**  
   Piksel değerlerini 0–255 aralığından 0–1 aralığına çekmek, eğitimin daha hızlı, kararlı ve gradyan güncellemelerinin daha dengeli gerçekleşmesini sağlar.
2. **Çıkış katmanında neden 10 nöron kullandınız?**  
   Veri setinde 0'dan 9'a kadar 10 farklı rakam sınıfı bulunduğu için her sınıfı bir nöron temsil eder.
3. **Softmax aktivasyon fonksiyonunun görevi nedir?**  
   Çıkış değerlerini toplamı 1 olan olasılıklara dönüştürür ve en yüksek olasılıklı sınıfın tahmin edilmesini sağlar.
4. **İterasyon hesabı (60.000 örnek, batch size 64, 5 epoch):**  
   60.000 / 64 = 937,5 → Son eksik batch de işlendiği için **1 epoch = 938 iterasyon**.  
   Toplamda 938 × 5 = **4.690 iterasyon**.
5. **Modelin başarı oranı ve iyileştirme önerileri:**  
   Yaklaşık %[kendi sonucunu yaz] başarı elde edilmiştir. Performansı artırmak için CNN mimarisi, Dropout, veri artırma (Data Augmentation) ve daha fazla epoch/hiperparametre optimizasyonu kullanılabilir.
