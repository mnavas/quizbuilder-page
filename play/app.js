/* QuizBuilder in the browser: practise, play in teams, ask, print. No server and nothing sent anywhere.
   Everything that comes from a file, a link or the clipboard is shown as text (never as HTML). */
import { parseQuestions, toImport } from "./parse.js";

const ES = document.documentElement.lang === "es";
const ROOT = new URL("..", import.meta.url).href;            // the website's folder
const L = (en, es) => (ES ? es : en);
const app = document.getElementById("app");
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem("qb:" + k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem("qb:" + k, JSON.stringify(v)); return true; } catch { return false; } },
  del(k) { try { localStorage.removeItem("qb:" + k); } catch {} },
};

function h(tag, props, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(props || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else if (k === "class") e.className = v;
    else if (k in e && k !== "list" && typeof v !== "string") e[k] = v;
    else e.setAttribute(k, v === true ? "" : v);
  }
  e.append(...kids.flat(9).filter((x) => x != null && x !== false));
  return e;
}
const letter = (i) => String.fromCharCode(65 + i);
const shuffle = (a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const plain = (s) => String(s).toLowerCase().trim().replace(/\s+/g, " ").replace(/\.$/, "").trim();
const same = (a, b) => a.length === b.length && a.every((x) => b.includes(x));
const TF = [L("True", "Verdadero"), L("False", "Falso")];

// ── Questions: from a QuizBuilder file, or from pasted text ─────────────────
function words(node) {
  if (typeof node === "string") return node;
  if (!node || typeof node !== "object") return "";
  if (node.type === "text") return String(node.text || "");
  if (node.type === "hardBreak") return "\n";
  if (/math|formula|latex/i.test(node.type || "")) return String(node.attrs?.latex || node.attrs?.formula || "");
  const parts = (node.content || []).map(words);
  return parts.join(node.type === "doc" ? "\n" : "");
}
const hasMedia = (n) => !!n && typeof n === "object" && (/image|audio|video/i.test(n.type || "") || (n.content || []).some(hasMedia));

function fromFile(data) {
  const t = data?.test || data;
  if (!t || !Array.isArray(t.blocks)) throw new Error("not a quiz");
  const quiz = { title: String(t.title || L("My questions", "Mis preguntas")), description: words(t.description), q: [], left: 0 };
  for (const b of t.blocks) for (const x of b.questions || []) {
    const raw = x.options_json || x.options || [];
    let options = raw.map((o) => (typeof o === "string" ? o : words(o.content_json ?? o.text ?? o)));
    const ids = raw.map((o, i) => String(typeof o === "string" ? letter(i) : o.id ?? letter(i)).toLowerCase());
    const q = { type: x.type, prompt: words(x.prompt_json ?? x.prompt), options, right: [], why: words(x.explanation_json ?? x.explanation), part: String(b.title || "") };
    let ca = x.correct_answer;
    const at = (v) => { const s = String(v).trim(); const i = options.indexOf(s); return i >= 0 ? i : ids.indexOf(s.toLowerCase()); };
    if (x.type === "true_false") {
      q.options = TF;
      const v = String(ca?.value ?? (Array.isArray(ca) ? ca[0] : ca)).toLowerCase();
      q.right = v === "true" ? [0] : v === "false" ? [1] : [];
    } else if (x.type === "multiple_choice") { const v = ca?.value ?? (Array.isArray(ca) ? ca[0] : ca); q.right = v == null ? [] : [at(v)]; }
    else if (x.type === "multiple_select") q.right = (ca?.values ?? (typeof ca === "string" ? ca.split(",") : ca) ?? []).map(at);
    else if (x.type === "short_text") q.text = ca == null ? [] : typeof ca === "string" ? [ca] : [ca.text, ...(ca.also || [])].filter(Boolean).map(String);
    else if (x.type === "scale") { q.area = String(ca?.area || ""); q.values = ids.map((id) => number(ca?.values?.[id])); }
    else if (x.type !== "long_text") { quiz.left++; continue; }
    q.right = q.right.filter((i) => i >= 0);
    if (hasMedia(x.prompt_json) || x.media_ref || x.audio || !q.prompt.trim()) { quiz.left++; continue; }
    quiz.q.push(q);
  }
  if (!quiz.q.length) throw new Error("empty");
  return quiz;
}

/** Rows copied from a spreadsheet or exported by another tool.
 *  Kahoot's sheet: number, question, 2 to 4 answers, seconds, which are right. Two columns (Quizlet, Anki): word and meaning. */
function fromRows(text) {
  const rows = text.split(/\r?\n/).filter((l) => l.trim() && !l.startsWith("#")).map((l) => l.split("\t").map((c) => c.trim().replace(/^"(.*)"$/s, "$1").replace(/""/g, '"')));
  if (rows.length < 1 || rows.filter((r) => r.length > 1).length < rows.length * 0.8) return null;
  const out = [];
  for (const r of rows) {
    while (r.length && !r[r.length - 1]) r.pop();
    const right = (r[r.length - 1] || "").split(/[,;]\s*/);
    if (r.length < 4 || !right.every((x) => /^[1-6]$/.test(x))) continue;
    const c = r.slice(0, -1);
    if (/^\d{1,3}$/.test(c[0]) && c.length > 3) c.shift();
    // The seconds are the cell before the answer key. Only Kahoot's own values, and only if an answer stays on each side.
    if (/^(5|10|20|30|60|90|120|240)$/.test(c[c.length - 1]) && c.length > 3) c.pop();
    const options = c.slice(1), keep = options.map((o, i) => (o ? i : -1)).filter((i) => i >= 0);
    const idx = right.map((x) => keep.indexOf(Number(x) - 1)).filter((i) => i >= 0);
    if (!c[0] || keep.length < 2 || !idx.length) continue;
    out.push({ type: idx.length > 1 ? "multiple_select" : "multiple_choice", prompt: c[0], options: keep.map((i) => options[i]), right: idx });
  }
  if (out.length) return out;
  const pairs = rows.filter((r) => r[0] && r[1]);
  if (pairs.length < 4 || pairs.length < rows.length * 0.8) return null;
  const meanings = [...new Set(pairs.map((r) => r[1]))];
  if (meanings.length < 4) return null;
  return pairs.map((r) => {
    const options = shuffle([r[1], ...shuffle(meanings.filter((m) => m !== r[1])).slice(0, 3)]);
    return { type: "multiple_choice", prompt: r[0], options, right: [options.indexOf(r[1])] };
  });
}
function fromText(text) {
  const rows = text.includes("\t") ? fromRows(text) : null;
  if (rows) return rows.map((q) => ({ why: "", part: "", ...q }));
  return parseQuestions(text).map((p) => ({
    type: p.type, prompt: p.prompt, why: "", part: "", missing: p.missing,
    options: p.type === "true_false" ? TF : p.options,
    right: p.type === "true_false" ? (p.answer ? [p.answer === "true" ? 0 : 1] : []) : p.correct,
    text: p.type === "short_text" ? [p.answer] : undefined,
  }));
}
/** The file QuizBuilder opens with Tests → Import. */
function toFile(quiz) {
  const blocks = [];
  for (const q of quiz.q) {
    if (!blocks.length || blocks[blocks.length - 1].title !== q.part) blocks.push({ title: q.part, questions: [] });
    let x;
    if (q.type === "scale") x = { type: "scale", prompt: q.prompt, options: q.options, correct_answer: { area: q.area, values: Object.fromEntries(q.values.map((v, i) => [letter(i).toLowerCase(), v]).filter(([, v]) => v !== null)) } };
    else {
      x = toImport({ type: q.type, prompt: q.prompt, options: q.type === "true_false" ? [] : q.options, correct: q.right, answer: q.type === "true_false" ? (q.right.length ? ["true", "false"][q.right[0]] : "") : q.text?.[0] || "" });
      if (q.text?.length > 1) x.correct_answer.also = q.text.slice(1);
      if (q.type === "long_text") x.points = 0;
      if (q.why) x.explanation_json = { type: "doc", content: [{ type: "paragraph", content: [{ type: "text", text: q.why }] }] };
    }
    blocks[blocks.length - 1].questions.push(x);
  }
  return { quizbuilder_version: "1", test: { title: quiz.title, description: quiz.description || null, blocks: blocks.map((b) => ({ ...b, title: b.title || null })) } };
}

// ── A quiz inside a link. The part after # stays in the browser: no website receives it. ─────────
const CODE = { multiple_choice: "m", multiple_select: "s", true_false: "t", short_text: "w", long_text: "o", scale: "e" };
const TYPE = Object.fromEntries(Object.entries(CODE).map(([a, b]) => [b, a]));
async function squeeze(bytes, Stream) {
  const r = new Blob([bytes]).stream().pipeThrough(new Stream("deflate-raw")).getReader();
  const parts = []; let n = 0;
  for (;;) { const { done, value } = await r.read(); if (done) break; n += value.length; if (n > 2e6) throw new Error("too big"); parts.push(value); }
  return new Uint8Array(await new Blob(parts).arrayBuffer());
}
async function pack(quiz) {
  const small = [quiz.title, quiz.description, quiz.q.map((q) => [CODE[q.type], q.prompt, q.type === "true_false" ? 0 : q.options, q.type === "scale" ? q.values : q.type === "short_text" ? q.text : q.right, q.type === "scale" ? q.area : q.why || 0, q.part || 0])];
  const z = await squeeze(new TextEncoder().encode(JSON.stringify(small)), CompressionStream);
  let s = ""; for (const b of z) s += String.fromCharCode(b);
  return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
async function unpack(code) {
  const s = atob(code.replace(/-/g, "+").replace(/_/g, "/"));
  const [title, description, qs] = JSON.parse(new TextDecoder().decode(await squeeze(Uint8Array.from(s, (c) => c.charCodeAt(0)), DecompressionStream)));
  const str = (x) => String(x || "").slice(0, 5000);
  const q = qs.slice(0, 500).filter((x) => TYPE[x[0]]).map(([c, p, o, r, w, part]) => {
    const type = TYPE[c], list = Array.isArray(r) ? r : [];
    const options = type === "true_false" ? TF : (Array.isArray(o) ? o : []).slice(0, 12).map(str);
    return { type, prompt: str(p), options, part: str(part), right: type === "scale" || type === "short_text" ? [] : list.map(Number).filter((i) => i >= 0 && i < options.length),
      why: type === "scale" ? "" : str(w), area: type === "scale" ? str(w) : undefined, values: type === "scale" ? options.map((_, i) => number(list[i])) : undefined, text: type === "short_text" ? list.map(str) : undefined };
  });
  if (!q.length) throw new Error("empty");
  return { title: str(title), description: str(description), q };
}

// ── What each quiz can be used for ───────────────────────────────────────────
/** The number of an answer; null for one that doesn't count, like "I can't tell". */
function number(v) { return v == null || v === "" || !Number.isFinite(Number(v)) ? null : Number(v); }
const lowestFirst = (values) => { const v = values.filter((x) => x !== null).sort((a, b) => a - b); return values.map((x) => (x === null ? null : v.shift())); };
const gradable = (q) => q.right.length > 0 || q.text?.length > 0;
const playable = (q) => gradable(q);
const isSurvey = (quiz) => !quiz.q.some(gradable);

const READY = [
  ["trivia-night", L("Trivia night", "Noche de trivia"), L("15 questions, three rounds", "15 preguntas, tres rondas"), "play"],
  ["new-year", L("New Year's party", "Fiesta de fin de año"), L("12 questions for the wait until midnight", "12 preguntas para esperar la medianoche"), "play"],
  ["ecuador", L("How well do you know Ecuador?", "¿Cuánto conoces Ecuador?"), L("15 questions, each explained", "15 preguntas, cada una explicada"), "play"],
  ["how-well-do-you-know", L("How well do you know the couple?", "¿Cuánto conoces a los novios?"), L("A model to write your own", "Un modelo para escribir el tuyo"), "play"],
  ["admission-practice", L("Practice for an exam", "Práctica para un examen"), L("10 number questions, each explained", "10 preguntas de números, explicadas"), "practise"],
  ["planets", L("The solar system", "El sistema solar"), L("12 questions for a class", "12 preguntas para una clase"), "play"],
  ["safety-induction", L("Safety induction", "Inducción de seguridad"), L("For new staff", "Para personal nuevo"), "ask"],
  ["course-feedback", L("How was the course?", "¿Qué tal el curso?"), L("Feedback in two minutes", "Opiniones en dos minutos"), "ask"],
  ["team-survey", L("Team survey", "Encuesta al equipo"), L("How work is going", "Cómo va el trabajo"), "ask"],
  ["check-in", L("How has your week been?", "¿Cómo estuvo tu semana?"), L("To open a conversation; not a diagnosis", "Para abrir una conversación; no es un diagnóstico"), "ask"],
  ["observation-form", L("Observation form", "Ficha de observación"), L("Family, tutor and psychologist, about the same child", "Familia, tutoría y psicología, sobre la misma persona"), "ask"],
  ["skills-practice", L("Skills practice", "Práctica de habilidades"), L("Words, numbers, order and detail", "Palabras, números, orden y detalle"), "practise"],
];
const MORE = ES ? [] : [["Naruto_Tribia", "Naruto trivia", "213 questions", "play"], ["super-mario-trivia", "Super Mario trivia", "13 questions", "play"], ["Kanji_for_taveling", "Kanji for travelling", "52 signs you will see in Japan", "practise"], ["driving-exam-example", "Driving theory", "40 example questions, not an official exam", "practise"]];

const WAYS = {
  practise: [L("Practise", "Practicar"), L("One at a time, with the answer right away. Then again only the ones you missed.", "Una por una, con la respuesta al instante. Después, solo las que fallaste.")],
  play: [L("Play in teams", "Jugar en equipos"), L("On the TV or projector, with a clock. You give the points.", "En la tele o el proyector, con reloj. Tú das los puntos.")],
  ask: [L("Let people answer", "Que contesten"), L("Pass this device around. Results add up here.", "Pasa este dispositivo de mano en mano. Los resultados se suman aquí.")],
  print: [L("Print", "Imprimir"), L("The questions on paper, with an answer key.", "Las preguntas en papel, con una hoja de respuestas.")],
};

let quiz = null, quizId = "", stop = () => {};
function show(...kids) { stop(); stop = () => {}; document.body.classList.remove("stage"); app.replaceChildren(...kids.flat(9).filter(Boolean)); window.scrollTo(0, 0); app.querySelector("h1")?.focus({ preventScroll: true }); }
const title = (t) => h("h1", { tabindex: "-1" }, t);
const btn = (t, f, c = "") => h("button", { type: "button", class: "btn " + c, onclick: f }, t);
const back = (f, t = L("← Back", "← Volver")) => h("button", { type: "button", class: "back", onclick: f }, t);
const full = () => ROOT + (ES ? "es/" : "") + "#install";
const count = (n) => n === 1 ? L("1 question", "1 pregunta") : `${n} ${L("questions", "preguntas")}`;
function setUrl(q, hash = "") { history.replaceState(null, "", location.pathname + (q ? "?q=" + q : "") + hash); }
async function hashOf(q) { const s = JSON.stringify(q.q.map((x) => [x.prompt, x.options])); let n = 5381; for (let i = 0; i < s.length; i++) n = (n * 33 ^ s.charCodeAt(i)) >>> 0; return n.toString(36); }

// ── First screen ─────────────────────────────────────────────────────────────
function home(message) {
  quiz = null; setUrl("");
  const mine = store.get("mine", []);
  const card = ([id, name, hint, way]) => h("button", { type: "button", class: "pick " + way, onclick: () => openReady(id) }, h("b", {}, name), h("span", {}, hint));
  const area = h("textarea", { "aria-label": L("Your questions", "Tus preguntas"), rows: 9, spellcheck: "false", placeholder: L("1. What is the capital of Ecuador?\na) Guayaquil\n*b) Quito\nc) Cuenca\n\n2. Chimborazo is a volcano. (T)\n\n3. A synonym of \"happy\".\nAnswer: glad", "1. ¿Cuál es la capital del Ecuador?\na) Guayaquil\n*b) Quito\nc) Cuenca\n\n2. El Chimborazo es un volcán. (V)\n\n3. Un sinónimo de «feliz».\nRespuesta: contento") });
  const name = h("input", { type: "text", maxlength: "120", placeholder: L("A name for it", "Un nombre"), "aria-label": L("Name of the quiz", "Nombre del cuestionario") });
  const seen = h("div", { class: "seen", "aria-live": "polite" });
  const use = btn(L("Use these questions", "Usar estas preguntas"), () => {
    const q = fromText(area.value); if (!q.length) return;
    keep({ title: name.value.trim() || L("My questions", "Mis preguntas"), description: "", q });
  });
  const look = () => {
    const q = area.value.trim() ? fromText(area.value) : [];
    use.disabled = !q.length;
    const miss = q.filter((x) => x.missing).length;
    seen.replaceChildren(...(q.length ? [h("p", {}, h("b", {}, count(q.length)), miss ? ` · ${miss} ${L("without a right answer marked", "sin respuesta correcta marcada")}` : ""),
      ...q.slice(0, 5).map((x) => h("p", { class: "line" }, x.prompt, x.right.length ? h("i", {}, " ✓ " + x.right.map((i) => x.options[i]).join(", ")) : x.text ? h("i", {}, " ✓ " + x.text[0]) : "")), q.length > 5 ? h("p", { class: "line" }, "…") : ""] : []));
  };
  area.addEventListener("input", look); look();
  const file = h("input", { type: "file", accept: ".json,.txt,.tsv,application/json,text/plain", hidden: true, onchange: async () => {
    const f = file.files[0]; if (!f) return;
    try { const t = await f.text(); if (f.name.endsWith(".json")) keep(fromFile(JSON.parse(t.replace(/^\uFEFF/, "")))); else { area.value = t; look(); } }
    catch { home(L("I couldn't read questions in that file. It has to be a QuizBuilder file or text.", "No pude leer preguntas en ese archivo. Tiene que ser un archivo de QuizBuilder o un texto.")); }
    file.value = "";
  } });
  show(h("div", { class: "top" }, title(L("Use it right here", "Úsalo aquí mismo")), h("p", { class: "lead" }, L("Pick a quiz or bring your own questions. Nothing to install, no account, and what you write stays in this browser.", "Elige un cuestionario o trae tus preguntas. Sin instalar nada, sin cuenta, y lo que escribes se queda en este navegador."))),
    message && h("p", { class: "warn", role: "alert" }, message),
    mine.length > 0 && h("section", {}, h("h2", {}, L("Yours", "Tuyos")), h("div", { class: "picks" }, mine.map((m) => h("button", { type: "button", class: "pick mine", onclick: () => { quiz = m.quiz; quizId = m.id; menu(); } }, h("b", {}, m.quiz.title), h("span", {}, count(m.quiz.q.length)))))),
    h("section", {}, h("h2", {}, L("Ready to use", "Listos para usar")), h("div", { class: "picks" }, READY.map(card), MORE.map(card))),
    h("section", { id: "own" }, h("h2", {}, L("Your own questions", "Tus propias preguntas")),
      h("p", { class: "hint" }, L("Paste them from Word, a PDF or a message, with an asterisk before each right answer. Rows copied from a Kahoot spreadsheet and word lists from Quizlet or Anki work too.", "Pégalas desde Word, un PDF o un mensaje, con un asterisco antes de cada respuesta correcta. También sirven las filas copiadas de una hoja de Kahoot y las listas de palabras de Quizlet o Anki.")),
      h("div", { class: "own" }, h("div", {}, area, h("div", { class: "row" }, name, use, h("button", { type: "button", class: "btn o", onclick: () => file.click() }, L("Open a file", "Abrir un archivo")), file)), seen)));
}
async function keep(q) {
  quiz = q; quizId = "m-" + await hashOf(q);
  const mine = store.get("mine", []).filter((m) => m.id !== quizId);
  const saved = store.set("mine", [{ id: quizId, quiz: q }, ...mine].slice(0, 30));
  menu(saved ? "" : L("This browser won't save it. Keep a copy with “Save as a file”.", "Este navegador no lo guarda. Guarda una copia con «Guardar como archivo»."));
}
async function openReady(id, way) {
  if (id === "review-360") id = "team-survey";   // no longer offered; old links open the survey
  const known = [...READY, ...MORE].find((r) => r[0] === id);
  if (!known) return home();
  try {
    const r = await fetch(`${ROOT}downloads/${id}${MORE.includes(known) ? "" : ES ? "-es" : "-en"}.json`); if (!r.ok) throw 0;
    quiz = fromFile(await r.json()); quizId = id; setUrl(id);
    way && WAYS[way] ? start(way) : menu();
  } catch { home(L("Couldn't open it. Check your connection and try again.", "No se pudo abrir. Revisa tu conexión y vuelve a intentar.")); }
}
const start = (way) => ({ practise: () => practise(), play: teams, ask: askStart, print: printing })[way]();

// ── One quiz: what do you want to do with it? ────────────────────────────────
function menu(message) {
  const survey = isSurvey(quiz), best = survey ? ["ask", "print"] : ["play", "practise", "ask", "print"];
  const note = h("p", { class: "hint", "aria-live": "polite" });
  const copy = async (text) => { try { await navigator.clipboard.writeText(text); return true; } catch { return false; } };
  const mine = quizId.startsWith("m-");
  show(back(() => home()), title(quiz.title), quiz.description && h("p", { class: "lead" }, quiz.description), message && h("p", { class: "warn", role: "alert" }, message),
    h("p", { class: "hint" }, count(quiz.q.length), quiz.left ? ` · ${quiz.left} ${L("with sound, pictures or files need the full QuizBuilder", "con sonido, imágenes o archivos necesitan el QuizBuilder completo")}` : ""),
    h("div", { class: "row" }, btn(L("Change names and questions", "Cambiar nombres y preguntas"), edit, "o")),
    h("div", { class: "ways" }, best.map((w) => h("button", { type: "button", class: "way " + w, onclick: () => start(w) }, h("b", {}, WAYS[w][0]), h("span", {}, WAYS[w][1])))),
    h("section", {}, h("h2", {}, L("Send it to somebody", "Envíaselo a alguien")),
      h("p", { class: "hint" }, survey ? L("The link carries the questions. What each person answers stays on their own device, so use it to share the form, not to collect answers.", "El enlace lleva las preguntas. Lo que cada persona contesta se queda en su dispositivo: sirve para compartir el formulario, no para reunir respuestas.")
        : L("The link carries the questions and the answers, so it's good for practising and playing, not for an exam.", "El enlace lleva las preguntas y las respuestas: sirve para practicar y jugar, no para un examen.")),
      h("div", { class: "row" }, btn(L("Copy the link", "Copiar el enlace"), async () => {
        let url;
        try { url = mine || quizId.startsWith("s-") ? location.origin + location.pathname + "#z=" + await pack(quiz) : location.origin + location.pathname + "?q=" + quizId; }
        catch { note.textContent = L("This browser is too old to make the link.", "Este navegador es muy antiguo para crear el enlace."); return; }
        const ok = await copy(url);
        note.textContent = !ok ? "" : url.length > 7000 ? L("Copied. It's a long link: some messaging apps may cut it. Saving a file is safer.", "Copiado. Es un enlace largo y algunas apps de mensajes podrían cortarlo. Es más seguro guardar un archivo.") : L("Copied. Paste it in a message.", "Copiado. Pégalo en un mensaje.");
        if (!ok) note.append(h("input", { type: "text", readonly: true, value: url, onfocus: (e) => e.target.select() }));
      }), btn(L("Save as a file", "Guardar como archivo"), () => save(JSON.stringify(toFile(quiz), null, 1), fileName(quiz.title) + ".json", "application/json"), "o"),
        mine && btn(L("Delete it from this browser", "Borrarlo de este navegador"), () => { if (!confirm(L("Delete this quiz and its answers from this browser?", "¿Borrar este cuestionario y sus respuestas de este navegador?"))) return; store.set("mine", store.get("mine", []).filter((m) => m.id !== quizId)); store.del("a:" + quizId); home(); }, "o")), note),
    more(survey ? L("Everybody answers on their own phone and the results come together in one place", "Cada quien contesta en su teléfono y los resultados se juntan en un solo lugar") : L("Every phone becomes a buzzer, or everybody takes the test on their own and you get the grades by name", "Cada teléfono es un botón, o cada quien da la prueba por su cuenta y tú recibes las notas por nombre")));
}
const more = (what) => h("aside", { class: "more" }, h("b", {}, L("With QuizBuilder on your computer", "Con QuizBuilder en tu computadora")), h("p", {}, what + ". ", L("Also free. This same quiz opens there with “Save as a file”.", "También es gratis. Este mismo cuestionario se abre allí con «Guardar como archivo».")), h("a", { href: full() }, L("How to install it →", "Cómo instalarlo →")));
const fileName = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^\w]+/g, "-").replace(/^-|-$/g, "").toLowerCase().slice(0, 60) || "quiz";
function save(text, name, type) { const u = URL.createObjectURL(new Blob([text], { type })); h("a", { href: u, download: name }).click(); setTimeout(() => URL.revokeObjectURL(u), 5000); }

