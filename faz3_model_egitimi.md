# Aşama 3 – Modelin Eğitilmesi (15 Puan)

## Eğitim Parametreleri
- **Optimizer:** Adam
- **Epoch:** 5
- **Batch size:** 64
- **Loss Function:** `sparse_categorical_crossentropy` (etiketler one-hot değil, 0-9 tam sayı olduğu için)
- **Metrik:** `accuracy`

## Python Kodu (`asama3_egitim.py`)

```python
# Modelin derlenmesi
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Modelin eğitilmesi
history = model.fit(
    x_train,
    y_train,
    epochs=5,
    batch_size=64,
    validation_split=0.1,
    verbose=1
)
```
