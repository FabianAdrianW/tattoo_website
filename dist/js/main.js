/* NASZA Tattoo Shop · main.js (bez bibliotek) */
{
const d = document, root = d.documentElement;
const B = root.dataset.base || "/";
root.classList.add("js");
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
const $ = (s, c = d) => c.querySelector(s);
const $$ = (s, c = d) => [...c.querySelectorAll(s)];

/* ---------- header: tło po przewinięciu, kolor nad ciemnymi sekcjami, chowanie przy przewijaniu w dół */
const hdr = $("[data-hdr]");
const darkSecs = $$("[data-dark]");
let lastY = scrollY, ticking = false;
const spinners = $$("[data-spin]");
function onScroll() {
  const y = scrollY;
  hdr.classList.toggle("is-scrolled", y > 60);
  const probe = hdr.offsetHeight / 2;
  const onDark = darkSecs.some(s => { const r = s.getBoundingClientRect(); return r.top <= probe && r.bottom >= probe; });
  hdr.classList.toggle("on-dark", onDark);
  const menuOpen = $("#menu")?.classList.contains("is-open");
  hdr.classList.toggle("is-hidden", !menuOpen && y > 500 && y > lastY + 4);
  if (y < lastY - 4 || y < 500) hdr.classList.remove("is-hidden");
  if (!reduce) spinners.forEach(el => el.style.transform = `rotate(${y * 0.12}deg)`);
  lastY = y; ticking = false;
}
addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
onScroll();

/* ---------- menu pełnoekranowe: focus trap, Esc, podmiana zdjęcia */
const menu = $("#menu"), openBtn = $("[data-menu-open]");
if (menu && openBtn) {
  $$(".menu-nav a", menu).forEach((a, i) => a.style.setProperty("--i", i));
  const target = $("[data-menu-target]", menu);
  let lastFocus;
  const focusables = () => $$("a[href], button", menu).filter(el => !el.hidden);
  const open = () => {
    lastFocus = d.activeElement; menu.hidden = false;
    requestAnimationFrame(() => menu.classList.add("is-open"));
    openBtn.setAttribute("aria-expanded", "true");
    d.body.style.overflow = "hidden";
    setTimeout(() => $(".menu-close", menu).focus(), 50);
  };
  const close = (refocus = true) => {
    menu.classList.remove("is-open");
    openBtn.setAttribute("aria-expanded", "false");
    d.body.style.overflow = "";
    setTimeout(() => { if (!menu.classList.contains("is-open")) menu.hidden = true; }, reduce ? 0 : 750);
    if (refocus && lastFocus) lastFocus.focus();
  };
  openBtn.addEventListener("click", open);
  $("[data-menu-close]", menu).addEventListener("click", () => close());
  $$(".menu-nav a", menu).forEach(a => {
    a.addEventListener("click", () => close(false));
    if (target) a.addEventListener("mouseenter", () => {
      const src = `${B}img/${a.dataset.menuImg}-640.webp`;
      if (target.getAttribute("src") === src) return;
      target.classList.add("swap");
      setTimeout(() => { target.src = src; target.onload = () => target.classList.remove("swap"); }, 160);
    });
  });
  menu.addEventListener("keydown", e => {
    if (e.key === "Escape") close();
    if (e.key === "Tab") {
      const f = focusables(), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
}

/* ---------- hero: pokaz zdjęć */
const slides = $$("[data-slide]");
if (slides.length > 1) {
  const caps = JSON.parse($("#hero-caps")?.textContent || "[]");
  const count = $("[data-count]"), cap = $("[data-cap]");
  let i = 0, timer;
  const go = n => {
    slides[i].classList.remove("is-on"); i = (n + slides.length) % slides.length; slides[i].classList.add("is-on");
    if (count) count.textContent = String(i + 1).padStart(2, "0");
    if (cap) { cap.style.opacity = 0; setTimeout(() => { cap.textContent = caps[i] || ""; cap.style.opacity = 1; }, 250); }
  };
  const start = () => { if (!reduce) timer = setInterval(() => go(i + 1), 6000); };
  start();
  d.addEventListener("visibilitychange", () => { clearInterval(timer); if (!d.hidden) start(); });
}

/* ---------- wejścia przy przewijaniu */
$$(".reveal-words").forEach(el => {
  const words = el.textContent.trim().split(/\s+/);
  el.setAttribute("aria-label", el.textContent.trim());
  el.textContent = "";
  words.forEach((w, k) => { const sp = d.createElement("span"); sp.className = "w"; sp.setAttribute("aria-hidden", "true"); sp.style.setProperty("--wi", k); sp.textContent = w; el.append(sp, " "); });
});
$$(".steps .reveal").forEach((el, k) => el.style.setProperty("--d", `${(k % 3) * 80}ms`));
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
}), { rootMargin: "0px 0px -10% 0px", threshold: 0.05 });
$$(".reveal, .reveal-img, .reveal-words").forEach(el => io.observe(el));

/* ---------- delikatna paralaksa zdjęć studia */
const par = $$("[data-parallax]");
if (par.length && !reduce && innerWidth > 820) {
  const upd = () => par.forEach(el => {
    const r = el.getBoundingClientRect(); const k = parseFloat(el.dataset.parallax);
    el.style.translate = `0 ${((r.top + r.height / 2) - innerHeight / 2) * k}px`;
  });
  addEventListener("scroll", () => requestAnimationFrame(upd), { passive: true }); upd();
}

/* ---------- artyści: filtr + podgląd */
const list = $("[data-ar-list]");
if (list) {
  const rows = $$(".ar", list), empty = $("[data-ar-empty]");
  $$(".artists [data-filter]").forEach(b => b.addEventListener("click", () => {
    $$(".artists [data-filter]").forEach(x => { x.classList.toggle("is-on", x === b); x.setAttribute("aria-pressed", x === b); });
    const f = b.dataset.filter; let n = 0;
    rows.forEach(r => { const ok = f === "all" || r.dataset.styles.split(" ").includes(f); r.hidden = !ok; if (ok) n++; });
    empty.hidden = n > 0;
  }));
  const prev = $("[data-preview]"), pcap = $("[data-preview-cap]");
  if (prev) {
    let cur = "";
    const show = row => {
      const img = row.dataset.img; if (!img || img === cur) return; cur = img;
      const p = d.createElement("picture"); p.className = "incoming";
      p.innerHTML = `<source type="image/webp" srcset="${B}img/${img}-640.webp 640w, ${B}img/${img}-1200.webp 1200w" sizes="34vw"><img src="${B}img/${img}-1200.jpg" alt="">`;
      prev.appendChild(p);
      const im = p.querySelector("img");
      const go = () => requestAnimationFrame(() => p.classList.add("in"));
      im.complete ? go() : (im.onload = go);
      setTimeout(() => { while (prev.children.length > 2) prev.firstElementChild.remove(); }, 900);
      pcap.textContent = row.querySelector(".ar-name").textContent + " · " + row.querySelector(".ar-tags").textContent;
    };
    rows.forEach(r => { r.addEventListener("mouseenter", () => show(r)); r.addEventListener("focusin", () => show(r)); });
  }
}
$$("[data-pick]").forEach(a => a.addEventListener("click", () => { const s = $("#f-artist"); if (s) s.value = "dobierz"; }));

/* ---------- inspiracje: filtry + "pokaż więcej" */
const works = $("[data-works]");
if (works) {
  const items = $$(".work", works), more = $("[data-more]"), empty = $("[data-works-empty]");
  const state = { style: "all", spot: "all" };
  let limit = 12;
  const apply = () => {
    const ok = items.filter(w => (state.style === "all" || w.dataset.style === state.style) && (state.spot === "all" || w.dataset.spot === state.spot));
    items.forEach(w => w.hidden = true);
    ok.slice(0, limit).forEach(w => w.hidden = false);
    more.parentElement.hidden = ok.length <= limit;
    empty.hidden = ok.length > 0;
  };
  $$(".inspire [data-g]").forEach(b => b.addEventListener("click", () => {
    const g = b.dataset.g;
    $$(`.inspire [data-g="${g}"]`).forEach(x => { x.classList.toggle("is-on", x === b); x.setAttribute("aria-pressed", x === b); });
    state[g] = b.dataset.v; limit = 12; apply();
  }));
  more.addEventListener("click", () => { limit += 12; apply(); });
  apply();
}

/* ---------- lightbox */
const lb = $("[data-lb]");
if (lb) {
  const img = $("[data-lb-img]", lb), cap = $("[data-lb-cap]", lb);
  let set = [], idx = 0;
  const show = k => { idx = (k + set.length) % set.length; const b = set[idx]; img.src = b.dataset.full; img.alt = b.querySelector("img")?.alt || ""; cap.textContent = b.dataset.cap; };
  d.addEventListener("click", e => {
    const b = e.target.closest("[data-lb-open]"); if (!b) return;
    set = $$("[data-lb-open]").filter(x => !x.closest("[hidden]")); show(set.indexOf(b));
    lb.showModal(); d.body.style.overflow = "hidden";
  });
  const close = () => { lb.close(); };
  lb.addEventListener("close", () => { d.body.style.overflow = ""; });
  $("[data-lb-close]", lb).addEventListener("click", close);
  $("[data-lb-prev]", lb).addEventListener("click", () => show(idx - 1));
  $("[data-lb-next]", lb).addEventListener("click", () => show(idx + 1));
  lb.addEventListener("click", e => { if (e.target === lb) close(); });
  lb.addEventListener("keydown", e => { if (e.key === "ArrowLeft") show(idx - 1); if (e.key === "ArrowRight") show(idx + 1); });
  let sx = 0; lb.addEventListener("touchstart", e => sx = e.touches[0].clientX, { passive: true });
  lb.addEventListener("touchend", e => { const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1)); });
}