// ── Changing a quiz: the names in an example, the wording, which answer is right ─────────────────
function edit() {
  const q = structuredClone(quiz); q.left = 0;
  const list = h("div", {}), err = h("p", { class: "bad", role: "alert" });
  const name = h("input", { type: "text", maxlength: "160", value: q.title, "aria-label": L("Title", "Título"), oninput: () => { q.title = name.value; } });
  const about = h("textarea", { rows: 2, maxlength: "600", "aria-label": L("Description", "Descripción"), placeholder: L("A line to explain it (optional)", "Una línea para explicarlo (opcional)"), oninput: () => { q.description = about.value; } }); about.value = q.description || "";
  const draw = (focus) => {
    list.replaceChildren(...q.q.map((x, i) => {
      const prompt = h("textarea", { rows: 2, maxlength: "2000", "aria-label": `${L("Question", "Pregunta")} ${i + 1}`, oninput: () => { x.prompt = prompt.value; } }); prompt.value = x.prompt;
      const many = x.type === "multiple_select", mark = x.type === "multiple_choice" || many || x.type === "true_false";
      return h("fieldset", { class: "ed" }, h("legend", {}, String(i + 1)), prompt,
        x.options.map((o, k) => h("div", { class: "eo" }, mark && h("input", { type: many ? "checkbox" : "radio", name: "r" + i, checked: x.right.includes(k), "aria-label": `${L("This is the right answer: ", "Esta es la correcta: ")}${letter(k)}`, onchange: (e) => { x.right = many ? (e.target.checked ? [...x.right, k].sort() : x.right.filter((z) => z !== k)) : [k]; } }),
          x.type === "true_false" ? h("span", {}, o) : h("input", { type: "text", maxlength: "500", value: o, "aria-label": `${L("Answer", "Respuesta")} ${letter(k)}`, oninput: (e) => { x.options[k] = e.target.value; } }))),
        x.type === "short_text" && h("input", { type: "text", value: x.text?.[0] || "", "aria-label": L("Right answer", "Respuesta correcta"), oninput: (e) => { x.text = [e.target.value]; } }),
        x.type === "scale" && h("label", { class: "sel" }, L("Adds up to: ", "Suma en: "), h("input", { type: "text", maxlength: "80", value: x.area || "", oninput: (e) => { x.area = e.target.value; } })),
        h("button", { type: "button", class: "back", onclick: () => { q.q.splice(i, 1); draw(); } }, L("Remove this question", "Quitar esta pregunta")));
    }));
    if (focus) { list.lastChild.scrollIntoView({ block: "center" }); list.lastChild.querySelector("textarea").focus({ preventScroll: true }); }
  };
  const like = (type) => {
    const last = [...q.q].reverse().find((x) => x.type === type), part = q.q[q.q.length - 1]?.part || "";
    if (type === "scale") return { type, prompt: "", options: [...last.options], values: lowestFirst(last.values), area: last.area, right: [], why: "", part };
    return { type, prompt: "", options: type === "multiple_choice" ? ["", "", "", ""] : [], right: [], why: "", part };
  };
  const add = (type, t) => btn(t, () => { q.q.push(like(type)); draw(true); }, "o");
  draw();
  show(back(menuBack), title(L("Change it to yours", "Cámbialo a tu gusto")), name, about, list,
    h("div", { class: "row" }, quiz.q.some((x) => x.type === "scale") && add("scale", L("Add another like these", "Agregar otra como estas")), quiz.q.some(gradable) && add("multiple_choice", L("Add a question", "Agregar una pregunta")), add("long_text", L("Add an open question", "Agregar una pregunta abierta"))),
    err, h("div", { class: "row stick" }, btn(L("Save", "Guardar"), () => {
      q.q = q.q.map((x) => { const keepAt = x.options.map((o, k) => (o.trim() ? k : -1)).filter((k) => k >= 0); return { ...x, prompt: x.prompt.trim(), options: keepAt.map((k) => x.options[k].trim()), values: x.values && keepAt.map((k) => x.values[k]), right: x.right.map((k) => keepAt.indexOf(k)).filter((k) => k >= 0) }; }).filter((x) => x.prompt);
      const bad = q.q.findIndex((x) => ["multiple_choice", "multiple_select", "scale"].includes(x.type) && x.options.length < 2);
      if (!q.q.length || bad >= 0) { err.textContent = bad >= 0 ? `“${q.q[bad].prompt}”: ${L("write at least two answers.", "escribe al menos dos respuestas.")}` : L("Write at least one question.", "Escribe al menos una pregunta."); if (bad >= 0) draw(); return; }
      q.title = q.title.trim() || L("My questions", "Mis preguntas");
      const old = quizId; keep(q).then(() => { if (old.startsWith("m-") && old !== quizId && !store.get("a:" + old, []).length) store.set("mine", store.get("mine", []).filter((m) => m.id !== old)); });
    }), btn(L("Cancel", "Cancelar"), menuBack, "o")));
}

