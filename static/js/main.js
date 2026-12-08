// Etkinlikler sayfaya Flask tarafından aktarılır.
// Bu uç nokta, frontend'in backend API'sinden veri alabildiğini doğrulamak içindir.
fetch("/api/events")
  .then((response) => {
    if (!response.ok) throw new Error("Etkinlik verileri alınamadı.");
    return response.json();
  })
  .then((events) => console.info(`Kampüs360: ${events.length} etkinlik yüklendi.`))
  .catch((error) => console.warn("API bağlantısı:", error.message));
