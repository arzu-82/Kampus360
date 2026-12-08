# Kampüs360

Akıllı Üniversite Yaşam Platformu — Flask tabanlı başlangıç sürümü.

## Özellikler
- Dinamik ana sayfa
- Etkinlik kartları
- `/api/events` JSON uç noktası
- `/health` yayın kontrol uç noktası
- Supabase bağlantısı yapılandırıldığında etkinlikleri PostgreSQL'den okuma
- Supabase henüz yapılandırılmadığında örnek etkinliklerle çalışma

## Yerelde çalıştırma
1. Python 3.11 veya 3.12 kurun.
2. Sanal ortam oluşturun: `python -m venv .venv`
3. Windows'ta etkinleştirin: `.venv\\Scripts\\activate`
4. Paketleri kurun: `pip install -r requirements.txt`
5. `.env.example` dosyasını `.env` olarak kopyalayın.
6. `python app.py` komutunu çalıştırın.
7. `http://127.0.0.1:5000` adresini açın.

## GitHub ve Render
- `.env` dosyasını GitHub'a yüklemeyin.
- Render'da New + > Web Service ile GitHub deposunu bağlayın.
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
- Render Environment bölümünde `SECRET_KEY`, `SUPABASE_URL`, `SUPABASE_KEY` değerlerini tanımlayın.

## Supabase
`sql/schema.sql` dosyasındaki SQL'i Supabase SQL Editor'da çalıştırın. `SUPABASE_URL` ve `SUPABASE_KEY` değerlerini Render ortam değişkenlerine girin. Gizli anahtarları tarayıcıya veya GitHub deposuna koymayın.

## Not
Bu başlangıç sürümünde etkinlik listeleme vardır. Üyelik, giriş, etkinlik kaydı, kulüp rolleri ve Gemini özellikleri sonraki geliştirme adımlarında eklenecektir.