// ── Answering one question (practising and asking share it) ─────────────────
function field(q, onchange) {
  if (q.type === "short_text") return h("input", { type: "text", autocomplete: "off", maxlength: "300", "aria-label": L("Your answer", "Tu respuesta"), oninput: (e) => onchange(e.target.value) });
  if (q.type === "long_text") return h("textarea", { rows: 3, maxlength: "4000", "aria-label": L("Your answer", "Tu respuesta"), oninput: (e) => onchange(e.target.value) });
  const many = q.type === "multiple_select", n = "q" + Math.random();
  const box = h("div", { class: "opts" + (q.type === "scale" ? " scale" : ""), role: many ? "group" : "radiogroup" }, q.options.map((o, i) => h("label", {}, h("input", { type: many ? "checkbox" : "radio", name: n, value: String(i), onchange: () => onchange([...box.querySelectorAll("input:checked")].map((x) => Number(x.value))) }), h("span", {}, o))));
  return box;
}
const isRight = (q, a) => (q.text?.length ? q.text.some((t) => plain(t) === plain(a || "")) : same(a || [], q.right));
const rightText = (q) => (q.text?.length ? q.text[0] : q.right.map((i) => q.options[i]).join(", "));

function practise(list) {
  const all = (list || shuffle(quiz.q.filter(gradable))); const missed = []; let i = 0;
  const step = () => {
    if (i >= all.length) {
      const ok = all.length - missed.length;
      return show(back(menuBack), title(`${ok} ${L("of", "de")} ${all.length}`), h("p", { class: "lead" }, !missed.length ? L("All of them. Well done.", "Todas. ¡Muy bien!") : L("The ones you missed are the ones worth repeating.", "Las que fallaste son las que vale la pena repetir.")),
        h("div", { class: "row" }, missed.length > 0 && btn(L("Practise the ones I missed", "Practicar las que fallé"), () => practise(shuffle(missed))), btn(L("Start again", "Empezar de nuevo"), () => practise(), missed.length ? "o" : "")),
        missed.length > 0 && h("section", {}, missed.map((q) => h("p", { class: "line" }, q.prompt, h("i", {}, " ✓ " + rightText(q))))), more(L("Practise offline on an Android phone, with sound and pictures", "Practica sin internet en un teléfono Android, con sonido e imágenes")));
    }
    const q = all[i]; let a = null, done = false;
    const said = h("div", { "aria-live": "polite" });
    const f = field(q, (v) => { a = v; go.disabled = !v.length; if (q.type !== "multiple_select" && q.type !== "short_text") check(); });
    const check = () => {
      if (done) return; done = true;
      const ok = isRight(q, a); if (!ok) missed.push(q);
      f.querySelectorAll?.("label").forEach((l, k) => { l.firstChild.disabled = true; if (q.right.includes(k)) l.classList.add("yes"); else if (a?.includes?.(k)) l.classList.add("no"); });
      if (f.tagName === "INPUT") f.disabled = true;
      said.replaceChildren(h("p", { class: ok ? "good" : "bad" }, ok ? L("Right", "Correcto") : L("Not this time. ", "Esta vez no. ") + (q.right.length || q.text ? L("It was: ", "Era: ") + rightText(q) : "")), q.why ? h("p", { class: "why" }, q.why) : "");
      go.textContent = i + 1 < all.length ? L("Next", "Siguiente") : L("See how it went", "Ver cómo te fue"); go.disabled = false; go.focus();
    };
    const go = btn(L("Check", "Comprobar"), () => { if (!done) check(); else { i++; step(); } }); go.disabled = true;
    if (f.tagName === "INPUT") f.addEventListener("keydown", (e) => { if (e.key === "Enter" && a?.trim()) { e.preventDefault(); check(); } });
    show(back(menuBack), h("div", { class: "bar" }, h("i", { style: `width:${(i / all.length) * 100}%` })), h("p", { class: "hint" }, `${i + 1} / ${all.length}`, q.part ? " · " + q.part : ""), h("h1", { class: "ask", tabindex: "-1" }, q.prompt), q.type === "multiple_select" && h("p", { class: "hint" }, L("More than one may be right.", "Puede haber más de una correcta.")), f, said, h("div", { class: "row" }, go));
  };
  step();
}
const menuBack = () => menu();

