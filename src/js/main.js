if ("scrollRestoration" in history) history.scrollRestoration = "manual";
/* start od góry: kotwica (#studio, #kontakt) działa tylko przy wejściu z linku, potem znika z adresu,
   więc odświeżenie albo przywrócona karta w telefonie nie otwiera strony w środku */
(() => {
  const nav = performance.getEntriesByType?.("navigation")[0];
  const again = nav && (nav.type === "reload" || nav.type === "back_forward");
  const clean = () => { if (location.hash) history.replaceState(history.state, "", location.pathname + location.search); };
  if (location.hash && again) { clean(); scrollTo(0, 0); }
  else if (location.hash) addEventListener("load", () => setTimeout(clean, 50), { once: true });
  else if (again) scrollTo(0, 0);
  addEventListener("pageshow", e => { if (e.persisted) clean(); });
  addEventListener("hashchange", () => setTimeout(clean, 50));
  document.addEventListener("click", e => {
    const a = e.target.closest?.("a[href*='#']");
    if (!a || a.target || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey) return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || u.pathname !== location.pathname || !u.hash) return;
    const el = document.getElementById(decodeURIComponent(u.hash.slice(1)));
    if (!el) return;
    e.preventDefault();
    el.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    if (el.matches("main, [tabindex]")) el.focus({ preventScroll: true });
  });
})();
/* NASZA Tattoo Shop · main.js (bez bibliotek) */
{
const d = document, root = d.documentElement;
const B = root.dataset.base || "/";
root.classList.add("js");
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
const $ = (s, c = d) => c.querySelector(s);
const track = (ev, data) => { try { window.umami?.track(ev, data); } catch (_) {} };
const $$ = (s, c = d) => [...c.querySelectorAll(s)];

/* ---------- listy rozwijane w stylu strony (natywny select zostaje ukryty i trzyma wartość) */
const ddAll = [];
const closeAllDD = except => ddAll.forEach(x => x !== except && x.close());
$$("select").forEach(sel => {
  const wrap = d.createElement("div"); wrap.className = "dd";
  const btn = d.createElement("button"); btn.type = "button"; btn.className = "dd-btn";
  btn.setAttribute("aria-haspopup", "listbox"); btn.setAttribute("aria-expanded", "false");
  const lab = sel.id && d.querySelector(`label[for="${sel.id}"]`);
  const labText = lab ? lab.textContent.trim() : (sel.closest("label")?.querySelector(".sr")?.textContent || "");
  const val = d.createElement("span"); val.className = "dd-val";
  btn.append(val); btn.insertAdjacentHTML("beforeend", '<svg class="dd-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>');
  const list = d.createElement("ul"); list.className = "dd-list"; list.setAttribute("role", "listbox"); list.tabIndex = -1;
  if (labText) list.setAttribute("aria-label", labText);
  const opts = [...sel.options].map((o, i) => {
    const li = d.createElement("li"); li.setAttribute("role", "option"); li.dataset.i = i; li.textContent = o.textContent; li.className = "dd-opt";
    list.append(li); return li;
  });
  sel.parentNode.insertBefore(wrap, sel); wrap.append(sel, btn, list);
  sel.classList.add("dd-native"); sel.tabIndex = -1; sel.setAttribute("aria-hidden", "true");
  if (labText) btn.setAttribute("aria-label", labText);
  if (lab) lab.addEventListener("click", e => { e.preventDefault(); btn.focus(); });
  let act = 0;
  const sync = () => {
    const i = Math.max(0, sel.selectedIndex); val.textContent = sel.options[i]?.textContent || "";
    opts.forEach((li, k) => li.setAttribute("aria-selected", k === i ? "true" : "false"));
    btn.classList.toggle("is-set", i > 0);
  };
  const mark = i => { act = (i + opts.length) % opts.length; opts.forEach((li, k) => li.classList.toggle("is-act", k === act)); opts[act].scrollIntoView({ block: "nearest" }); };
  const open = () => { closeAllDD(api); wrap.classList.add("is-open"); btn.setAttribute("aria-expanded", "true"); mark(Math.max(0, sel.selectedIndex)); };
  const close = () => { wrap.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); };
  const pick = i => { sel.selectedIndex = i; sync(); close(); btn.focus(); sel.dispatchEvent(new Event("change", { bubbles: true })); };
  const api = { close, sync }; ddAll.push(api);
  btn.addEventListener("click", () => wrap.classList.contains("is-open") ? close() : open());
  list.addEventListener("click", e => { const li = e.target.closest(".dd-opt"); if (li) pick(+li.dataset.i); });
  list.addEventListener("pointermove", e => { const li = e.target.closest(".dd-opt"); if (li) mark(+li.dataset.i); });
  btn.addEventListener("keydown", e => {
    const isOpen = wrap.classList.contains("is-open");
    if (["ArrowDown", "ArrowUp"].includes(e.key)) { e.preventDefault(); if (!isOpen) open(); else mark(act + (e.key === "ArrowDown" ? 1 : -1)); }
    else if ((e.key === "Enter" || e.key === " ") && isOpen) { e.preventDefault(); pick(act); }
    else if (e.key === "Escape" && isOpen) { e.preventDefault(); close(); }
    else if (e.key === "Tab") close();
  });
  /* wartość ustawiana z kodu (np. ?artysta=) też odświeża przycisk */
  const desc = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, "value");
  Object.defineProperty(sel, "value", { get() { return desc.get.call(this); }, set(v) { desc.set.call(this, v); sync(); } });
  sel.addEventListener("change", sync);
  sel.form?.addEventListener("reset", () => setTimeout(sync));
  sync();
});
d.addEventListener("click", e => { if (!e.target.closest(".dd")) closeAllDD(); });

