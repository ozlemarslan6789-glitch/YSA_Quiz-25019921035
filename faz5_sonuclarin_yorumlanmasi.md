# Aşama 5 – Sonuçların Yorumlanması (20 Puan)

## 1. Görüntüleri neden normalize ettiniz?
Görüntü pikselleri başlangıçta 0 ile 255 arasında değerler alır. Bu değerleri 255'e bölerek 0–1 aralığına çektiğimizde, sinir ağındaki gradyan inişi (gradient descent) ve ağırlık güncellemeleri daha dengeli ve hızlı gerçekleşir. Ayrıca büyük sayısal değerlerin yol açabileceği gradyan patlaması/kararsızlık sorunlarını azaltır ve modelin daha kısa sürede daha iyi sonuca ulaşmasına yardımcı olur.

## 2. Çıkış katmanında neden 10 nöron kullandınız?
MNIST veri seti 0, 1, 2, 3, 4, 5, 6, 7, 8 ve 9 olmak üzere toplam **10 farklı rakam sınıfından** oluşmaktadır. Çok sınıflı sınıflandırma probleminde her bir nöron bir rakam sınıfına karşılık gelir ve o sınıfa ait olma olasılığını üretir.

## 3. Softmax aktivasyon fonksiyonunun görevi nedir?
Softmax fonksiyonu, çıkış katmanındaki nöronlardan gelen ham sayısal değerleri (logits) 0 ile 1 arasında olasılık değerlerine dönüştürür. Tüm çıkış nöronlarının olasılık değerlerinin toplamı **1**'e eşittir. En yüksek olasılık değerine sahip olan nöronun indeksi, modelin tahmin ettiği rakam olarak seçilir.

## 4. 60.000 eğitim örneği, 64 batch size ve 5 epoch için iterasyon hesabı
- **1 epoch içerisindeki iterasyon (adım) sayısı:**
  $$\frac{60.000}{64} = 937,5$$
  Son eksik batch (32 örnek) de işleneceği için yukarı yuvarlanır: **938 iterasyon / epoch**.
- **Toplam iterasyon sayısı (5 epoch):**
  $$938 \times 5 = \mathbf{4.690 \text{ iterasyon}}$$

## 5. Modelinizin başarı oranı nedir? Performansı artırmak için neler yapılabilir?
- Modelin test veri seti üzerindeki ölçüm sonuçları:
  - **Test Kaybı (Loss):** `0.0824`
  - **Test Doğruluğu (Accuracy):** `%97.52`
  - *(5. epoch sonunda eğitim doğruluğu `%98.65`, doğrulama doğruluğu ise `%97.77` olarak ölçülmüştür.)*
- **Performansı artırmak için yapılabilecekler:**
  - Epoch sayısını artırmak (örn. 10–15 epoch ve `EarlyStopping` eklemek).
  - Gizli katmanlarda **Dropout** kullanarak aşırı öğrenmeyi (overfitting) azaltmak.
  - Görüntü işleme için klasik tam bağlı (Dense) ağ yerine **Evrişimli Sinir Ağı (CNN – Conv2D + MaxPooling2D)** kullanmak.
  - **Veri artırma (Data Augmentation):** Görüntülere küçük döndürme, kaydırma veya yakınlaştırma uygulamak.
  - Öğrenme oranı (learning rate) ve nöron sayısı gibi hiperparametreleri optimize etmek.
