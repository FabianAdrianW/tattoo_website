// NASZA Tattoo Shop · Cloudflare Worker
// Serwuje statyczną stronę z ./dist (binding ASSETS) i obsługuje POST /api/zapytanie oraz /api/voucher.
// Mail wysyłany przez Cloudflare Email Routing (binding SEND_EMAIL) na zweryfikowany adres MAIL_TO.
import { EmailMessage } from "cloudflare:email";

const MAX_FILES = 3;
const MAX_FILE = 8 * 1024 * 1024;     // po zmniejszeniu w przeglądarce pliki mają zwykle < 1 MB
const MAX_TOTAL = 20 * 1024 * 1024;
const ARTISTS = {
  dobierz: "Dobierzcie mi artystę", cadi: "Cadi", sliwka: "Śliwka", "z-lasu": "Z Lasu", usmy: "USMY", nessie: "Nessie",
  "alex-watala": "Alex Watala", "horo-sho": "Horo Sho", kita: "Kita", "si-dyk": "Si_dyk", marchewa: "Marchewa", "episode-47": "Episode_47 (guest)",
};

const json = (body, status = 200) => new Response(JSON.stringify(body), {
  status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
});
const clean = (v, max) => String(v ?? "").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, "").trim().slice(0, max);
const b64 = str => btoa(String.fromCharCode(...new TextEncoder().encode(str)));
const b64bytes = buf => { let s = ""; const a = new Uint8Array(buf); for (let i = 0; i < a.length; i += 0x8000) s += String.fromCharCode(...a.subarray(i, i + 0x8000)); return btoa(s); };
const wrap76 = s => s.replace(/.{1,76}/g, "$&\r\n");
const encWord = s => `=?UTF-8?B?${b64(s)}?=`;
const esc = s => s.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

async function handleInquiry(request, env) {
  if (request.method !== "POST") return json({ ok: false, error: "Metoda niedozwolona." }, 405);
  const len = Number(request.headers.get("content-length") || 0);
  if (len > MAX_TOTAL + 200_000) return json({ ok: false, error: "Załączniki są za duże. Wyślij mniejsze zdjęcia." }, 413);

  let fd;
  try { fd = await request.formData(); } catch { return json({ ok: false, error: "Nieprawidłowe dane formularza." }, 400); }

  // antyspam: honeypot + minimalny czas wypełniania (3 s)
  if (clean(fd.get("company"), 100)) return json({ ok: true });
  const t = Number(fd.get("t") || 0);
  if (t && Date.now() - t < 3000) return json({ ok: false, error: "Formularz wysłany zbyt szybko. Spróbuj ponownie." }, 429);

  const d = {
    name: clean(fd.get("name"), 80), email: clean(fd.get("email"), 160), phone: clean(fd.get("phone"), 30),
    artist: ARTISTS[clean(fd.get("artist"), 40)] || "Dobierzcie mi artystę", idea: clean(fd.get("idea"), 3000),
    spot: clean(fd.get("spot"), 80), size: clean(fd.get("size"), 40), style: clean(fd.get("style"), 40),
    age: fd.get("age") === "tak", rodo: fd.get("rodo") === "tak",
  };
  const errors = [];
  if (!d.name) errors.push("imię");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email)) errors.push("e-mail");
  if (d.idea.length < 10) errors.push("opis pomysłu");
  if (!d.age) errors.push("potwierdzenie wieku");
  if (!d.rodo) errors.push("zgoda na przetwarzanie danych");
  if (errors.length) return json({ ok: false, error: `Uzupełnij: ${errors.join(", ")}.` }, 422);

  const files = fd.getAll("files").filter(f => f && typeof f === "object" && f.size > 0).slice(0, MAX_FILES);
  let total = 0;
  for (const f of files) {
    if (!/^image\//.test(f.type)) return json({ ok: false, error: "Załączniki muszą być zdjęciami." }, 415);
    if (f.size > MAX_FILE) return json({ ok: false, error: "Jedno ze zdjęć jest za duże (max 8 MB)." }, 413);
    total += f.size;
  }
  if (total > MAX_TOTAL) return json({ ok: false, error: "Załączniki są za duże łącznie." }, 413);

  const rows = [
    ["Imię", d.name], ["E-mail", d.email], ["Telefon", d.phone || "brak"], ["Artysta", d.artist],
    ["Miejsce na ciele", d.spot || "brak"], ["Rozmiar", d.size || "brak"], ["Styl", d.style || "nie wie"],
    ["Wiek 18+ lub z opiekunem", d.age ? "tak" : "nie"], ["Zdjęcia", String(files.length)],
  ];
  return send(env, {
    title: "Nowe zapytanie ze strony", subject: `Zapytanie: ${d.name} · ${d.artist}`,
    rows, note: ["Pomysł", d.idea], replyName: d.name, replyEmail: d.email, files,
  });
}

