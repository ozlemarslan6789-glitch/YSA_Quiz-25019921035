# Aşama 1 – Veri Setinin Hazırlanması (15 Puan)

## Yapılacaklar
- MNIST veri setini yükle.
- Eğitim ve test verilerinin boyutlarını ekrana yazdır.
- Veri setinden 5 örnek görüntüyü etiketleriyle birlikte göster.
- Görüntüleri 0-1 aralığına normalize et.

## Python Kodu (`asama1_veri.py`)

```python
import tensorflow as tf
from tensorflow.keras.datasets import mnist
import matplotlib.pyplot as plt
import numpy as np

# 1. MNIST veri setini yükleme
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# 2. Eğitim ve test verilerinin boyutlarını yazdırma
print("Eğitim görüntüleri boyutu (x_train):", x_train.shape)
print("Eğitim etiketleri boyutu (y_train):", y_train.shape)
print("Test görüntüleri boyutu (x_test):", x_test.shape)
print("Test etiketleri boyutu (y_test):", y_test.shape)

# 3. Veri setinden 5 örnek görüntüyü etiketleriyle gösterme ve kaydetme
plt.figure(figsize=(10, 3))
for i in range(5):
    plt.subplot(1, 5, i + 1)
    plt.imshow(x_train[i], cmap="gray")
    plt.title(f"Etiket: {y_train[i]}")
    plt.axis("off")
plt.suptitle("Eğitim Setinden 5 Örnek Görüntü")
plt.tight_layout()
plt.savefig("ornek_egitim_goruntuleri.png")
plt.show()

# 4. Görüntüleri normalize etme (0-255 aralığından 0-1 aralığına)
x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0

print(f"\nNormalizasyon sonrası piksel aralığı: min={x_train.min()}, max={x_train.max()}")
```
