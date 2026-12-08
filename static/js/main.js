const filter = document.getElementById("universityFilter");
if (filter) {
  filter.addEventListener("change", () => {
    const selected = filter.value;
    document.querySelectorAll(".event-card").forEach((card) => {
      const university = card.dataset.university || "";
      card.hidden = Boolean(selected && university !== selected);
    });
  });
}
fetch("/api/events")
  .then((response) => { if (!response.ok) throw new Error("Etkinlik API yanıt vermedi."); return response.json(); })
  .then((events) => console.info("Kampüs360 etkinlik API:", events.length, "kayıt"))
  .catch((error) => console.warn(error.message));

const applyButtons = document.querySelectorAll(".platform-apply");
if (applyButtons.length) {
  const cfg = document.body.dataset;
  if (window.supabase && cfg.supabaseUrl && cfg.supabaseKey) {
    const client = window.supabase.createClient(cfg.supabaseUrl, cfg.supabaseKey);
    applyButtons.forEach((button) => button.addEventListener("click", async () => {
      button.disabled = true;
      const { data: { session } } = await client.auth.getSession();
      if (!session) { location.href = "/hesap?event=" + encodeURIComponent(button.dataset.eventId); return; }
      const { error } = await client.from("applications").insert({
        event_id: Number(button.dataset.eventId),
        user_id: session.user.id,
        status: "pending"
      });
      if (error) {
        button.textContent = error.code === "23505" ? "Zaten başvurdun" : "Başvuru yapılamadı";
        button.title = error.message;
      } else {
        button.textContent = "Başvurun alındı ✓";
      }
      button.disabled = true;
    }));
  }
}