// wspólna wysyłka maila (zapytania i vouchery)
async function send(env, { title, subject, rows, note, replyName, replyEmail, files = [] }) {
  const text = `${title} (NASZA Tattoo Shop)\n\n${rows.map(([k, v]) => `${k}: ${v}`).join("\n")}\n` + (note ? `\n${note[0]}:\n${note[1]}\n` : "");
  const htmlBody = `<div style="font-family:Arial,sans-serif;font-size:15px;color:#16211A"><h2 style="color:#245A28">${esc(title)}</h2><table cellpadding="6" style="border-collapse:collapse">${rows.map(([k, v]) => `<tr><td style="color:#5F5B50">${esc(k)}</td><td><b>${esc(v)}</b></td></tr>`).join("")}</table>` + (note ? `<h3>${esc(note[0])}</h3><p style="white-space:pre-wrap">${esc(note[1])}</p>` : "") + `</div>`;
  const boundary = "nasza-" + crypto.randomUUID();
  const alt = "alt-" + crypto.randomUUID();
  const from = env.MAIL_FROM, to = env.MAIL_TO;
  const parts = [
    `--${boundary}\r\nContent-Type: multipart/alternative; boundary="${alt}"\r\n\r\n` +
    `--${alt}\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n${wrap76(b64(text))}\r\n` +
    `--${alt}\r\nContent-Type: text/html; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n${wrap76(b64(htmlBody))}\r\n--${alt}--\r\n`,
  ];
  for (const f of files) {
    const name = clean(f.name, 80).replace(/["\\\r\n]/g, "_") || "inspiracja.jpg";
    parts.push(`--${boundary}\r\nContent-Type: ${f.type}; name="${encWord(name)}"\r\nContent-Disposition: attachment; filename="${encWord(name)}"\r\nContent-Transfer-Encoding: base64\r\n\r\n${wrap76(b64bytes(await f.arrayBuffer()))}\r\n`);
  }
  const raw =
    `From: ${encWord("Strona NASZA")} <${from}>\r\n` +
    `To: <${to}>\r\n` +
    `Reply-To: ${encWord(replyName)} <${replyEmail}>\r\n` +
    `Subject: ${encWord(subject)}\r\n` +
    `Message-ID: <${crypto.randomUUID()}@${from.split("@")[1]}>\r\n` +
    `Date: ${new Date().toUTCString()}\r\n` +
    `MIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary="${boundary}"\r\n\r\n` +
    parts.join("") + `--${boundary}--\r\n`;
  try {
    await env.SEND_EMAIL.send(new EmailMessage(from, to, raw));
  } catch (e) {
    console.error("send_email failed", e);
    return json({ ok: false, error: "Nie udało się wysłać wiadomości. Spróbuj ponownie albo napisz na naszakosmiczna@gmail.com." }, 502);
  }
  return json({ ok: true });
}

async function handleVoucher(request, env) {
  if (request.method !== "POST") return json({ ok: false, error: "Metoda niedozwolona." }, 405);
  if (Number(request.headers.get("content-length") || 0) > 50_000) return json({ ok: false, error: "Za dużo danych." }, 413);
  let fd;
  try { fd = await request.formData(); } catch { return json({ ok: false, error: "Nieprawidłowe dane formularza." }, 400); }
  if (clean(fd.get("company"), 100)) return json({ ok: true });
  const t = Number(fd.get("t") || 0);
  if (t && Date.now() - t < 3000) return json({ ok: false, error: "Formularz wysłany zbyt szybko. Spróbuj ponownie." }, 429);
  const v = {
    recipient: clean(fd.get("recipient"), 120), amount: Math.round(Number(clean(fd.get("amount"), 12))),
    phone: clean(fd.get("phone"), 30), email: clean(fd.get("email"), 160),
    form: clean(fd.get("form"), 20) === "papierowy" ? "papierowy" : "elektroniczny",
    street: clean(fd.get("street"), 120), postal: clean(fd.get("postal"), 6), city: clean(fd.get("city"), 80),
    rodo: fd.get("rodo") === "tak",
  };
  const errors = [];
  if (!v.recipient) errors.push("imię i nazwisko osoby obdarowanej");
  if (!(v.amount > 0 && v.amount <= 100000)) errors.push("kwota");
  if (v.phone.replace(/\D/g, "").length < 9) errors.push("numer telefonu");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.email)) errors.push("e-mail");
  if (v.form === "papierowy") {
    if (!v.street) errors.push("ulica i numer");
    if (!/^\d{2}-?\d{3}$/.test(v.postal)) errors.push("kod pocztowy");
    if (!v.city) errors.push("miasto");
  }
  if (!v.rodo) errors.push("zgoda na przetwarzanie danych");
  if (errors.length) return json({ ok: false, error: `Uzupełnij: ${errors.join(", ")}.` }, 422);
  const rows = [
    ["Osoba obdarowana", v.recipient], ["Kwota", `${v.amount} zł`], ["Forma", v.form],
    ...(v.form === "papierowy" ? [["Adres do wysyłki", `${v.street}, ${v.postal} ${v.city}`]] : []),
    ["Telefon", v.phone], ["E-mail", v.email],
  ];
  return send(env, {
    title: "Zamówienie vouchera", subject: `VOUCHER: ${v.amount} zł · ${v.recipient}`,
    rows, replyName: "Zamawiający voucher", replyEmail: v.email,
  });
}