/* ---------- header: tło po przewinięciu, kolor nad ciemnymi sekcjami, chowanie przy przewijaniu w dół */
const hdr = $("[data-hdr]");
let lastY = scrollY, ticking = false;
const spinners = $$("[data-spin]");
function onScroll() {
  const y = scrollY;
  hdr.classList.toggle("is-scrolled", y > 60);
  const probe = hdr.offsetHeight / 2;
  const onDark = $$("[data-dark]").some(s => { if (s.hidden) return false; const r = s.getBoundingClientRect(); return r.top <= probe && r.bottom >= probe; });
  hdr.classList.toggle("on-dark", onDark);
  const menuOpen = $("#menu")?.classList.contains("is-open");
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
    setTimeout(() => { if (menu.classList.contains("is-open")) menu.classList.add("is-done"); }, reduce ? 0 : 820);
    openBtn.setAttribute("aria-expanded", "true");
    root.classList.add("menu-lock");
    setTimeout(() => $(".menu-close", menu).focus(), 50);
  };
  const close = (refocus = true) => {
    menu.classList.remove("is-done"); void menu.offsetWidth;
    menu.classList.remove("is-open");
    openBtn.setAttribute("aria-expanded", "false");
    root.classList.remove("menu-lock");
    setTimeout(() => { if (!menu.classList.contains("is-open")) menu.hidden = true; }, reduce ? 0 : 750);
    if (refocus && lastFocus) lastFocus.focus();
  };
  openBtn.addEventListener("click", open);
  $$("[data-menu-close]", menu).forEach(b => b.addEventListener("click", () => close()));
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
let slideTimer, videoOn = false;
if (slides.length > 1) {
  let i = 0;
  const go = n => { slides[i].classList.remove("is-on"); i = (n + slides.length) % slides.length; slides[i].classList.add("is-on"); };
  const start = () => { if (!reduce && !videoOn) slideTimer = setInterval(() => go(i + 1), 6000); };
  start();
  d.addEventListener("visibilitychange", () => { clearInterval(slideTimer); if (!d.hidden) start(); });
}

/* ---------- wideo w hero: jest w HTML, rusza od razu; pod spodem pierwsza klatka jako zdjęcie.
   Przy ograniczeniu ruchu, oszczędzaniu danych albo zablokowanym autoplay zostaje pokaz zdjęć. */
const heroMedia = $(".hero-media");
const heroVideo = $(".hero-video");
const saveData = navigator.connection && navigator.connection.saveData;
if (heroMedia && heroVideo) {
  const first = $(".hero-first");
  const hideFirst = () => { if (first && first.isConnected && !first.classList.contains("is-gone")) { first.classList.add("is-gone"); setTimeout(() => first.remove(), 1700); } };
  const fallback = () => {
    if (videoOn) return;
    heroVideo.pause(); heroVideo.removeAttribute("src"); $$("source", heroVideo).forEach(s => s.remove()); heroVideo.load(); heroVideo.remove();
    hideFirst();
  };
  if (reduce || saveData) { fallback(); if (window.__introEnd) window.__introEnd(); }
  else {
    const onPlay = () => {
      if (videoOn) return;
      videoOn = true; clearInterval(slideTimer);
      heroVideo.classList.add("is-on");
      if (window.__introEnd) setTimeout(window.__introEnd, Math.max(0, 500 - performance.now()));
      setTimeout(() => heroMedia.classList.add("has-video"), 600);
    };
    if (!heroVideo.paused && heroVideo.currentTime > 0) onPlay();
    heroVideo.addEventListener("playing", onPlay, { once: true });
    const p = heroVideo.play();
    /* autoplay zablokowany (np. tryb oszczędzania baterii na iPhonie): pokaz zdjęć,
       a wideo rusza przy pierwszym dotknięciu strony */
    if (p) p.catch(() => {
      hideFirst(); if (window.__introEnd) window.__introEnd();
      const retry = () => heroVideo.play().catch(() => {});
      ["pointerdown", "touchstart", "scroll"].forEach(ev => addEventListener(ev, retry, { once: true, passive: true }));
    });
    /* wolne łącze: po 5 s pokaz zdjęć, wideo dalej się ładuje i wchodzi, gdy ruszy */
    setTimeout(() => { if (!videoOn) hideFirst(); }, 5000);
    heroVideo.addEventListener("error", fallback, { once: true });
    d.addEventListener("visibilitychange", () => { if (videoOn && !d.hidden) heroVideo.play().catch(() => {}); });
  }
}

/* ---------- wejścia przy przewijaniu */
$$(".reveal-words").forEach(el => {
  const words = el.textContent.trim().split(/\s+/);
  el.setAttribute("aria-label", el.textContent.trim());
  el.textContent = "";
  words.forEach((w, k) => { const sp = d.createElement("span"); sp.className = "w"; sp.setAttribute("aria-hidden", "true"); sp.style.setProperty("--wi", k); sp.textContent = w; el.append(sp, " "); });
});
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
}), { rootMargin: "0px 0px -10% 0px", threshold: 0.05 });
$$(".reveal, .reveal-img, .reveal-words").forEach(el => io.observe(el));
$$(".tile").forEach((el, k) => { el.style.setProperty("--d", `${(k % 4) * 70}ms`); io.observe(el); });

/* ---------- delikatna paralaksa zdjęć studia */
const par = $$("[data-parallax]");
if (par.length && !reduce && innerWidth > 820) {
  const upd = () => par.forEach(el => {
    const r = el.getBoundingClientRect(); const k = parseFloat(el.dataset.parallax);
    el.style.translate = `0 ${((r.top + r.height / 2) - innerHeight / 2) * k}px`;
  });
  addEventListener("scroll", () => requestAnimationFrame(upd), { passive: true }); upd();
}

const pl = (n, one, few, many) => n === 1 ? one : (n % 10 >= 2 && n % 10 <= 4 && !(n % 100 >= 12 && n % 100 <= 14) ? few : many);