/* ---------- FAQ: płynne otwieranie */
$$(".qa").forEach(q => {
  const sum = $("summary", q), body = $(".qa-a", q);
  sum.addEventListener("click", e => {
    if (reduce) return;
    e.preventDefault();
    if (q.open) {
      const h = body.scrollHeight;
      body.animate([{ height: h + "px", opacity: 1 }, { height: "0px", opacity: 0 }], { duration: 280, easing: "cubic-bezier(.2,.7,.2,1)" }).onfinish = () => q.open = false;
    } else {
      q.open = true; const h = body.scrollHeight;
      body.animate([{ height: "0px", opacity: 0 }, { height: h + "px", opacity: 1 }], { duration: 320, easing: "cubic-bezier(.2,.7,.2,1)" });
    }
  });
});

/* ---------- kursor i przyciski z "magnesem" (tylko mysz) */
if (fine && !reduce) {
  root.classList.add("has-cursor");
  const c = $(".cursor"); let x = -100, y = -100, cx = x, cy = y;
  addEventListener("pointermove", e => { x = e.clientX; y = e.clientY; }, { passive: true });
  const loop = () => { cx += (x - cx) * 0.22; cy += (y - cy) * 0.22; c.style.transform = `translate(${cx}px,${cy}px)`; requestAnimationFrame(loop); };
  loop();
  d.addEventListener("pointerover", e => {
    const v = e.target.closest("[data-cursor=view]"); const l = !v && e.target.closest("a, button, summary, label, select");
    c.classList.toggle("is-view", !!v); c.classList.toggle("is-link", !!l);
  });
  d.addEventListener("pointerleave", () => { c.classList.remove("is-view", "is-link"); });
  $$("[data-magnetic]").forEach(b => {
    b.addEventListener("pointermove", e => { const r = b.getBoundingClientRect(); const mx = (e.clientX - r.left - r.width / 2) / r.width, my = (e.clientY - r.top - r.height / 2) / r.height; b.style.translate = `${mx * 8}px ${my * 8}px`; });
    b.addEventListener("pointerleave", () => b.style.translate = "");
  });
}

