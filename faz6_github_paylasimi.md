# Aşama 6 – GitHub Paylaşımı (10 Puan)

## Adım Adım Yükleme
1. GitHub'da **Public** (herkese açık) yeni bir repository oluştur.
2. Repository adını **`YSA-Quiz-OgrenciNo`** formatında ver (kendi öğrenci numaranı yaz).
3. Şu dosyaların repository içinde olduğundan emin ol:
   - `mnist_ysa_quiz.py` (veya `.ipynb`)
   - `README.md`
   - `ornek_egitim_goruntuleri.png`
   - `egitim_grafikleri.png`
   - `test_tahminleri.png`
   - `faz1_...md` – `faz6_...md` dosyaları (isteğe bağlı düzen için)
4. Terminal üzerinden yükleme komutları:
   ```bash
   git init
   git add .
   git commit -m "YSA MNIST el yazisi rakam tanima quiz cozumu"
   git branch -M main
   git remote add origin https://github.com/KULLANICI_ADIN/YSA-Quiz-OgrenciNo.git
   git push -u origin main
   ```
5. Google Classroom'a yalnızca GitHub profil linkini değil, doğrudan **`https://github.com/KULLANICI_ADIN/YSA-Quiz-OgrenciNo`** bağlantısını teslim et.
