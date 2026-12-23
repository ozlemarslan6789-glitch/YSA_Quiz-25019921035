# Aşama 2 – Yapay Sinir Ağı Modelinin Oluşturulması (20 Puan)

## Model Gereksinimleri
- Giriş katmanı (`Flatten(input_shape=(28, 28))` -> 784 nöron)
- En az iki gizli katman (`Dense(128)` ve `Dense(64)`)
- Gizli katmanlarda `ReLU` aktivasyon fonksiyonu
- 10 nöronlu çıkış katmanı (`Dense(10)`)
- Çıkış katmanında `Softmax` aktivasyon fonksiyonu

## Python Kodu (`asama2_model.py`)

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Flatten, Dense

# Modelin oluşturulması
model = Sequential([
    Flatten(input_shape=(28, 28)),       # Giriş katmanı: 28x28 = 784 nöron
    Dense(128, activation="relu"),       # 1. Gizli katman (ReLU)
    Dense(64, activation="relu"),        # 2. Gizli katman (ReLU)
    Dense(10, activation="softmax")      # Çıkış katmanı (10 nöron, Softmax)
])

# Model mimarisini ve parametre sayılarını ekrana yazdırma
model.summary()
```

## Parametre Hesabı Özeti
- **Flatten:** 0 parametre (28x28 boyutunu 784 boyutlu vektöre çevirir).
- **1. Gizli Katman (Dense 128):** (784 × 128) + 128 bias = **100.480** parametre.
- **2. Gizli Katman (Dense 64):** (128 × 64) + 64 bias = **8.256** parametre.
- **Çıkış Katmanı (Dense 10):** (64 × 10) + 10 bias = **650** parametre.
- **Toplam:** **109.386** eğitilebilir parametre.