// ── In teams, on a big screen ────────────────────────────────────────────────
function teams() {
  const before = store.get("teams", { names: [L("Team 1", "Equipo 1"), L("Team 2", "Equipo 2")], secs: 20 });
  const box = h("div", { class: "teams" });
  const add = (v = "") => box.append(h("input", { type: "text", maxlength: "24", value: v, "aria-label": L("Team name", "Nombre del equipo"), placeholder: L("Team name", "Nombre del equipo") }));
  before.names.forEach((n) => add(n));
  const secs = h("select", { "aria-label": L("Time for each question", "Tiempo por pregunta") }, [[0, L("No clock", "Sin reloj")], [10, "10 s"], [20, "20 s"], [30, "30 s"], [60, "60 s"]].map(([v, t]) => h("option", { value: String(v), selected: v === before.secs }, t)));
  const usable = quiz.q.filter(playable);
  show(back(menuBack), title(L("Who is playing?", "¿Quiénes juegan?")), h("p", { class: "lead" }, L("Connect this device to the TV or projector. Each team says its answer or writes it on paper; you show the right one and tap who got it.", "Conecta este dispositivo a la tele o al proyector. Cada equipo dice su respuesta o la escribe en papel; tú muestras la correcta y tocas a quienes acertaron.")),
    box, h("div", { class: "row" }, btn(L("Add a team", "Agregar un equipo"), () => { if (box.children.length < 8) { add(); box.lastChild.focus(); } }, "o"), h("label", { class: "sel" }, L("Time: ", "Tiempo: "), secs)),
    h("div", { class: "row" }, btn(L("Start", "Empezar"), () => {
      const names = [...box.children].map((x) => x.value.trim()).filter(Boolean); if (!names.length) names.push(L("Everybody", "Todos"));
      store.set("teams", { names, secs: Number(secs.value) });
      document.documentElement.requestFullscreen?.().catch(() => {});
      game(usable, names.map((n) => ({ n, p: 0 })), Number(secs.value));
    })), more(L("Every phone becomes a buzzer, with points for being fast", "Cada teléfono es un botón, con puntos por ser rápido")));
}
function game(qs, ts, secs) {
  let i = 0;
  const leave = () => { document.exitFullscreen?.().catch(() => {}); };
  const stageShow = (...k) => { show(...k); document.body.classList.add("stage"); };
  const board = (last) => {
    const o = [...ts].sort((a, b) => b.p - a.p), top = o[0].p;
    return h("ol", { class: "board" }, o.map((t) => h("li", { class: last && t.p === top && top > 0 ? "first" : "" }, h("span", {}, t.n), h("b", {}, String(t.p)))));
  };
  const step = () => {
    if (i >= qs.length) {
      const top = Math.max(...ts.map((t) => t.p)), won = ts.filter((t) => t.p === top).map((t) => t.n);
      stageShow(h("div", { class: "end" }, title(!top ? L("Nobody this time!", "¡Nadie esta vez!") : won.length > 1 ? L("A tie: ", "Empate: ") + won.join(L(" and ", " y ")) : `${L("The winner: ", "Gana: ")}${won[0]}`), board(true), h("div", { class: "row mid" }, btn(L("Finish", "Terminar"), () => { leave(); menu(); }))));
      return;
    }
    const q = qs[i]; let open = false, left = secs, timer;
    const got = new Set();
    const clock = secs ? h("div", { class: "clock", role: "timer" }, String(secs)) : null;
    const opts = q.options.length ? h("div", { class: "big n" + q.options.length }, q.options.map((o, k) => h("div", { class: "c" + (k % 4) }, h("b", {}, letter(k)), h("span", {}, o)))) : h("div", { class: "big text" });
    const row = h("div", { class: "who" }, ts.map((t) => { const b = h("button", { type: "button", "aria-pressed": "false", onclick: () => { if (!open) return; got.has(t) ? (got.delete(t), t.p--) : (got.add(t), t.p++); b.setAttribute("aria-pressed", String(got.has(t))); b.lastChild.textContent = t.p; } }, h("span", {}, t.n), h("b", {}, String(t.p))); return b; }));
    const say = h("p", { class: "say", "aria-live": "polite" });
    const reveal = () => {
      open = true; clearInterval(timer); clock && (clock.hidden = true); row.classList.add("on");
      if (q.options.length) [...opts.children].forEach((c, k) => c.classList.add(q.right.includes(k) ? "yes" : "dim")); else opts.replaceChildren(h("div", { class: "yes" }, h("span", {}, rightText(q))));
      say.textContent = (q.why ? q.why + " " : "") + L("Who got it? Tap them.", "¿Quiénes acertaron? Tócalos.");
      go.textContent = i + 1 < qs.length ? L("Next", "Siguiente") : L("Result", "Resultado");
    };
    const go = btn(L("Show the answer", "Mostrar la respuesta"), () => { if (!open) reveal(); else { i++; step(); } });
    stageShow(h("div", { class: "head" }, h("span", {}, `${i + 1} / ${qs.length}`, q.part ? " · " + q.part : ""), clock, h("button", { type: "button", class: "x", onclick: () => { if (confirm(L("Leave the game?", "¿Salir del juego?"))) { leave(); menu(); } } }, L("Leave", "Salir"))),
      h("h1", { tabindex: "-1" }, q.prompt), opts, say, row, h("div", { class: "row mid" }, go));
    if (secs) timer = setInterval(() => { left--; clock.textContent = left; clock.classList.toggle("low", left <= 5); if (left <= 0) { clearInterval(timer); clock.textContent = "0"; say.textContent = L("Time's up", "Se acabó el tiempo"); } }, 1000);
    const key = (e) => { if ((e.key === "ArrowRight" || e.key === "PageDown") && !e.repeat) { e.preventDefault(); go.click(); } };
    addEventListener("keydown", key);
    stop = () => { clearInterval(timer); removeEventListener("keydown", key); };
  };
  step();
}