/* ---------- artyści: pasek kart (przeciąganie, strzałki, postęp) */
$$("[data-strip]").forEach(track => {
  const sec = track.closest(".ss-wrap") || track.closest("section");
  const prevB = $("[data-strip-prev]", sec), nextB = $("[data-strip-next]", sec), bar = $("[data-strip-bar]", sec);
  const edges = track.closest("[data-edges]");
  const step = () => { const li = track.querySelector("li"); return Math.max(track.clientWidth * .72, li ? li.offsetWidth : 300); };
  const upd = () => {
    const max = track.scrollWidth - track.clientWidth, p = max > 0 ? track.scrollLeft / max : 1;
    if (bar) bar.style.setProperty("--p", Math.max(0.08, p).toFixed(3));
    if (prevB) prevB.disabled = track.scrollLeft < 4;
    if (nextB) nextB.disabled = track.scrollLeft > max - 4;
    if (edges) { edges.classList.toggle("can-prev", track.scrollLeft > 4); edges.classList.toggle("can-next", track.scrollLeft < max - 4); }
  };
  track.addEventListener("scroll", () => requestAnimationFrame(upd), { passive: true });
  addEventListener("resize", upd); upd();
  prevB?.addEventListener("click", () => track.scrollBy({ left: -step(), behavior: reduce ? "auto" : "smooth" }));
  nextB?.addEventListener("click", () => track.scrollBy({ left: step(), behavior: reduce ? "auto" : "smooth" }));
  if (fine) {
    let down = false, moved = false, sx = 0, sl = 0;
    track.addEventListener("pointerdown", e => { if (e.button !== 0) return; down = true; moved = false; sx = e.clientX; sl = track.scrollLeft; });
    addEventListener("pointermove", e => {
      if (!down) return; const dx = e.clientX - sx;
      if (!moved && Math.abs(dx) > 6) { moved = true; track.classList.add("is-drag"); }
      if (moved) track.scrollLeft = sl - dx;
    });
    addEventListener("pointerup", () => { if (!down) return; down = false; requestAnimationFrame(() => track.classList.remove("is-drag")); });
    track.addEventListener("click", e => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    track.addEventListener("dragstart", e => e.preventDefault());
  }
});
/* ---------- artyści: karuzela z kartą na środku (pętla, strzałki, swipe, klawiatura, autoprzewijanie) */
const cf = $("[data-cf]");
if (cf) {
  const cards = $$(".cf-card", cf), n = cards.length, dots = $("[data-cf-dots]", cf), live = $("[data-cf-live]", cf);
  let cur = 0, dx = 0, timer = null, stopped = false, inView = false;
  const stop = () => { stopped = true; clearInterval(timer); };
  const start = () => { clearInterval(timer); if (!stopped && !reduce) timer = setInterval(() => { if (inView && !d.hidden) go(cur + 1, false); }, 5500); };
  const dotEls = cards.map((c, i) => {
    const b = d.createElement("button"); b.type = "button"; b.className = "cf-dot"; b.setAttribute("aria-label", c.dataset.name);
    b.addEventListener("click", () => { stop(); go(i); }); dots.append(b); return b;
  });
  const off = i => { let o = (i - cur) % n; if (o > n / 2) o -= n; if (o < -n / 2) o += n; return o; };
  const X = [0, .8, 1.52, 2.2], SC = [1, .86, .74, .64];
  const render = () => {
    const cw = cards[0].offsetWidth;
    cards.forEach((c, i) => {
      const o = off(i), a = Math.min(3, Math.abs(o)), sg = Math.sign(o);
      c.style.transform = `translateX(${sg * X[a] * cw + dx}px) scale(${SC[a]})`;
      c.style.zIndex = 10 - a; c.style.opacity = a > 2 ? 0 : 1; c.style.pointerEvents = a > 2 ? "none" : "";
      c.classList.toggle("is-on", a === 0); c.classList.toggle("is-near", a === 1); c.classList.toggle("is-far", a >= 2);
      const link = $("a", c); link.tabIndex = a === 0 ? 0 : -1;
      a === 0 ? c.removeAttribute("aria-hidden") : c.setAttribute("aria-hidden", "true");
    });
    dotEls.forEach((b, i) => { b.classList.toggle("is-on", i === cur); i === cur ? b.setAttribute("aria-current", "true") : b.removeAttribute("aria-current"); });
  };
  const go = (i, say = true) => { cur = ((i % n) + n) % n; render(); if (say && live) live.textContent = cards[cur].dataset.name; };
  cf.classList.add("is-drag"); render(); requestAnimationFrame(() => requestAnimationFrame(() => cf.classList.remove("is-drag")));
  $("[data-cf-prev]", cf).addEventListener("click", () => { stop(); go(cur - 1); });
  $("[data-cf-next]", cf).addEventListener("click", () => { stop(); go(cur + 1); });
  cf.addEventListener("keydown", e => {
    if (e.key === "ArrowLeft") { e.preventDefault(); stop(); go(cur - 1); $("a", cards[cur]).focus({ preventScroll: true }); }
    if (e.key === "ArrowRight") { e.preventDefault(); stop(); go(cur + 1); $("a", cards[cur]).focus({ preventScroll: true }); }
  });
  /* klik w boczną kartę: najpierw wjeżdża na środek */
  cards.forEach((c, i) => $("a", c).addEventListener("click", e => { if (!c.classList.contains("is-on")) { e.preventDefault(); stop(); go(i); } }));
  /* przeciąganie myszą i swipe palcem */
  let down = false, moved = false, sx = 0;
  cf.addEventListener("pointerdown", e => { if (e.button !== 0 || e.target.closest(".edge, .cf-dot")) return; down = true; moved = false; sx = e.clientX; });
  addEventListener("pointermove", e => {
    if (!down) return; const m = e.clientX - sx;
    if (!moved && Math.abs(m) > 8) { moved = true; cf.classList.add("is-drag"); stop(); }
    if (moved) { dx = m * .9; render(); }
  }, { passive: true });
  const up = () => {
    if (!down) return; down = false; cf.classList.remove("is-drag");
    const m = dx, cw = cards[0].offsetWidth; dx = 0;
    if (moved && Math.abs(m) > cw * .1) go(cur - Math.sign(m) * Math.max(1, Math.round(Math.abs(m) / (cw * .8)))); else render();
  };
  addEventListener("pointerup", up); addEventListener("pointercancel", up);
  cf.addEventListener("click", e => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
  cf.addEventListener("dragstart", e => e.preventDefault());
  /* autoprzewijanie: tylko gdy widać karuzelę; pauza pod kursorem; koniec po pierwszej interakcji */
  new IntersectionObserver(es => { inView = es[0].isIntersecting; }, { threshold: .4 }).observe(cf);
  cf.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") clearInterval(timer); });
  cf.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") start(); });
  cf.addEventListener("focusin", stop);
  addEventListener("resize", render);
  start();
}
$$("[data-pick]").forEach(a => a.addEventListener("click", () => { const s = $("#f-artist"); if (s) s.value = "dobierz"; }));

/* ---------- jak to działa: licznik kroków przyklejony z boku */
const pr = $("[data-process]");
if (pr) {
  const steps = $$(".pr-step", pr), num = $("[data-pr-num]", pr), of = $("[data-pr-of]", pr), meter = $("[data-pr-meter]", pr), list = $(".pr-list", pr);
  let cur = -1;
  const fmt = k => String(k + 1).padStart(2, "0");
  const setNum = k => {
    if (k === cur) return;
    const dir = k > cur ? 1 : -1, first = cur < 0; cur = k;
    if (of) of.textContent = fmt(k);
    if (!num) return;
    if (first || reduce || !num.animate) { num.textContent = fmt(k); return; }
    num.getAnimations().forEach(a => a.cancel());
    num.animate([{ transform: "none", opacity: 1 }, { transform: `translateY(${-dir * 70}%)`, opacity: 0 }], { duration: 200, easing: "cubic-bezier(.65,0,.35,1)" })
      .onfinish = () => {
        num.textContent = fmt(cur);
        num.animate([{ transform: `translateY(${dir * 70}%)`, opacity: 0 }, { transform: "none", opacity: 1 }], { duration: 480, easing: "cubic-bezier(.2,.7,.2,1)" });
      };
  };
  const upd = () => {
    const mid = innerHeight * 0.55; let k = 0;
    steps.forEach((s, i) => { if (s.getBoundingClientRect().top < mid) k = i; });
    steps.forEach((s, i) => s.classList.toggle("is-on", i === k));
    setNum(k);
    const r = list.getBoundingClientRect();
    meter?.style.setProperty("--p", Math.min(1, Math.max(0, (mid - r.top) / r.height)).toFixed(3));
  };
  addEventListener("scroll", () => requestAnimationFrame(upd), { passive: true }); upd();
}

/* ---------- mozaika: kolor dla kafla na środku ekranu (dotyk) */
if (!fine && $(".tile")) {
  const mid = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle("is-color", e.isIntersecting)), { rootMargin: "-42% 0px -42% 0px" });
  $$(".tile:not(.tile-more)").forEach(t => mid.observe(t));
}