/* ---------- przejście między podstronami (koło z Lamperii) */
const wipe = $(".wipe");
if (wipe && !reduce) {
  if (sessionStorage.getItem("wipe")) {
    try { sessionStorage.removeItem("wipe"); } catch (_) {}
    wipe.classList.add("is-out");
    requestAnimationFrame(() => requestAnimationFrame(() => { wipe.classList.remove("is-out"); wipe.style.setProperty("--wx", "50%"); wipe.style.setProperty("--wy", "50%"); }));
  }
  d.addEventListener("click", e => {
    const a = e.target.closest("a[href]"); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank") return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || u.pathname === location.pathname || a.hasAttribute("download")) return;
    e.preventDefault();
    wipe.style.setProperty("--wx", e.clientX + "px"); wipe.style.setProperty("--wy", e.clientY + "px");
    wipe.classList.add("is-on");
    try { sessionStorage.setItem("wipe", "1"); } catch (_) {}
    setTimeout(() => location.href = u.href, 600);
  });
  addEventListener("pageshow", e => { if (e.persisted) wipe.classList.remove("is-on"); });
}

/* ---------- formularz */
const form = $("[data-form]");
if (form) {
  const q = new URLSearchParams(location.search).get("artysta");
  if (q && form.artist.querySelector(`option[value="${CSS.escape(q)}"]`)) form.artist.value = q;
  $("[data-t]", form).value = Date.now();
  const status = $("[data-status]", form), btn = $("[data-submit]", form), btnT = $("[data-submit-t]", form);
  const ok = $("[data-ok]", form), input = $("#f-files"), drop = $("[data-drop]", form), thumbs = $("[data-thumbs]", form);
  let files = [];
  const MAX = 3, MAXB = 12 * 1024 * 1024;
  const renderThumbs = () => {
    thumbs.innerHTML = "";
    files.forEach((f, k) => {
      const li = d.createElement("li"); const im = d.createElement("img"); im.alt = f.name; im.src = URL.createObjectURL(f);
      const rm = d.createElement("button"); rm.type = "button"; rm.setAttribute("aria-label", `Usuń ${f.name}`);
      rm.innerHTML = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6L6 18M6 6l12 12"/></svg>';
      rm.onclick = () => { files.splice(k, 1); renderThumbs(); };
      li.append(im, rm); thumbs.append(li);
    });
    $("[data-drop-t]", form).textContent = files.length ? `Wybrano ${files.length} z ${MAX}. Dodaj kolejne albo wyślij.` : "Przeciągnij zdjęcia albo kliknij, żeby wybrać";
  };
  const addFiles = list => {
    const err = $("#e-files");
    err.textContent = "";
    [...list].forEach(f => {
      if (!f.type.startsWith("image/")) { err.textContent = "Dodaj pliki graficzne (JPG, PNG, HEIC)."; return; }
      if (files.length >= MAX) { err.textContent = `Możesz dodać maksymalnie ${MAX} zdjęcia.`; return; }
      if (f.size > MAXB) { err.textContent = "To zdjęcie jest za duże. Maksymalnie 12 MB na plik."; return; }
      files.push(f);
    });
    renderThumbs();
  };
  input.addEventListener("change", () => { addFiles(input.files); input.value = ""; });
  ["dragenter", "dragover"].forEach(t => drop.addEventListener(t, e => { e.preventDefault(); drop.classList.add("is-over"); }));
  ["dragleave", "drop"].forEach(t => drop.addEventListener(t, e => { e.preventDefault(); drop.classList.remove("is-over"); }));
  drop.addEventListener("drop", e => addFiles(e.dataTransfer.files));

  // zmniejszenie zdjęć przed wysłaniem (max 1600 px, JPEG)
  const shrink = f => new Promise(res => {
    if (!/image\/(jpeg|png|webp)/.test(f.type) || f.size < 600 * 1024) return res(f);
    const im = new Image(); im.onload = () => {
      const k = Math.min(1, 1600 / Math.max(im.width, im.height));
      const cv = d.createElement("canvas"); cv.width = Math.round(im.width * k); cv.height = Math.round(im.height * k);
      cv.getContext("2d").drawImage(im, 0, 0, cv.width, cv.height);
      cv.toBlob(b => res(b ? new File([b], f.name.replace(/\.\w+$/, ".jpg"), { type: "image/jpeg" }) : f), "image/jpeg", 0.85);
    };
    im.onerror = () => res(f); im.src = URL.createObjectURL(f);
  });

  const msgs = {
    name: "Podaj imię, żebyśmy wiedzieli, jak się do Ciebie zwracać.",
    email: "Podaj adres e-mail w formacie nazwa@domena.pl.",
    idea: "Opisz pomysł w kilku zdaniach (minimum 10 znaków).",
    age: "Potwierdź wiek albo obecność opiekuna.",
    rodo: "Zaznacz zgodę, żebyśmy mogli odpowiedzieć.",
  };
  const check = el => {
    const err = $("#e-" + el.name); if (!err) return true;
    const bad = !el.checkValidity();
    err.textContent = bad ? msgs[el.name] : "";
    el.setAttribute("aria-invalid", bad);
    return !bad;
  };
  $$("[required]", form).forEach(el => el.addEventListener(el.type === "checkbox" ? "change" : "blur", () => check(el)));

  form.addEventListener("submit", async e => {
    e.preventDefault();
    const req = $$("[required]", form); const valid = req.map(check).every(Boolean);
    if (!valid) { const first = req.find(el => el.getAttribute("aria-invalid") === "true"); first?.focus(); status.textContent = "Popraw zaznaczone pola."; status.classList.add("is-err"); return; }
    status.classList.remove("is-err"); status.textContent = "";
    btn.disabled = true; btnT.textContent = "Wysyłamy…";
    try {
      const fd = new FormData(form); fd.delete("files");
      for (const f of await Promise.all(files.map(shrink))) fd.append("files", f, f.name);
      const r = await fetch(form.action, { method: "POST", body: fd, headers: { Accept: "application/json" } });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.error || "Serwer nie przyjął wiadomości.");
      ok.hidden = false; ok.focus();
    } catch (err) {
      status.classList.add("is-err");
      status.textContent = (err.message && err.message !== "Failed to fetch" ? err.message : "Nie udało się wysłać. Sprawdź połączenie i spróbuj ponownie.") + " Twoje dane zostały w formularzu.";
    } finally { btn.disabled = false; btnT.textContent = "Wyślij zapytanie"; }
  });
  $("[data-again]", form)?.addEventListener("click", () => { form.reset(); files = []; renderThumbs(); ok.hidden = true; $("[data-t]", form).value = Date.now(); $("#f-name").focus(); });
}
}
