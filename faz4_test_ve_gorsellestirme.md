# Aşama 4 – Modelin Test Edilmesi ve Görselleştirilmesi (20 Puan)

## Yapılacaklar
- Modeli test veri seti üzerinde değerlendir.
- Test doğruluğunu (`accuracy`) ve kayıp değerini (`loss`) ekrana yazdır.
- Eğitim doğruluğu ve kayıp grafiklerini oluşturup kaydet.
- Test veri setinden 5 farklı görüntü seçip modelin tahminlerini ve gerçek etiketlerini göster.

## Python Kodu (`asama4_test_gorsellestirme.py`)

```python
import numpy as np
import matplotlib.pyplot as plt

# 1. Test seti üzerinde değerlendirme
test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"Test Kaybı (Loss): {test_loss:.4f}")
print(f"Test Doğruluğu (Accuracy): %{test_accuracy * 100:.2f}")

# 2. Eğitim doğruluğu ve kayıp grafikleri
plt.figure(figsize=(12, 4))

# Doğruluk (Accuracy) Grafiği
plt.subplot(1, 2, 1)
plt.plot(history.history["accuracy"], label="Eğitim Doğruluğu")
plt.plot(history.history["val_accuracy"], label="Doğrulama Doğruluğu")
plt.title("Model Doğruluk Grafiği")
plt.xlabel("Epoch")
plt.ylabel("Doğruluk (Accuracy)")
plt.legend()
plt.grid(True)

# Kayıp (Loss) Grafiği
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
plt.show()

# 3. Test veri setinden 5 farklı görüntünün tahmin sonuçları
predictions = model.predict(x_test[:5])

plt.figure(figsize=(10, 3))
for i in range(5):
    predicted_label = np.argmax(predictions[i])
    true_label = y_test[i]
    plt.subplot(1, 5, i + 1)
    plt.imshow(x_test[i], cmap="gray")
    plt.title(f"Tahmin: {predicted_label}\nGerçek: {true_label}")
    plt.axis("off")

plt.suptitle("Test Seti Tahmin Sonuçları")
plt.tight_layout()
plt.savefig("test_tahminleri.png")
plt.show()
```
