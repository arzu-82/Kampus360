# Kampüs360 — Eskişehir Öğrenci Platformu

Eskişehir'de öğrenim gören tüm üniversite öğrencilerine açık, ortak etkinlik ve kampüs yaşam platformu.

## Bu sürümde
- Yenilenmiş, mobil uyumlu ana sayfa
- Üniversiteye göre etkinlik filtreleme altyapısı
- Anadolu Üniversitesi, Eskişehir Osmangazi Üniversitesi ve Eskişehir Teknik Üniversitesi resmî etkinlik kaynaklarına bağlantılar
- Etkinlik kartlarında kaynak ve başvuru bağlantısı alanları
- Flask JSON API: `/api/events`, `/api/universities`
- Sağlık kontrolü: `/health`
- Supabase etkinlik şeması ve kaynak kayıtları: `sql/schema.sql`

## Resmî etkinlik kaynakları
- Anadolu Üniversitesi: https://www.anadolu.edu.tr/etkinlikler
- ESOGÜ: https://www.ogu.edu.tr/Web/
- ESOGÜ SKS: https://sks.ogu.edu.tr/Etkinlik/Index
- ESTÜ: https://eskisehir.edu.tr/tr/Etkinlik

## Yerelde çalıştırma
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

## Render
Build: `pip install -r requirements.txt`
Start: `gunicorn app:app`

Render Environment Variables: `SECRET_KEY`, `SUPABASE_URL`, `SUPABASE_KEY`.

## Önemli geliştirme notu
Bu commit resmî kaynak dizinini ve etkinlik verisi alanlarını hazırlar. Kaynak sayfaların otomatik taranması henüz etkin değildir; sayfa yapısı/izinleri doğrulanmadan etkinlikler otomatik içeri alınmaz. Etkinlik başvurusu, öğrenci hesabı ve yönetici onayı sonraki güvenli geliştirme adımlarıdır. Gerçek kullanıcı bilgisi toplamadan önce kimlik doğrulama, yetkilendirme, KVKK metinleri ve veritabanı politikaları tamamlanmalıdır.
