import os
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only-change-me")

# Eskişehir'de öğrenim gören tüm öğrenciler platformu kullanabilir.
UNIVERSITIES = [
    "Anadolu Üniversitesi",
    "Eskişehir Osmangazi Üniversitesi",
    "Eskişehir Teknik Üniversitesi",
    "Diğer / Eskişehir'de öğrenim görüyorum",
]

EVENT_SOURCES = [
    {"name": "Anadolu Üniversitesi", "short": "ANADOLU", "url": "https://www.anadolu.edu.tr/etkinlikler", "kind": "Resmî etkinlik takvimi"},
    {"name": "Eskişehir Osmangazi Üniversitesi", "short": "ESOGÜ", "url": "https://www.ogu.edu.tr/Web/", "kind": "Üniversite etkinlikleri"},
    {"name": "ESOGÜ Sağlık, Kültür ve Spor", "short": "ESOGÜ SKS", "url": "https://sks.ogu.edu.tr/Etkinlik/Index", "kind": "Öğrenci kulübü etkinlikleri"},
    {"name": "Eskişehir Teknik Üniversitesi", "short": "ESTÜ", "url": "https://eskisehir.edu.tr/tr/Etkinlik", "kind": "Resmî etkinlik takvimi"},
]

# Supabase bağlanana ve otomatik kaynak entegrasyonu kurulana kadar
# resmî üniversite takvimlerinde doğrulanan yaklaşan etkinlikler gösterilir.
# Kaynak bağlantıları her kartta bulunur; tarihler değişebileceği için kaynağı kontrol edin.
FALLBACK_EVENTS = [
    {"id": "au-20261208-1", "title": "Fundamentals of Audit'26", "description": "Denetim Kulübü tarafından düzenlenen konferans.", "event_date": "08 Aralık 2026 • 09.00–17.00", "location": "Anadolu Üniversitesi", "category": "Konferans", "university": "Anadolu Üniversitesi", "source_url": "https://www.anadolu.edu.tr/etkinlikler"},
    {"id": "au-20261208-2", "title": "Lilian Tonella Tüzün – Piyano Sınıf Konseri", "description": "Devlet Konservatuvarı etkinliği.", "event_date": "08 Aralık 2026 • 13.00–14.00", "location": "Devlet Konservatuvarı", "category": "Konser", "university": "Anadolu Üniversitesi", "source_url": "https://www.anadolu.edu.tr/etkinlikler"},
    {"id": "au-20261208-3", "title": "İrem Çelikten Hepgüler – Piyano Resitali", "description": "Devlet Konservatuvarı etkinliği.", "event_date": "08 Aralık 2026 • 19.00–19.30", "location": "Devlet Konservatuvarı", "category": "Konser", "university": "Anadolu Üniversitesi", "source_url": "https://www.anadolu.edu.tr/etkinlikler"},
    {"id": "au-20261209-1", "title": "Erişilebilir Erasmus: Hareketlilik Fırsatlarını Keşfet, Deneyimlerini Paylaş!", "description": "Uluslararası hareketlilik fırsatları hakkında etkinlik.", "event_date": "09 Aralık 2026 • 10.00–12.00", "location": "Anadolu Üniversitesi", "category": "Seminer", "university": "Anadolu Üniversitesi", "source_url": "https://www.anadolu.edu.tr/etkinlikler"},
    {"id": "au-20261209-2", "title": "Akademik Metin Yazımı ve Çevirisinde Yapay Zekâ Kullanımı", "description": "Yapay zekânın akademik yazım ve çevirideki rolü üzerine etkinlik.", "event_date": "09 Aralık 2026 • 13.00–15.00", "location": "Lisansüstü Eğitim Enstitüsü", "category": "Seminer", "university": "Anadolu Üniversitesi", "source_url": "https://www.anadolu.edu.tr/etkinlikler"},
    {"id": "au-20261209-3", "title": "Öfke Kontrolü Semineri", "description": "Psikolojik Danışma ve Rehberlik Merkezi etkinliği.", "event_date": "09 Aralık 2026 • 14.00–15.00", "location": "Anadolu Üniversitesi", "category": "Seminer", "university": "Anadolu Üniversitesi", "source_url": "https://www.anadolu.edu.tr/etkinlikler"},
    {"id": "esogu-20261210-1", "title": "Kültür Günü", "description": "Uluslararası Öğrenciler Kulübü etkinliği.", "event_date": "10 Aralık 2026", "location": "ESOGÜ", "category": "Kültür", "university": "Eskişehir Osmangazi Üniversitesi", "source_url": "https://sks.ogu.edu.tr/Etkinlik/Index"},
    {"id": "au-20261210-1", "title": "Vergi, Vergi Bilinci, Servetlerin Vergilendirmesi ve Mali Müşavirlik Mesleği", "description": "Mali konularda bilgilendirici etkinlik.", "event_date": "10 Aralık 2026 • 10.00–12.00", "location": "EMYO", "category": "Panel", "university": "Anadolu Üniversitesi", "source_url": "https://www.anadolu.edu.tr/etkinlikler"},
    {"id": "esogu-20261211-1", "title": "Cezaların Etkinliği, Suçların Islahı ve İnfaz Hukuku", "description": "Hukuk Uygulamaları Kulübü etkinliği.", "event_date": "11 Aralık 2026", "location": "ESOGÜ", "category": "Akademik etkinlik", "university": "Eskişehir Osmangazi Üniversitesi", "source_url": "https://sks.ogu.edu.tr/Etkinlik/Index"},
    {"id": "esogu-20261216-1", "title": "Türk Askeri Havacılığı: Kuruluş, Fotoğraf ve Hafıza", "description": "Hezarfen Havacılık ve Uzay Kulübü etkinliği.", "event_date": "16 Aralık 2026", "location": "ESOGÜ", "category": "Söyleşi", "university": "Eskişehir Osmangazi Üniversitesi", "source_url": "https://sks.ogu.edu.tr/Etkinlik/Index"},
    {"id": "esogu-20261218-1", "title": "Sağlıkta Liderlik Yolculuğu", "description": "Liderlik Kulübü etkinliği.", "event_date": "18 Aralık 2026", "location": "ESOGÜ", "category": "Söyleşi", "university": "Eskişehir Osmangazi Üniversitesi", "source_url": "https://sks.ogu.edu.tr/Etkinlik/Index"},
    {"id": "esogu-20261225-1", "title": "Pediatri Gece Gözlem", "description": "Bilimsel Araştırma Kulübü etkinliği.", "event_date": "25 Aralık 2026", "location": "ESOGÜ", "category": "Akademik etkinlik", "university": "Eskişehir Osmangazi Üniversitesi", "source_url": "https://sks.ogu.edu.tr/Etkinlik/Index"},
]

