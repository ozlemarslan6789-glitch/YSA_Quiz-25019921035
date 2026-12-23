import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Flatten, Dense

# --- AŞAMA 1: Veri Setinin Hazırlanması ---
(x_train, y_train), (x_test, y_test) = mnist.load_data()

print("Eğitim görüntüleri boyutu:", x_train.shape)
print("Eğitim etiketleri boyutu:", y_train.shape)
print("Test görüntüleri boyutu:", x_test.shape)
print("Test etiketleri boyutu:", y_test.shape)

plt.figure(figsize=(10, 3))
for i in range(5):
    plt.subplot(1, 5, i + 1)
    plt.imshow(x_train[i], cmap="gray")
    plt.title(f"Etiket: {y_train[i]}")
    plt.axis("off")
plt.suptitle("Eğitim Setinden 5 Örnek Görüntü")
plt.tight_layout()
plt.savefig("ornek_egitim_goruntuleri.png")
plt.close()

x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0

# --- AŞAMA 2: Modelin Oluşturulması ---
model = Sequential([
    Flatten(input_shape=(28, 28)),
    Dense(128, activation="relu"),
    Dense(64, activation="relu"),
    Dense(10, activation="softmax")
])

model.summary()

# --- AŞAMA 3: Modelin Eğitilmesi ---
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

history = model.fit(
    x_train,
    y_train,
    epochs=5,
    batch_size=64,
    validation_split=0.1,
    verbose=1
)

# --- AŞAMA 4: Test ve Görselleştirme ---
test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"\nTest Kaybı (Loss): {test_loss:.4f}")
print(f"Test Doğruluğu (Accuracy): %{test_accuracy * 100:.2f}")

plt.figure(figsize=(12, 4))
plt.subplot(1, 2, 1)
plt.plot(history.history["accuracy"], label="Eğitim Doğruluğu")
plt.plot(history.history["val_accuracy"], label="Doğrulama Doğruluğu")
plt.title("Model Doğruluk Grafiği")
plt.xlabel("Epoch")
plt.ylabel("Doğruluk (Accuracy)")
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(history.history["loss"], label="Eğitim Kaybı")
plt.plot(history.history["val_loss"], label="Doğrulama Kaybı")
plt.title("Model Kayıp Grafiği")
plt.xlabel("Epoch")
plt.ylabel("Kayıp (Loss)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("egitim_grafikleri.png")
plt.close()

predictions = model.predict(x_test[:5])
plt.figure(figsize=(10, 3))
for i in range(5):
    pred_label = np.argmax(predictions[i])
    true_label = y_test[i]
    plt.subplot(1, 5, i + 1)
    plt.imshow(x_test[i], cmap="gray")
    plt.title(f"Tahmin: {pred_label}\nGerçek: {true_label}")
    plt.axis("off")

plt.suptitle("Test Seti Tahmin Sonuçları")
plt.tight_layout()
plt.savefig("test_tahminleri.png")
plt.close()

print("Tüm grafikler ve görseller başarıyla kaydedildi.")