/* ---------- mozaika: układ kafli zgodny z build.py (PAT) */
const PAT = ["b", "n", "t", "n", "n", "w", "n", "t", "n", "b", "n", "n", "w", "n"];
const layout = grid => {
  let k = 0;
  $$(".tile", grid).forEach(t => {
    if (t.classList.contains("tile-more")) return;
    t.classList.remove("s-b", "s-t", "s-w", "s-n");
    if (!t.hidden) t.classList.add("s-" + PAT[k++ % PAT.length]);
  });
};

/* ---------- galeria: filtry styl / miejsce / artysta */
const gal = $("[data-gallery]");
if (gal) {
  const tiles = $$(".tile", gal), empty = $("[data-g-empty]"), count = $("[data-g-count]"), sel = $("[data-g-artist]");
  const st = { style: "all", spot: "all", artist: "all" };
  const apply = () => {
    gal.classList.add("is-swap");
    setTimeout(() => {
      let n = 0;
      tiles.forEach(t => {
        const ok = (st.style === "all" || t.dataset.style === st.style) && (st.spot === "all" || t.dataset.spot === st.spot) && (st.artist === "all" || t.dataset.artist === st.artist);
        t.hidden = !ok; if (ok) { n++; t.classList.add("in"); }
      });
      layout(gal); empty.hidden = n > 0;
      if (count) count.textContent = `${n} ${pl(n, "praca", "prace", "prac")}`;
      requestAnimationFrame(() => requestAnimationFrame(() => gal.classList.remove("is-swap")));
    }, reduce ? 0 : 220);
  };
  $$("[data-g]").forEach(b => b.addEventListener("click", () => {
    const g = b.dataset.g;
    $$(`[data-g="${g}"]`).forEach(x => { x.classList.toggle("is-on", x === b); x.setAttribute("aria-pressed", x === b); });
    st[g] = b.dataset.v; apply(); track("filtr-galerii", { [g]: b.dataset.v });
  }));
  const qa = new URLSearchParams(location.search).get("artysta");
  const spotSel = $("[data-g-spot]");
  spotSel?.addEventListener("change", () => { st.spot = spotSel.value; apply(); });
  if (sel) {
    if (qa && sel.querySelector(`option[value="${CSS.escape(qa)}"]`)) { sel.value = qa; st.artist = qa; apply(); }
    sel.addEventListener("change", () => { st.artist = sel.value; apply(); });
  }
}

/* ---------- /artysci/: filtr rozdziałów, rytm jasny/ciemny, podgląd przy liście nazwisk */
const chWrap = $("[data-chapters]");
if (chWrap) {
  const chs = $$(".ch", chWrap), ixs = $$(".ix li"), empty = $("[data-cp-empty]");
  const rhythm = () => {
    let k = 0;
    chs.forEach(c => {
      if (c.hidden) return;
      const dark = k % 2 === 1;
      c.classList.toggle("is-dark", dark); c.classList.toggle("flip", dark);
      dark ? c.setAttribute("data-dark", "") : c.removeAttribute("data-dark");
      const btn = $(".ch-btns .btn", c); if (btn) { btn.classList.toggle("btn-sun", dark); btn.classList.toggle("btn-dark", !dark); }
      k++;
    });
  };
  $$(".cp-filter [data-filter]").forEach(b => b.addEventListener("click", () => {
    $$(".cp-filter [data-filter]").forEach(x => { x.classList.toggle("is-on", x === b); x.setAttribute("aria-pressed", x === b); });
    track("filtr-artystow", { styl: b.dataset.filter });
    const f = b.dataset.filter, has = el => f === "all" || el.dataset.styles.split(" ").includes(f);
    let n = 0;
    chs.forEach(c => { const ok = has(c); c.hidden = !ok; if (ok) n++; });
    ixs.forEach(li => li.classList.toggle("is-off", !has(li)));
    empty.hidden = n > 0; rhythm();
    const first = chs.find(c => !c.hidden);
    if (first && first.getBoundingClientRect().top < 0) first.scrollIntoView({ behavior: reduce ? "auto" : "smooth" });
    onScroll();
  }));
  const fl = $("[data-ix-float]");
  if (fl && fine && !reduce) {
    const im = $("img", fl); let x = 0, y = 0, cx = 0, cy = 0, run = false;
    const loop = () => { cx += (x - cx) * 0.16; cy += (y - cy) * 0.16; fl.style.translate = `${cx}px ${cy}px`; if (run) requestAnimationFrame(loop); };
    $$(".ix a").forEach(a => {
      a.addEventListener("mouseenter", e => {
        const s = a.dataset.img; if (!s) return;
        im.src = `${B}img/${s}-640.webp`;
        if (!run) { cx = x = e.clientX; cy = y = e.clientY; run = true; loop(); }
        fl.classList.add("on");
      });
      a.addEventListener("mouseleave", () => { fl.classList.remove("on"); setTimeout(() => { if (!fl.classList.contains("on")) run = false; }, 400); });
    });
    addEventListener("pointermove", e => { x = e.clientX; y = e.clientY; }, { passive: true });
  }
}

/* ---------- /faq/: wyszukiwarka i podświetlenie kategorii */
const fq = $("[data-faq-search]");
if (fq) {
  const items = $$(".fq-group .qa"), groups = $$(".fq-group"), empty = $("[data-fq-empty]");
  const norm = s => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/ł/g, "l");
  items.forEach(q => q._t = norm(q.textContent));
  fq.addEventListener("input", () => {
    const v = norm(fq.value.trim()); let n = 0;
    items.forEach(q => { const ok = !v || q._t.includes(v); q.hidden = !ok; if (ok) n++; });
    groups.forEach(g => g.hidden = !$$(".qa", g).some(q => !q.hidden));
    empty.hidden = n > 0;
  });
  const links = $$("[data-fq-link]");
  const spy = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) links.forEach(l => l.classList.toggle("is-on", l.dataset.fqLink === e.target.id));
  }), { rootMargin: "-30% 0px -60% 0px" });
  groups.forEach(g => spy.observe(g));
  links[0]?.classList.add("is-on");
}

