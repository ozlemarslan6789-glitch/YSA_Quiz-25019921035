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