// Wideo z obsługą Range (206). Statyczne assety oddają zawsze cały plik ze statusem 200,
// a Safari na iOS bez odpowiedzi 206 nie odtwarza <video> wcale.
async function serveVideo(request, env) {
  if (request.method !== "GET" && request.method !== "HEAD") return new Response(null, { status: 405, headers: { allow: "GET, HEAD" } });
  const res = await env.ASSETS.fetch(new Request(request.url));
  if (res.status !== 200) return res;
  const buf = await res.arrayBuffer();
  const size = buf.byteLength;
  const headers = new Headers(res.headers);
  headers.set("accept-ranges", "bytes");
  headers.set("cache-control", "public, max-age=604800");
  headers.delete("content-encoding");
  const range = request.headers.get("range");
  const m = range && /^bytes=(\d*)-(\d*)$/.exec(range.trim());
  if (!m || (m[1] === "" && m[2] === "")) {
    headers.set("content-length", String(size));
    return new Response(request.method === "HEAD" ? null : buf, { status: 200, headers });
  }
  let start, end;
  if (m[1] === "") { start = Math.max(0, size - Number(m[2])); end = size - 1; }   // bytes=-N
  else { start = Number(m[1]); end = m[2] === "" ? size - 1 : Math.min(Number(m[2]), size - 1); }
  if (start >= size || start > end) {
    headers.set("content-range", `bytes */${size}`); headers.delete("content-length");
    return new Response(null, { status: 416, headers });
  }
  headers.set("content-range", `bytes ${start}-${end}/${size}`);
  headers.set("content-length", String(end - start + 1));
  return new Response(request.method === "HEAD" ? null : buf.slice(start, end + 1), { status: 206, headers });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/zapytanie") return handleInquiry(request, env);
    if (url.pathname === "/api/voucher") return handleVoucher(request, env);
    if (url.pathname.startsWith("/video/") && url.pathname.endsWith(".mp4")) return serveVideo(request, env);
    return env.ASSETS.fetch(request);
  },
};