/* ---------- lightbox: panel artysty, pasek miniatur, tło z rozmytego zdjęcia, przejścia, przybliżanie */
const lb = $("[data-lb]");
if (lb) {
  const q = sel => $(sel, lb);
  const img = q("[data-lb-img]"), cap = q("[data-lb-cap]"), num = q("[data-lb-n]"), num2 = q("[data-lb-n2]"), stage = q("[data-lb-stage]"), cta = q("[data-lb-cta]");
  const bg = q("[data-lb-bg]"), strip = q("[data-lb-strip]"), stripW = q("[data-lb-stripw]"), side = q("[data-lb-side]");
  const aLink = q("[data-lb-artist]"), aName = q("[data-lb-aname]"), title = q("[data-lb-title]"), style = q("[data-lb-style]");
  const nexta = q("[data-lb-nexta]"), nextaImg = q("[data-lb-nexta-img]"), nextaName = q("[data-lb-nexta-name]");
  let ctx = null;
  const more = q("[data-lb-more]"), moreG = q("[data-lb-more-g]"), mName = q("[data-lb-mname]"), prof = q("[data-lb-prof]");
  let names = {}; try { names = JSON.parse(lb.dataset.names || "{}"); } catch (_) {}
  const RM = matchMedia("(prefers-reduced-motion: reduce)");
  const thumb = f => f.replace(/-1200\.webp$/, "-640.webp");
  /* praca w podglądzie: z przycisku na stronie albo z listy w <script data-lb-data> (cała galeria / wszystkie prace artysty) */
  let DATA = {}; try { DATA = JSON.parse(q("[data-lb-data]")?.textContent || "{}"); } catch (_) {}
  const toItem = b => ({ full: b.dataset.full, a: b.dataset.a || "", t: b.dataset.t || "", s: b.dataset.s || "", cap: b.dataset.cap || "", alt: b.querySelector("img")?.alt || "" });
  const fromData = r => ({ full: r[0], a: r[1], t: r[2], s: r[3], cap: r[4], alt: r[2] || `Praca: ${names[r[1]] || ""}` });
  const artistPool = a => {
    if (DATA.a?.[a]) return DATA.a[a].map(fromData);
    const seen = new Set(), pool = [];
    $$(`[data-lb-open][data-a="${CSS.escape(a)}"]`).forEach(x => { if (lb.contains(x) || seen.has(x.dataset.full)) return; seen.add(x.dataset.full); pool.push(toItem(x)); });
    return pool;
  };
  let set = [], idx = 0, z = 1, tx = 0, ty = 0;
  const apply = (anim = true) => {
    img.style.transition = anim ? "" : "none";
    img.style.transform = z > 1 ? `translate(${tx}px,${ty}px) scale(${z})` : "";
    lb.classList.toggle("is-zoom", z > 1);
  };
  const clamp = () => {
    const r = img.getBoundingClientRect(), lx = (r.width / z) * (z - 1) / 2, ly = (r.height / z) * (z - 1) / 2;
    tx = Math.max(-lx, Math.min(lx, tx)); ty = Math.max(-ly, Math.min(ly, ty));
  };
  const zoomAt = (nz, cx, cy) => {
    nz = Math.max(1, Math.min(4, nz));
    const r = stage.getBoundingClientRect(), ox = cx - (r.left + r.width / 2), oy = cy - (r.top + r.height / 2);
    tx = ox - (ox - tx) * (nz / z); ty = oy - (oy - ty) * (nz / z); z = nz;
    if (z === 1) tx = ty = 0; else clamp();
    apply();
  };
  const reset = () => { z = 1; tx = ty = 0; apply(false); };
  const scopeSet = b => { const sc = b.closest("[data-lb-group]") || d; return $$("[data-lb-open]", sc).filter(x => !x.closest("[hidden]") && !lb.contains(x)); };

  const renderStrip = () => {
    strip.innerHTML = ""; stripW.hidden = set.length < 2;
    set.forEach((b, k) => {
      const li = d.createElement("li"), bt = d.createElement("button"), im = d.createElement("img");
      bt.type = "button"; bt.className = "lb-th"; bt.setAttribute("aria-label", `Praca ${k + 1} z ${set.length}`);
      im.src = thumb(b.full); im.alt = ""; im.loading = "lazy"; im.decoding = "async";
      bt.append(im); bt.addEventListener("click", () => show(k, k > idx ? 1 : -1)); li.append(bt); strip.append(li);
    });
    if (ctx) {
      const li = d.createElement("li"), a = d.createElement("a");
      a.className = "lb-th lb-th-next"; a.href = ctx.dataset.nextHref; a.setAttribute("aria-label", `Następny artysta: ${ctx.dataset.nextName}`);
      a.innerHTML = `<span>Dalej</span><b></b>`; a.querySelector("b").textContent = ctx.dataset.nextName; li.append(a); strip.append(li);
    }
  };
  const syncStrip = () => {
    const ths = $$(".lb-th", strip); ths.forEach((t, k) => t.toggleAttribute("aria-current", k === idx));
    const t = ths[idx]; if (!t) return;
    const left = t.offsetLeft - (stripW.clientWidth - t.offsetWidth) / 2;
    stripW.scrollTo({ left, behavior: RM.matches ? "auto" : "smooth" });
  };
  const renderMore = b => {
    const a = b.a; moreG.innerHTML = "";
    if (!a) { more.hidden = true; return; }
    const pool = artistPool(a);
    const at = pool.findIndex(x => x.full === b.full);
    const pick = []; for (let k = 1; k < pool.length && pick.length < 6; k++) pick.push(pool[(at + k + pool.length) % pool.length]);
    pick.forEach(x => {
      const li = d.createElement("li"), bt = d.createElement("button"), im = d.createElement("img");
      bt.type = "button"; bt.className = "lb-mo"; im.src = thumb(x.full); im.alt = x.t || `Praca: ${names[a] || ""}`; im.loading = "lazy";
      bt.append(im); bt.addEventListener("click", () => openAt(pool, pool.indexOf(x))); li.append(bt); moreG.append(li);
    });
    mName.textContent = names[a] || ""; more.hidden = !pick.length;
  };
  const preload = () => [1, -1].forEach(k => { const b = set[(idx + k + set.length) % set.length]; if (b) { const i = new Image(); i.src = b.full; } });

  const show = (k, dir = 0) => {
    idx = (k + set.length) % set.length; const b = set[idx]; reset();
    const src = b.full, a = b.a;
    img.src = src; img.alt = b.alt;
    const anim = () => { if (RM.matches || !dir) return; stage.animate([{ opacity: 0, transform: `translateX(${dir * 36}px)` }, { opacity: 1, transform: "none" }], { duration: 460, easing: "cubic-bezier(.2,.7,.2,1)" }); };
    (img.decode ? img.decode().catch(() => {}) : Promise.resolve()).then(anim);
    bg.src = thumb(src); if (!RM.matches) bg.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 600 });
    cap.textContent = b.cap;
    const n = set.length > 1 ? `${idx + 1} / ${set.length}` : ""; num.textContent = n; num2.textContent = n;
    side.classList.toggle("is-plain", !a);
    if (a) {
      aName.textContent = names[a] || ""; aLink.href = prof.href = `/artysci/${a}/`;
      title.textContent = b.t; title.hidden = !b.t; style.textContent = b.s;
      const u = new URL("/", location.origin); u.searchParams.set("artysta", a);
      u.searchParams.set("wzor", src.replace(/-1200\.webp$/, "-1200.jpg")); u.hash = "kontakt";
      cta.href = u.pathname + u.search + u.hash; cta.hidden = false; cta.dataset.artist = a;
      prof.hidden = location.pathname === `/artysci/${a}/`;
    } else { cta.hidden = true; title.textContent = b.cap; title.hidden = !b.cap; style.textContent = ""; }
    renderMore(b); syncStrip(); preload();
  };
  const open = b => {
    ctx = b.closest("[data-next-href]");
    if (ctx) {
      nexta.href = ctx.dataset.nextHref; nextaName.textContent = ctx.dataset.nextName;
      nextaImg.src = ctx.dataset.nextImg || ""; nextaImg.parentElement.hidden = !ctx.dataset.nextImg;
    }
    nexta.hidden = !ctx;
    const it = toItem(b), key = b.dataset.lbSet;
    let s;
    if (key === "g" && DATA.g) s = DATA.g.map(fromData);          /* fragment galerii: cała galeria */
    else if (key === "a" && it.a) s = artistPool(it.a);            /* kolaż artysty: wszystkie jego prace */
    else {
      s = scopeSet(b).map(toItem);
      /* z wybranych prac na profilu: podgląd od razu przechodzi przez całą galerię artysty */
      const full = b.closest(".ap-works")?.querySelector(".ap-all");
      if (full && !full.contains(b)) { const all = $$("[data-lb-open]", full).map(toItem); if (all.some(x => x.full === it.full)) s = all; }
    }
    let k = s.findIndex(x => x.full === it.full);
    if (k < 0) { s = [it]; k = 0; }
    openAt(s, k);
  };
  const openAt = (s, k) => {
    set = s; renderStrip(); show(k);
    if (!lb.open) { lb.showModal(); d.body.style.overflow = "hidden"; }
  };
  d.addEventListener("click", e => { const b = e.target.closest("[data-lb-open]"); if (!b || lb.contains(b)) return; open(b); });
  const close = () => { lb.close(); };
  lb.addEventListener("close", () => { d.body.style.overflow = ""; reset(); });
  q("[data-lb-close]").addEventListener("click", close);
  q("[data-lb-prev]").addEventListener("click", () => show(idx - 1, -1));
  q("[data-lb-next]").addEventListener("click", () => show(idx + 1, 1));
  lb.addEventListener("click", e => { if (e.target === lb || e.target.classList.contains("lb-main")) close(); });
  lb.addEventListener("keydown", e => {
    if (e.key === "ArrowLeft") show(idx - 1, -1); if (e.key === "ArrowRight") show(idx + 1, 1);
    if (e.key === "+" || e.key === "=") { const r = stage.getBoundingClientRect(); zoomAt(z * 1.5, r.left + r.width / 2, r.top + r.height / 2); }
    if (e.key === "-" || e.key === "0") reset();
  });
  stage.addEventListener("wheel", e => { e.preventDefault(); zoomAt(z * (e.deltaY < 0 ? 1.2 : 1 / 1.2), e.clientX, e.clientY); }, { passive: false });
  const pts = new Map(); let moved = false, sx = 0, sy = 0, st = 0, pd = 0, pz = 1;
  stage.addEventListener("pointerdown", e => {
    stage.setPointerCapture(e.pointerId); pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    moved = false; sx = e.clientX; sy = e.clientY; st = Date.now();
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pd = Math.hypot(a.x - b.x, a.y - b.y); pz = z; }
  });
  stage.addEventListener("pointermove", e => {
    if (!pts.has(e.pointerId)) return;
    const p = pts.get(e.pointerId), dx = e.clientX - p.x, dy = e.clientY - p.y; pts.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (Math.abs(e.clientX - sx) + Math.abs(e.clientY - sy) > 6) moved = true;
    if (pts.size === 2) {
      const [a, b] = [...pts.values()], nd = Math.hypot(a.x - b.x, a.y - b.y);
      zoomAt(pz * nd / pd, (a.x + b.x) / 2, (a.y + b.y) / 2);
    } else if (z > 1) { tx += dx; ty += dy; clamp(); apply(false); }
  });
  const up = e => {
    if (!pts.has(e.pointerId)) return; pts.delete(e.pointerId);
    if (pts.size) return;
    const dx = e.clientX - sx;
    if (!moved && Date.now() - st < 400) { z > 1 ? reset() : zoomAt(2.5, e.clientX, e.clientY); }
    else if (z === 1 && Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1);
  };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
}

