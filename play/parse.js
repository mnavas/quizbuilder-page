// Compiled from quizbuilder/web/src/lib/parseQuestions.ts: change it there, not here.
/**
 * Questions pasted from a document. Teachers already have their tests written, like
 *
 *   1. ¿Cuál es la capital del Ecuador?          2. The sun is a star. (V)
 *   a) Guayaquil                                  3. Escribe un sinónimo de "feliz".
 *   *b) Quito                                     Respuesta: contento
 *   c) Cuenca
 *
 * The right answer is marked with * (before or after), or on a line of its own:
 * "Respuesta: B", "ANSWER: B" (Aiken, which Moodle exports). Nothing is guessed: a
 * question without a marked answer comes in without one, and the page says so.
 */
const NUMBER = /^\s*(?:\d{1,3}\s*[.)\-:]|(?:pregunta|question)\s*\d+\s*[.):\-]?)\s*(?=\S)/i;
const OPTION = /^\s*(\*?)\s*\(?([a-hA-H])\s*[.)\]\-]\s*(\*?)\s*(.+?)\s*$/;
const ANSWER = /^\s*(?:answers?|respuestas?|resp|r|clave|correctas?)\s*[:=]\s*(.+?)\s*$/i;
const TRUE = /^(v|verdadero|true|t|cierto)$/i, FALSE = /^(f|falso|false)$/i;
const TF_END = /\s*[([]\s*(v|f|verdadero|falso|true|false)\s*[)\]]\s*$/i;
const T_END = /\s*[([]\s*(T)\s*[)\]]\s*$/; // capital only: "at time (t)" is not an answer
export function parseQuestions(text) {
    const lines = text.replace(/\r/g, "").replace(/\u00a0/g, " ").split("\n");
    const numbered = lines.some((l) => NUMBER.test(l));
    const chunks = [];
    let cur = [], sawOption = false, blank = true;
    for (const line of lines) {
        if (!line.trim()) {
            blank = true;
            continue;
        }
        const isOption = OPTION.test(line), isAnswer = ANSWER.test(line);
        // A number starts a question. Without numbers, a gap does, or a new line after the answers.
        const starts = numbered ? NUMBER.test(line) : !isOption && !isAnswer && (blank || sawOption);
        if (starts && cur.length) {
            chunks.push(cur);
            cur = [];
            sawOption = false;
        }
        cur.push(line);
        if (isOption || isAnswer)
            sawOption = true;
        blank = false;
    }
    if (cur.length)
        chunks.push(cur);
    const out = [];
    for (const chunk of chunks) {
        const prompt = [], options = [], correct = new Set();
        let answer = "";
        for (const raw of chunk) {
            const line = prompt.length || options.length ? raw : raw.replace(NUMBER, "");
            const a = line.match(ANSWER);
            if (a) {
                answer = a[1];
                continue;
            }
            const o = line.match(OPTION);
            if (o && o[2].toLowerCase().charCodeAt(0) - 97 === options.length) {
                let body = o[4], star = !!(o[1] || o[3]);
                if (/\s*\*$/.test(body)) {
                    star = true;
                    body = body.replace(/\s*\*$/, "");
                }
                if (star)
                    correct.add(options.length);
                options.push(body);
            }
            else if (options.length)
                options[options.length - 1] += " " + line.trim();
            else
                prompt.push(line.trim());
        }
        let q = prompt.join(" ").trim();
        if (!q)
            continue;
        if (options.length >= 2) {
            const letters = answer.replace(/\b(y|and|e)\b/gi, ",").split(/[\s,;/]+/).filter(Boolean);
            if (letters.length && letters.every((l) => /^[a-h][.)]?$/i.test(l)))
                letters.forEach((l) => correct.add(l.toLowerCase().charCodeAt(0) - 97));
            else if (answer) {
                const i = options.findIndex((x) => x.toLowerCase() === answer.toLowerCase());
                if (i >= 0)
                    correct.add(i);
            }
            const right = Array.from(correct).filter((i) => i < options.length).sort((x, y) => x - y);
            if (options.length === 2 && right.length < 2 && TRUE.test(options[0]) && FALSE.test(options[1]))
                out.push({ type: "true_false", prompt: q, options: [], correct: [], answer: right.length ? (right[0] === 0 ? "true" : "false") : "", missing: !right.length });
            else
                out.push({ type: right.length > 1 ? "multiple_select" : "multiple_choice", prompt: q, options, correct: right, answer: "", missing: !right.length });
            continue;
        }
        const end = q.match(TF_END) || q.match(T_END);
        if (end) {
            answer = answer || end[1];
            q = q.slice(0, end.index).trim();
        }
        if (TRUE.test(answer) || FALSE.test(answer))
            out.push({ type: "true_false", prompt: q, options: [], correct: [], answer: TRUE.test(answer) ? "true" : "false", missing: false });
        else if (answer)
            out.push({ type: "short_text", prompt: q, options: [], correct: [], answer, missing: false });
        else
            out.push({ type: "long_text", prompt: q, options: [], correct: [], answer: "", missing: false });
    }
    return out;
}
const doc = (text) => ({ type: "doc", content: [{ type: "paragraph", content: [{ type: "text", text }] }] });
/** The shape POST /questions/bulk-import stores. */
export function toImport(q) {
    const id = (i) => String.fromCharCode(97 + i);
    const options = q.type === "true_false" ? [{ id: "true", content_json: doc("True") }, { id: "false", content_json: doc("False") }]
        : q.options.length ? q.options.map((o, i) => ({ id: id(i), content_json: doc(o) })) : null;
    const correct_answer = q.type === "true_false" ? q.answer || null
        : q.type === "multiple_select" ? q.correct.map(id)
            : q.type === "multiple_choice" ? (q.correct.length ? id(q.correct[0]) : null)
                : q.type === "short_text" ? { text: q.answer } : null;
    return { type: q.type, prompt_json: doc(q.prompt), options_json: options, correct_answer, points: 1, tags: [] };
}
