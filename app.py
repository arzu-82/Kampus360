import os
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-only-change-me")

def get_events():
    """Supabase ayarlanmadıysa demo verisi gösterir; bağlantı varsa DB'den okur."""
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    if url and key:
        try:
            from supabase import create_client
            supabase = create_client(url, key)
            result = (
                supabase.table("events")
                .select("id,title,description,event_date,location,category")
                .order("event_date")
                .execute()
            )
            return result.data or []
        except Exception as exc:
            app.logger.exception("Supabase etkinlikleri alınamadı: %s", exc)
    return [
        {
            "id": 1, "title": "Yazılım ve Teknoloji Buluşması",
            "description": "Öğrenciler için teknoloji odaklı tanışma ve paylaşım etkinliği.",
            "event_date": "2026-12-18 14:00",
            "location": "Mühendislik Fakültesi", "category": "Teknoloji"
        },
        {
            "id": 2, "title": "Kariyer Planlama Atölyesi",
            "description": "CV hazırlama ve kariyer hedefleri üzerine uygulamalı atölye.",
            "event_date": "2026-12-21 11:00",
            "location": "Merkez Kütüphane", "category": "Kariyer"
        },
        {
            "id": 3, "title": "Kampüs Kitap Kulübü",
            "description": "Ayın kitabı üzerine öğrenci buluşması.",
            "event_date": "2026-12-23 15:30",
            "location": "Öğrenci Merkezi", "category": "Kültür"
        },
    ]

@app.route("/")
def index():
    events = get_events()
    return render_template("index.html", events=events)

@app.route("/api/events")
def api_events():
    return jsonify(get_events())

@app.route("/health")
def health():
    return {"status": "ok", "app": "Kampus360"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