/* ---------- profil artysty: rozwijana pełna galeria */
$$("[data-ap-toggle]").forEach(b => {
  const box = d.getElementById(b.getAttribute("aria-controls")), t = $(".ap-toggle-t", b), t0 = t.textContent;
  b.addEventListener("click", () => {
    const open = b.getAttribute("aria-expanded") !== "true";
    b.setAttribute("aria-expanded", String(open)); t.textContent = open ? t.dataset.openT : t0;
    if (open) {
      box.hidden = false; box.style.height = "0px";
      requestAnimationFrame(() => { box.style.height = box.scrollHeight + "px"; box.classList.add("is-open"); });
      box.addEventListener("transitionend", function f(ev) { if (ev.target !== box) return; box.style.height = ""; box.removeEventListener("transitionend", f); });
    } else {
      box.style.height = box.scrollHeight + "px"; box.classList.remove("is-open");
      requestAnimationFrame(() => { box.style.height = "0px"; });
      box.addEventListener("transitionend", function f(ev) { if (ev.target !== box) return; box.hidden = true; box.style.height = ""; box.removeEventListener("transitionend", f); });
      b.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });
    }
  });
});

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

/* ---------- etykieta przy kursorze nad zdjęciami i przyciski z "magnesem" (tylko mysz) */
if (fine && !reduce) {
  root.classList.add("has-cursor");
  const c = $(".cursor"); let x = -100, y = -100, cx = x, cy = y;
  addEventListener("pointermove", e => { x = e.clientX; y = e.clientY; }, { passive: true });
  const loop = () => { cx += (x - cx) * 0.3; cy += (y - cy) * 0.3; c.style.translate = `${cx}px ${cy}px`; requestAnimationFrame(loop); };
  loop();
  d.addEventListener("pointerover", e => {
    const v = e.target.closest("[data-cursor=view]");
    c.classList.toggle("is-view", !!v);
    if (v) c.firstElementChild.textContent = v.dataset.cursorT || "Zobacz";
  });
  d.addEventListener("pointerleave", () => c.classList.remove("is-view"));
  $$("[data-magnetic]").forEach(b => {
    b.addEventListener("pointermove", e => { const r = b.getBoundingClientRect(); const mx = (e.clientX - r.left - r.width / 2) / r.width, my = (e.clientY - r.top - r.height / 2) / r.height; b.style.translate = `${mx * 8}px ${my * 8}px`; });
    b.addEventListener("pointerleave", () => b.style.translate = "");
  });
}