def get_events():
    """Önce Supabase'den etkinlikleri getirir; veri yoksa doğrulanmış başlangıç listesini gösterir."""
    url = os.getenv("SUPABASE_URL", "https://vewwftwelqkmlyfvpjwf.supabase.co")
    key = os.getenv("SUPABASE_PUBLISHABLE_KEY", os.getenv("SUPABASE_KEY", "sb_publishable_k-rsZmphB7Z_cWzghO3kpg__ZS1z7rG"))
    if url and key:
        try:
            from supabase import create_client
            client = create_client(url, key)
            result = (client.table("events")
                      .select("id,title,description,event_date,location,category,university,source_url,registration_url,registration_type")
                      .order("event_date").execute())
            if result.data:
                return result.data
        except Exception:
            app.logger.exception("Supabase etkinlikleri alınamadı; başlangıç listesi gösteriliyor")
    return FALLBACK_EVENTS

@app.route("/")
def index():
    return render_template("index.html", events=get_events(),
                           universities=UNIVERSITIES, sources=EVENT_SOURCES,
                           supabase_url=os.getenv("SUPABASE_URL", "https://vewwftwelqkmlyfvpjwf.supabase.co"),
                           supabase_key=os.getenv("SUPABASE_PUBLISHABLE_KEY", os.getenv("SUPABASE_KEY", "sb_publishable_k-rsZmphB7Z_cWzghO3kpg__ZS1z7rG")))

@app.route("/hesap")
def account():
    return render_template("account.html",
        supabase_url=os.getenv("SUPABASE_URL", "https://vewwftwelqkmlyfvpjwf.supabase.co"),
        supabase_key=os.getenv("SUPABASE_PUBLISHABLE_KEY", os.getenv("SUPABASE_KEY", "sb_publishable_k-rsZmphB7Z_cWzghO3kpg__ZS1z7rG")),
        universities=UNIVERSITIES)

@app.route("/hesabim")
def dashboard():
    return render_template("dashboard.html",
        supabase_url=os.getenv("SUPABASE_URL", "https://vewwftwelqkmlyfvpjwf.supabase.co"),
        supabase_key=os.getenv("SUPABASE_PUBLISHABLE_KEY", os.getenv("SUPABASE_KEY", "sb_publishable_k-rsZmphB7Z_cWzghO3kpg__ZS1z7rG")))

@app.route("/api/events")
def api_events():
    return jsonify(get_events())

@app.route("/api/universities")
def api_universities():
    return jsonify(UNIVERSITIES)

@app.route("/health")
def health():
    return {"status": "ok", "app": "Kampus360"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