// ── Letting people answer on this device ─────────────────────────────────────
const answers = () => store.get("a:" + quizId, []);
function askStart() {
  const n = answers().length, survey = isSurvey(quiz);
  const names = h("input", { type: "checkbox", checked: !survey });
  show(back(menuBack), title(quiz.title), h("p", { class: "lead" }, L("Hand over this device. When someone finishes, they pass it to the next person.", "Entrega este dispositivo. Cuando alguien termina, se lo pasa a la siguiente persona.")),
    h("label", { class: "tick" }, names, h("span", {}, L("Ask for a name", "Pedir el nombre"))),
    h("div", { class: "row" }, btn(L("Start", "Empezar"), () => form(names.checked)), n > 0 && btn(`${L("See the results", "Ver los resultados")} (${n})`, results, "o")),
    h("p", { class: "hint" }, L("Answers are kept only in this browser, and whoever uses it can open them. Download them and delete them here when you finish.", "Las respuestas se guardan solo en este navegador, y quien lo use puede abrirlas. Descárgalas y bórralas de aquí cuando termines.")),
    more(L("Everybody answers on their own phone, by link or with a code", "Cada quien contesta en su teléfono, con un enlace o un código")));
}
function form(askName) {
  const a = quiz.q.map(() => null), err = h("p", { class: "bad", role: "alert" });
  const name = askName ? h("input", { type: "text", maxlength: "80", autocomplete: "off", "aria-label": L("Your name", "Tu nombre"), placeholder: L("Your name", "Tu nombre") }) : null;
  const items = quiz.q.map((q, i) => h("fieldset", {}, h("legend", {}, `${i + 1}. ${q.prompt}`), field(q, (v) => { a[i] = v; })));
  show(title(quiz.title), quiz.description && h("p", { class: "lead" }, quiz.description), name, items, err, h("div", { class: "row" }, btn(L("I'm done", "Terminé"), (e) => {
    const b = e.target, empty = quiz.q.map((q, i) => (q.type !== "long_text" && !a[i]?.length ? i + 1 : 0)).filter(Boolean);
    if (empty.length && !b.dataset.sure) { err.textContent = L("Not answered: ", "Sin contestar: ") + empty.join(", ") + L(". Press again to finish anyway.", ". Presiona otra vez para terminar de todas formas."); b.dataset.sure = "1"; return; }
    if (!store.set("a:" + quizId, [...answers(), { name: name?.value.trim() || "", at: new Date().toISOString(), a }])) { err.textContent = L("This browser couldn't save the answers. Private windows sometimes block it.", "Este navegador no pudo guardar las respuestas. A veces las ventanas privadas lo impiden."); return; }
    show(h("div", { class: "end" }, title(L("Thank you!", "¡Gracias!")), h("p", { class: "lead" }, L("Your answers are saved. Pass the device on.", "Tus respuestas quedaron guardadas. Pasa el dispositivo.")), h("div", { class: "row mid" }, btn(L("Next person", "Siguiente persona"), () => form(askName)), btn(L("Everybody has answered", "Ya contestaron todos"), askStart, "o"))));
  })));
}
/** Each area: every person's total, and their average by question when all its questions have the same range. */
function areasOf(list) {
  const m = new Map();
  quiz.q.forEach((q, i) => {
    const nums = (q.type === "scale" ? q.values : []).filter((x) => x !== null); if (!nums.length) return;
    const lo = Math.min(...nums), hi = Math.max(...nums), v = m.get(q.area) || { lo: 0, hi: 0, one: [lo, hi], people: list.map(() => 0), n: list.map(() => 0), full: list.map(() => true) };
    v.lo += lo; v.hi += hi; if (v.one && (v.one[0] !== lo || v.one[1] !== hi)) v.one = null;
    list.forEach((p, k) => { const x = p.a[i]?.length ? q.values[p.a[i][0]] : null; if (x === null) v.full[k] = false; else { v.people[k] += x; v.n[k]++; } });
    m.set(q.area, v);
  });
  return m;
}
/** The average of an area among everybody: [value, lowest, highest], or null when nobody counts. */
function areaMean(v) {
  const each = v.people.map((x, k) => (v.one ? (v.n[k] ? x / v.n[k] : null) : v.full[k] ? x : null)).filter((x) => x !== null);
  return each.length ? [each.reduce((s, x) => s + x, 0) / each.length, ...(v.one || [v.lo, v.hi])] : null;
}
function results() {
  const list = answers(), graded = quiz.q.map((q, i) => (gradable(q) ? i : -1)).filter((i) => i >= 0), areas = areasOf(list);
  const score = (p) => graded.filter((i) => isRight(quiz.q[i], p.a[i])).length;
  const bar = (label, part, right, cls = "") => h("div", { class: "res " + cls }, h("span", {}, label), h("div", {}, h("i", { style: `width:${Math.max(0, Math.min(100, part * 100))}%` })), h("b", {}, right));
  const say = (q, a) => (!a?.length ? "" : Array.isArray(a) ? a.map((i) => q.options[i]).join("; ") : a);
  const cell = (s) => { s = String(s); if (/^[=+\-@\t]/.test(s) && !/^-?\d+(\.\d+)?$/.test(s)) s = "'" + s; return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; };
  const csv = () => "\uFEFF" + [[L("Name", "Nombre"), L("Date", "Fecha"), ...(graded.length ? [L("Right", "Aciertos")] : []), ...[...areas.keys()].map((k) => k || L("Total", "Total")), ...quiz.q.map((q) => q.prompt)], ...list.map((p, k) => [p.name, p.at, ...(graded.length ? [score(p)] : []), ...[...areas.values()].map((v) => (v.full[k] ? v.people[k] : "")), ...quiz.q.map((q, i) => say(q, p.a[i]))])].map((r) => r.map(cell).join(",")).join("\r\n");
  show(back(askStart), title(L("Results", "Resultados")), h("p", { class: "lead" }, list.length === 1 ? L("1 person answered", "Contestó 1 persona") : `${list.length} ${L("people answered", "personas contestaron")}`),
    areas.size > 0 && h("section", {}, h("h2", {}, L("By area", "Por área")), [...areas].map(([k, v]) => { const x = areaMean(v); return x ? bar(k || "Total", (x[0] - x[1]) / (x[2] - x[1] || 1), `${x[0].toFixed(1)} / ${x[2]}`) : bar(k || "Total", 0, "–"); }), h("p", { class: "hint" }, [...areas.values()].every((v) => v.one) ? L("The average of what each person answered.", "El promedio de lo que contestó cada persona.") : L("The average of what each person answered. Areas that mix kinds of answers show the total of whoever answered all of it.", "El promedio de lo que contestó cada persona. Las áreas que mezclan tipos de respuesta muestran el total de quienes contestaron todo."))),
    (graded.length > 0 || (areas.size > 0 && list.some((p) => p.name))) && h("section", {}, h("h2", {}, L("By person", "Por persona")), h("div", { class: "scroll" }, h("table", {}, h("thead", {}, h("tr", {}, h("th", {}, L("Name", "Nombre")), graded.length > 0 && h("th", {}, L("Right", "Aciertos")), [...areas.keys()].map((k) => h("th", {}, k || "Total")))), h("tbody", {}, list.map((p, k) => h("tr", {}, h("td", {}, p.name || `#${k + 1}`), graded.length > 0 && h("td", {}, `${score(p)} / ${graded.length}`), [...areas.values()].map((v) => h("td", {}, v.full[k] ? String(v.people[k]) : "–")))))))),
    h("section", {}, h("h2", {}, L("Question by question", "Pregunta por pregunta")), quiz.q.map((q, i) => { const g = list.map((p) => p.a[i]).filter((x) => x?.length); return h("div", { class: "one" }, h("h3", {}, q.prompt), q.options.length ? q.options.map((o, k) => { const n = g.filter((x) => x.includes(k)).length; return bar(o, g.length ? n / g.length : 0, String(n), q.right.includes(k) ? "ok" : ""); }) : g.length ? h("ul", {}, g.map((x) => h("li", {}, x))) : h("p", { class: "hint" }, L("Nobody wrote anything.", "Nadie escribió nada."))); })),
    h("div", { class: "row" }, btn(L("Download as a spreadsheet", "Descargar en hoja de cálculo"), () => save(csv(), fileName(quiz.title) + ".csv", "text/csv")), btn(L("Delete the answers", "Borrar las respuestas"), () => { if (confirm(L("Delete all these answers from this browser?", "¿Borrar todas estas respuestas de este navegador?"))) { store.del("a:" + quizId); askStart(); } }, "o")));
}

