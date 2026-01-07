# 1. Base Image: Python 3.11'in hafif (slim) versiyonunu kullanıyoruz.
# Tam sürüm yerine 'slim' kullanarak boyutu yüzlerce MB azaltıyoruz.
FROM python:3.11-slim

# 2. Çalışma dizinini ayarla
WORKDIR /app

# 3. ÖNCE gereksinimleri kopyala ve yükle (Caching Stratejisi)
# Kodu kopyalamadan önce bunu yapıyoruz. Böylece kodunda bir virgül değiştirsen bile
# Docker tekrar 1GB'lık torch kütüphanesini indirmek zorunda kalmaz.
COPY requirements.txt .

# 4. Bağımlılıkları yükle
# --no-cache-dir: İndirilen önbellek dosyalarını siler, image küçülür.
RUN pip install --no-cache-dir -r requirements.txt

# 5. Şimdi uygulamanın geri kalanını kopyala
COPY . .

# 6. Uygulamanın çalışacağı portu belirt (Dokümantasyon amaçlı)
EXPOSE 8000

# 7. Konteyner başladığında çalışacak komut
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]