/* ---------- przejście między podstronami: czarna kurtyna z dołu do góry */
const wipe = $(".wipe");
if (wipe && !reduce) {
  let came = false;
  try { came = !!sessionStorage.getItem("wipe"); sessionStorage.removeItem("wipe"); } catch (_) {}
  if (came) {
    wipe.classList.add("is-cover");
    requestAnimationFrame(() => requestAnimationFrame(() => {
      wipe.classList.remove("is-cover"); wipe.classList.add("is-leave");
      setTimeout(() => { wipe.style.transition = "none"; wipe.classList.remove("is-leave"); void wipe.offsetHeight; wipe.style.transition = ""; }, 720);
    }));
  }
  d.addEventListener("click", e => {
    const a = e.target.closest("a[href]"); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === "_blank") return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || u.pathname === location.pathname || a.hasAttribute("download") || u.pathname.startsWith("/api/")) return;
    e.preventDefault();
    wipe.classList.add("is-on");
    try { sessionStorage.setItem("wipe", "1"); } catch (_) {}
    setTimeout(() => location.href = u.href, 620);
  });
  addEventListener("pageshow", e => { if (e.persisted) wipe.classList.remove("is-on", "is-cover"); });
}

/* ---------- formularz */
const form = $("[data-form]");
if (form) {
  const q = new URLSearchParams(location.search).get("artysta");
  if (q && form.artist.querySelector(`option[value="${CSS.escape(q)}"]`)) form.artist.value = q;
  const wz = new URLSearchParams(location.search).get("wzor");
  if (wz && /^\/img\/[\w.-]+$/.test(wz) && form.idea && !form.idea.value) {
    form.idea.value = `Podoba mi się ta praca: ${location.origin}${wz}\n\n`;
    const pv = d.createElement("p"); pv.className = "f-ref";
    const im = d.createElement("img"); im.src = wz; im.alt = "Wybrana praca"; im.width = 56; im.height = 70;
    pv.append(im, d.createTextNode("W opisie jest już link do tej pracy. Dopisz, co chcesz zmienić albo dodać.")); form.idea.closest(".f").prepend(pv);
  }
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
      track("zapytanie-wyslane", { artysta: fd.get("artist") || "dobierz", z_galerii: new URLSearchParams(location.search).has("wzor") ? "tak" : "nie" });
      ok.hidden = false; ok.focus();
    } catch (err) {
      status.classList.add("is-err");
      status.textContent = (err.message && err.message !== "Failed to fetch" ? err.message : "Nie udało się wysłać. Sprawdź połączenie i spróbuj ponownie.") + " Twoje dane zostały w formularzu.";
    } finally { btn.disabled = false; btnT.textContent = "Wyślij zapytanie"; }
  });
  $("[data-again]", form)?.addEventListener("click", () => { form.reset(); files = []; renderThumbs(); ok.hidden = true; $("[data-t]", form).value = Date.now(); $("#f-name").focus(); });
}

/* ---------- voucher: karta za kursorem */
if (fine && !reduce) $$("[data-tilt]").forEach(el => {
  const vc = $(".vc", el); if (!vc) return;
  el.addEventListener("pointermove", e => {
    const r = el.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
    vc.style.setProperty("--ry", `${(px - .5) * 14}deg`); vc.style.setProperty("--rx", `${(.5 - py) * 10}deg`);
    vc.style.setProperty("--gx", `${px * 100}%`); vc.style.setProperty("--gy", `${py * 100}%`);
  });
  el.addEventListener("pointerleave", () => ["--rx", "--ry", "--gx", "--gy"].forEach(k => vc.style.removeProperty(k)));
});