// ── On paper ─────────────────────────────────────────────────────────────────
function printing() {
  const key = quiz.q.map((q, i) => (gradable(q) ? `${i + 1}. ${q.right.length && q.type !== "true_false" ? q.right.map(letter).join(", ") + ") " : ""}${rightText(q)}` : "")).filter(Boolean);
  const withKey = h("input", { type: "checkbox", checked: true, onchange: () => { sheet.classList.toggle("nokey", !withKey.checked); } });
  let part = "";
  const sheet = h("div", { class: "sheet" }, h("h2", {}, quiz.title), quiz.description && h("p", {}, quiz.description), h("p", { class: "name" }, L("Name: ", "Nombre: "), h("span", {})),
    quiz.q.map((q, i) => { const head = q.part && q.part !== part ? h("h3", {}, (part = q.part)) : null; return [head, h("div", { class: "pq" }, h("p", {}, h("b", {}, `${i + 1}. `), q.prompt), q.options.length ? h("div", { class: "po" + (q.options.every((o) => o.length < 22) ? " side" : "") }, q.options.map((o, k) => h("span", {}, q.type === "scale" || q.type === "true_false" ? "○ " : `${letter(k)}) `, o))) : h("div", { class: "lines" + (q.type === "long_text" ? " l3" : "") }))]; }),
    key.length > 0 && h("div", { class: "key" }, h("h2", {}, L("Answers", "Respuestas")), h("p", {}, quiz.title), h("div", {}, key.map((k) => h("p", {}, k)))));
  show(back(menuBack), title(L("On paper", "En papel")), h("div", { class: "row" }, btn(L("Print", "Imprimir"), () => print()), key.length > 0 && h("label", { class: "tick" }, withKey, h("span", {}, L("Add a page with the answers", "Agregar una página con las respuestas")))), sheet,
    more(L("Answer sheets that your phone reads from a photo", "Hojas de respuestas que tu teléfono lee en una foto")));
}

// ── Where to start ───────────────────────────────────────────────────────────
async function begin() {
  const p = new URLSearchParams(location.search);
  if (location.hash.startsWith("#z=")) {
    try { quiz = await unpack(location.hash.slice(3)); quizId = "s-" + await hashOf(quiz); const id = quizId; menu(); quizId = id; document.querySelector(".back").after(h("p", { class: "warn" }, L("Somebody shared these questions with you. QuizBuilder didn't write them.", "Alguien compartió estas preguntas contigo. No las escribió QuizBuilder."))); }
    catch { home(L("That link is incomplete. Ask for it again, or for the file.", "Ese enlace está incompleto. Pídelo otra vez, o pide el archivo.")); }
  } else if (p.get("q")) openReady(p.get("q"), p.get("as"));
  else { home(); if (location.hash === "#own") document.getElementById("own").scrollIntoView(); }
}
addEventListener("hashchange", () => { if (location.hash.startsWith("#z=")) begin(); });
begin();
export { fromFile, fromText, toFile, pack, unpack };
