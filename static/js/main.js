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