/* ---------- /vouchery/: podgląd na karcie, forma vouchera, adres, wysyłka */
const vf = $("[data-vform]");
if (vf) {
  const T = $("[data-t]", vf); T.value = Date.now();
  const num = $("[data-vc-amount]"), nm = $("[data-vc-name]");
  const amount = $("#v-amount"), recip = $("#v-recipient");
  const showAmount = () => {
    const v = Math.round(+amount.value); num.textContent = v > 0 ? v.toLocaleString("pl-PL") : "";
    num.classList.remove("is-bump"); void num.offsetWidth; num.classList.add("is-bump");
  };
  amount.addEventListener("input", showAmount);
  recip.addEventListener("input", () => nm.textContent = recip.value.trim());
  const seg = $("[data-seg]", vf), addr = $("[data-addr]", vf), addrIn = $$("input", addr);
  const setForm = () => {
    const paper = $('input[name="form"]:checked', vf)?.value === "papierowy";
    seg.classList.toggle("is-2", paper); addr.classList.toggle("is-open", paper);
    addrIn.forEach(i => { i.disabled = !paper; if (!paper) { i.removeAttribute("aria-invalid"); $("#e-" + i.name).textContent = ""; } });
  };
  $$('input[name="form"]', vf).forEach(r => r.addEventListener("change", setForm)); setForm();

  const status = $("[data-status]", vf), btn = $("[data-submit]", vf), btnT = $("[data-submit-t]", vf), ok = $("[data-ok]", vf);
  const msgs = {
    recipient: "Podaj imię i nazwisko osoby obdarowanej.",
    amount: "Podaj kwotę vouchera w złotych.",
    phone: "Podaj numer telefonu.",
    email: "Podaj adres e-mail w formacie nazwa@domena.pl.",
    street: "Podaj ulicę i numer.",
    postal: "Podaj kod pocztowy w formacie 00-000.",
    city: "Podaj miasto.",
    rodo: "Zaznacz zgodę, żebyśmy mogli zrealizować zamówienie.",
  };
  const check = el => {
    const err = $("#e-" + el.name); if (!err || el.disabled) return true;
    const bad = !el.checkValidity();
    err.textContent = bad ? msgs[el.name] : ""; el.setAttribute("aria-invalid", bad);
    return !bad;
  };
  $$("[required]", vf).forEach(el => el.addEventListener(el.type === "checkbox" ? "change" : "blur", () => check(el)));
  vf.addEventListener("submit", async e => {
    e.preventDefault();
    const req = $$("[required]", vf).filter(el => !el.disabled);
    if (!req.map(check).every(Boolean)) {
      req.find(el => el.getAttribute("aria-invalid") === "true")?.focus();
      status.textContent = "Popraw zaznaczone pola."; status.classList.add("is-err"); return;
    }
    status.classList.remove("is-err"); status.textContent = "";
    btn.disabled = true; btnT.textContent = "Wysyłamy…";
    try {
      const r = await fetch(vf.action, { method: "POST", body: new FormData(vf), headers: { Accept: "application/json" } });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.error || "Serwer nie przyjął zamówienia.");
      track("voucher-zamowiony", { forma: new FormData(vf).get("form") || "" });
      ok.hidden = false; ok.focus();
    } catch (err) {
      status.classList.add("is-err");
      status.textContent = (err.message && err.message !== "Failed to fetch" ? err.message : "Nie udało się wysłać. Sprawdź połączenie i spróbuj ponownie.") + " Twoje dane zostały w formularzu.";
    } finally { btn.disabled = false; btnT.textContent = "Zamów voucher"; }
  });
  $("[data-again]", vf)?.addEventListener("click", () => {
    vf.reset(); ok.hidden = true; T.value = Date.now(); num.textContent = ""; nm.textContent = ""; setForm(); recip.focus();
  });
}

/* ---------- podpowiedź przewijania w bok (dotyk): pasek lekko „odjeżdża” i wraca */
if (!fine && !reduce) {
  const hint = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    hint.unobserve(e.target);
    const t = e.target;
    setTimeout(() => $$(":scope > li", t).forEach(li => li.animate(
      [{ transform: "none" }, { transform: "translateX(-4.5rem)" }, { transform: "none" }],
      { duration: 1200, easing: "cubic-bezier(.45,0,.2,1)" })), 350);
  }), { threshold: 0.6 });
  $$("[data-strip]").forEach(t => hint.observe(t));
}

/* ---------- zielona otoczka tylko na jasnych tytułach (białe, różowe), nie na ciemnych */
const OL_SEL = ".h2,.huge,.statement,.card-name,.pr-step h3,.pr-num,.tile-more-n,.split-name,.cp-h,.ch-name,.cp-more-t,.g-h,.g-cta-t,.gp-name,.fq-h,.fq-group h2,.fq-cta-t,.ftr-big,.ftr-word,.ap-name,.next-name,.vt-h,.vp-h,.ph-name";
const isLight = el => { const m = getComputedStyle(el).color.match(/[\d.]+/g); if (!m) return false;
  const [r, g, b] = m.map(Number).map(v => { v /= 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
  return .2126 * r + .7152 * g + .0722 * b > .35; };
const outline = () => $$(OL_SEL).forEach(el => {
  el.classList.remove("ol"); $$(".ol", el).forEach(c => c.classList.remove("ol"));
  if (isLight(el)) el.classList.add("ol");
  else $$("em, i, span", el).forEach(c => { if (isLight(c)) c.classList.add("ol"); });
});
outline();
matchMedia("(prefers-color-scheme: dark)").addEventListener?.("change", outline);
/* ---------- opinie: trzy cytaty naraz, strzałki przesuwają o jeden, na telefonie wyraźny swipe o jeden */
const rvT = $("[data-rv-track]");
if (rvT) {
  const qs = $$(".rv-q", rvT), nav = $("[data-rv-nav]"), prev = $("[data-rv-prev]"), next = $("[data-rv-next]");
  qs.forEach(q => io.observe(q));
  const step = () => qs[1] ? qs[1].offsetLeft - qs[0].offsetLeft : rvT.clientWidth;
  const sync = () => {
    const max = rvT.scrollWidth - rvT.clientWidth - 2;
    if (nav) nav.classList.toggle("is-off", max <= 0);
    if (prev) prev.disabled = rvT.scrollLeft <= 2;
    if (next) next.disabled = rvT.scrollLeft >= max;
  };
  prev?.addEventListener("click", () => rvT.scrollBy({ left: -step(), behavior: reduce ? "auto" : "smooth" }));
  next?.addEventListener("click", () => rvT.scrollBy({ left: step(), behavior: reduce ? "auto" : "smooth" }));
  /* telefon: natywny poziomy pan jest wyłączony (touch-action: pan-y), żeby opinie nie jeździły przy przewijaniu strony.
     Przesuwamy o jedną opinię tylko przy wyraźnym, poziomym geście. */
  let tx = 0, ty = 0, tt = 0;
  rvT.addEventListener("touchstart", e => { const t = e.touches[0]; tx = t.clientX; ty = t.clientY; tt = Date.now(); }, { passive: true });
  rvT.addEventListener("touchend", e => {
    const t = e.changedTouches[0], dx = t.clientX - tx, dy = t.clientY - ty;
    if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy) * 2 || Date.now() - tt > 800) return;
    rvT.scrollBy({ left: dx < 0 ? step() : -step(), behavior: reduce ? "auto" : "smooth" });
  }, { passive: true });
  rvT.addEventListener("scroll", sync, { passive: true });
  addEventListener("resize", sync);
  sync();
}
}

/* ---------- analityka (Umami): kliknięcia w kontakt i CTA z podglądu pracy */
d.addEventListener("click", e => {
  const a = e.target.closest?.("a[href]"); if (!a) return;
  const h = a.getAttribute("href"), where = { strona: location.pathname };
  if (h.startsWith("tel:")) track("klik-telefon", where);
  else if (h.startsWith("mailto:")) track("klik-email", where);
  else if (/instagram\.com/.test(h)) track("klik-instagram", { ...where, profil: h.replace(/^.*instagram\.com\/|\/$/g, "") });
  else if (a.matches("[data-lb-cta]")) track("chce-ten-styl", { artysta: a.dataset.artist || "" });
}, { capture: true });
