import os
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only-change-me")

# Eskişehir'de öğrenim gören tüm öğrenciler platformu kullanabilir.
# Kurum listesi profil/filtreleme için başlangıç seçenekleridir.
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

def get_events():
    """Supabase yapılandırılmışsa onaylı etkinlikleri veritabanından getirir."""
    url, key = os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY")
    if not (url and key):
        return []
    try:
        from supabase import create_client
        client = create_client(url, key)
        result = (client.table("events")
                  .select("id,title,description,event_date,location,category,university,source_url,registration_url,registration_type")
                  .order("event_date").execute())
        return result.data or []
    except Exception:
        app.logger.exception("Supabase etkinlikleri alınamadı")
        return []

@app.route("/")
def index():
    return render_template("index.html", events=get_events(),
                           universities=UNIVERSITIES, sources=EVENT_SOURCES)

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
