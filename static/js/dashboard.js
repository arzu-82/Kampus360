(() => {
 const body=document.body,message=document.getElementById("dashboardMessage");
 if(!body.dataset.supabaseUrl||!body.dataset.supabaseKey){message.textContent="Supabase bağlantı ayarı eksik.";return;}
 const client=window.supabase.createClient(body.dataset.supabaseUrl,body.dataset.supabaseKey);
 async function load(){
  const {data:{session}}=await client.auth.getSession();if(!session){location.href="/hesap";return;}
  const user=session.user,meta=user.user_metadata||{};
  const {data:profile,error:profileError}=await client.from("profiles").select("*").eq("id",user.id).maybeSingle();
  if(profileError){message.textContent="Profil okunamadı: "+profileError.message;return;}
  const name=profile?.full_name||meta.full_name||"Öğrenci";
  document.getElementById("studentName").textContent=name.split(" ")[0];
  document.getElementById("profileName").textContent=name;
  document.getElementById("profileInfo").textContent=[profile?.university||meta.university,profile?.department||meta.department].filter(Boolean).join(" • ");
  document.getElementById("profileEmail").textContent=user.email||"";
  document.getElementById("profileInitials").textContent=name.split(" ").map(x=>x[0]).join("").slice(0,2).toLocaleUpperCase("tr-TR");
  const {data:apps,error}=await client.from("applications").select("id,status,created_at,events(title,event_date,location,university)").order("created_at",{ascending:false});
  if(error){message.textContent="Başvurular yüklenemedi: "+error.message;return;}
  document.getElementById("applicationCount").textContent=(apps?.length||0)+" başvuru";
  const list=document.getElementById("applicationList");list.replaceChildren();
  if(!apps?.length){const empty=document.createElement("div");empty.className="no-applications";const h=document.createElement("h3");h.textContent="Henüz başvurun yok.";const p=document.createElement("p");p.textContent="Etkinlikleri keşfederek ilk başvurunu oluşturabilirsin.";const a=document.createElement("a");a.href="/#etkinlikler";a.textContent="Etkinlikleri keşfet →";empty.append(h,p,a);list.append(empty);return;}
  const labels={pending:"Değerlendiriliyor",approved:"Onaylandı",rejected:"Reddedildi",cancelled:"İptal edildi"};
  apps.forEach(app=>{const ev=app.events||{},row=document.createElement("article");row.className="application-row";const h=document.createElement("h3");h.textContent=ev.title||"Etkinlik";const p=document.createElement("p");p.textContent=[ev.university,ev.event_date?new Date(ev.event_date).toLocaleString("tr-TR"):"",ev.location].filter(Boolean).join(" • ");const s=document.createElement("span");s.className="status status-"+app.status;s.textContent=labels[app.status]||app.status;row.append(h,p,s);list.append(row);});
 }
 document.getElementById("signOut").addEventListener("click",async()=>{await client.auth.signOut();location.href="/";});
 load().catch(e=>{message.textContent="Bir hata oluştu: "+e.message;});
})();