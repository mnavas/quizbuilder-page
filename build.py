#!/usr/bin/env python3
"""Writes index.html (English) and es/index.html (Spanish). Edit the texts here, then: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent
REPO = "https://github.com/mnavas/quizbuilder"
MAIL = "mailto:warionv@gmail.com?subject="
DOCKER = "https://www.docker.com/products/docker-desktop/"

T = {
"en": dict(
  title="QuizBuilder: tests graded by your phone, without internet",
  desc="Free for teachers. Write or paste a test, give it on paper, on screens or as a live game, and get the grades. Runs on your own computer, without internet.",
  nav=[("#how", "How it works"), ("#install", "Install"), ("pages/examples.html", "Examples"), ("#app", "App"), ("#help", "Help"), ("#support", "Support"), ("https://mnavas.github.io/", "Developer")],
  other=("es/", "Español", "es"),
  h1="From a list of questions<br>to finished grades.<br><em>Without internet.</em>",
  lead="Give your test on paper and grade it with your phone. Or on screens, or as a live game. Free, on your own computer.",
  cta="Install it", cta2="See how it works",
  facts=["Free, for any number of students", "Names and grades stay on your computer", "English and Spanish"],
  how="A test on paper, start to finish",
  steps=[
    ("Write it, or paste it", "Copy a test you already have in Word or a PDF. Put an asterisk before each right answer and it becomes questions."),
    ("Print it", "One answer sheet per student, with their name on it. Up to four versions, with everything in a different order."),
    ("Photograph the sheets", "Point your phone at the code on your screen; there's no app to install. One photo per sheet, and the grade appears."),
    ("Done", "The grades are in your class's grade book, on your school's scale, ready to download as a spreadsheet."),
  ],
  honest="<b>It doesn't guess.</b> When a mark isn't clear, you see that piece of the photo and you decide. The reading happens on your own computer, not on a website.",
  cap_sheet="The answer sheet, as your phone sees it", cap_phone="Your phone, a moment later",
  ways="The same test, other ways",
  cards=[
    ("live", "Live, on the projector", "Students join with a PIN and answer on their phones, against the clock."),
    ("student", "On their own device", "With a link or a short code. If the connection drops, they carry on where they were. Essays wait for you to grade."),
  ],
  more="Also",
  list_=["Checkboxes, true or false, short answers with several spellings, essays, reading passages", "Pictures, recordings, video and formulas",
    "Time limits, opening hours, one code per student", "Random questions for each student", "Which questions most of the class got wrong",
    "Correct the answer key and grades already given are corrected too", "A backup of everything in one file"],
  not_="What to know first",
  nots=["One computer has to run it: the school's or yours. Phones and other computers use it over the same Wi-Fi.",
    "Answer sheets hold up to 100 questions with up to 5 options. Written answers are graded by you.",
    "Grading by photo is new. It was tested on printed pages and about 2,000 simulated answers. Check a few sheets by hand the first time, and <a href='" + MAIL + "QuizBuilder'>tell me how it went</a>."],
  install="Install it", install_sub="About half an hour the first time, most of it downloading.",
  win=[f"Install <a href='{DOCKER}'>Docker Desktop</a> and open it once.", f"<a class='btn' href='{REPO}/archive/refs/heads/main.zip'>Download for Windows</a>",
    "Right-click the file, choose <b>Extract All</b>, and put the folder where it can stay.",
    "Double-click <b>install.bat</b> and answer its questions. If Windows says it protected your PC, click <b>More info</b>, then <b>Run anyway</b>."],
  mac=[f"Install <a href='{DOCKER}'>Docker Desktop</a> and open it once.", "Open <b>Terminal</b> (⌘ Space, type its name), paste this and press Return:"],
  lin=["In a terminal (it offers to install Docker):"],
  copy="Copy", copied="Copied",
  after="Windows 10 or 11, Mac or Linux; 8 GB of memory is comfortable. Later, in the same folder: <code>quizbuilder start</code>, <code>stop</code>, <code>backup</code> and <code>update</code> (with <code>./</code> in front on Mac and Linux). <a href='{R}pages/install.html'>Step by step</a>.",
  app="To practise at home, offline", app_p="With the Android app, students scan a code, download the test with its sounds and pictures, and practise without internet.",
  app_b="Download the app (APK)", app_l="More about the app",
  help_="Would you like a hand?", help_p="QuizBuilder is free. If you'd rather not set it up yourself, write to me.",
  helps=[("Set it up", "I install it on your school's computer or server, with backups, and show you how it works.", "Setup"),
         ("Bring your tests", "Send me tests in Word, PDF, Google Forms or spreadsheets, and I load them with their answers checked.", "Migration"),
         ("Something it lacks", "Another kind of question, your school's logo, a connection to another system.", "Custom%20work")],
  write="Write to me",
  sup="Keep it free", sup_p="One person makes QuizBuilder in their spare time. If it saves you an evening of grading, you can help keep it going.",
  una="Scan it with your bank's app. Thank you!", close="Close",
  foot="Free and open source, under the GNU GPL v3.", docs="Teacher guide", issues="Report a problem", lic="License", code="Source code"),
"es": dict(
  title="QuizBuilder: pruebas que calificas con tu teléfono, sin internet",
  desc="Gratis para docentes. Escribe o pega una prueba, tómala en papel, en pantallas o como juego en vivo, y obtén las notas. Funciona en tu propia computadora, sin internet.",
  nav=[("#how", "Cómo funciona"), ("#install", "Instalar"), ("pages/examples.html", "Ejemplos"), ("#app", "App"), ("#help", "Ayuda"), ("#support", "Apoyar"), ("https://mnavas.github.io/", "Desarrollador")],
  other=("", "English", "en"),
  h1="De una lista de preguntas<br>a las notas terminadas.<br><em>Sin internet.</em>",
  lead="Toma tu prueba en papel y califícala con tu teléfono. O en pantallas, o como juego en vivo. Gratis, en tu propia computadora.",
  cta="Instalar", cta2="Ver cómo funciona",
  facts=["Gratis, para cualquier número de estudiantes", "Los nombres y notas se quedan en tu computadora", "En español e inglés"],
  how="Una prueba en papel, de principio a fin",
  steps=[
    ("Escríbela o pégala", "Copia una prueba que ya tienes en Word o PDF. Pon un asterisco antes de cada respuesta correcta y se convierte en preguntas."),
    ("Imprímela", "Una hoja de respuestas por estudiante, con su nombre. Hasta cuatro versiones, con todo en otro orden."),
    ("Fotografía las hojas", "Apunta tu teléfono al código de la pantalla; no hay que instalar ninguna app. Una foto por hoja, y aparece la nota."),
    ("Listo", "Las notas están en el registro de tu curso, en la escala de tu escuela, para descargarlas en una hoja de cálculo."),
  ],
  honest="<b>No adivina.</b> Si una marca no está clara, ves ese pedazo de la foto y decides tú. La lectura se hace en tu propia computadora, no en una página de internet.",
  cap_sheet="La hoja de respuestas, como la ve tu teléfono", cap_phone="Tu teléfono, un momento después",
  ways="La misma prueba, de otras maneras",
  cards=[
    ("live", "En vivo, en el proyector", "Los estudiantes entran con un PIN y responden en su teléfono, contra el reloj."),
    ("student", "En su propio dispositivo", "Con un enlace o un código corto. Si se cae la conexión, continúan donde estaban. Los ensayos te esperan para calificarlos."),
  ],
  more="Además",
  list_=["Casillas, verdadero o falso, respuestas cortas con varias formas de escribirlas, ensayos y lecturas", "Imágenes, grabaciones, video y fórmulas",
    "Límite de tiempo, horario de apertura, un código por estudiante", "Preguntas al azar para cada estudiante", "Qué preguntas falló casi toda la clase",
    "Si corriges una respuesta, se corrigen también las notas ya puestas", "Un respaldo de todo en un solo archivo"],
  not_="Lo que conviene saber antes",
  nots=["Una computadora tiene que hacerlo funcionar: la de la escuela o la tuya. Los teléfonos y las otras computadoras lo usan por la misma red Wi-Fi.",
    "Las hojas de respuestas admiten hasta 100 preguntas con hasta 5 opciones. Las respuestas escritas las calificas tú.",
    "Calificar con fotos es nuevo. Se probó con páginas impresas y unas 2.000 respuestas simuladas. La primera vez revisa algunas hojas a mano y <a href='" + MAIL + "QuizBuilder'>cuéntame cómo te fue</a>."],
  install="Instálalo", install_sub="Cerca de media hora la primera vez, casi todo en descargas.",
  win=[f"Instala <a href='{DOCKER}'>Docker Desktop</a> y ábrelo una vez.", f"<a class='btn' href='{REPO}/archive/refs/heads/main.zip'>Descargar para Windows</a>",
    "Haz clic derecho en el archivo, elige <b>Extraer todo</b> y pon la carpeta donde se pueda quedar.",
    "Haz doble clic en <b>install.bat</b> y responde sus preguntas. Si Windows dice que protegió tu PC, elige <b>Más información</b> y luego <b>Ejecutar de todas formas</b>."],
  mac=[f"Instala <a href='{DOCKER}'>Docker Desktop</a> y ábrelo una vez.", "Abre <b>Terminal</b> (⌘ Espacio, escribe su nombre), pega esto y presiona Retorno:"],
  lin=["En una terminal (te ofrece instalar Docker):"],
  copy="Copiar", copied="Copiado",
  after="Windows 10 u 11, Mac o Linux; con 8 GB de memoria va bien. Después, en la misma carpeta: <code>quizbuilder start</code>, <code>stop</code>, <code>backup</code> y <code>update</code> (con <code>./</code> delante en Mac y Linux). El instalador hace sus preguntas en inglés: tu correo y una contraseña. <a href='{R}pages/install.html'>Paso a paso (en inglés)</a>.",
  app="Para practicar en casa, sin internet", app_p="Con la app de Android, los estudiantes escanean un código, descargan la prueba con sus sonidos e imágenes y practican sin internet. La app está en inglés.",
  app_b="Descargar la app (APK)", app_l="Más sobre la app (en inglés)",
  help_="¿Quieres una mano?", help_p="QuizBuilder es gratis. Si prefieres no instalarlo por tu cuenta, escríbeme.",
  helps=[("Instalarlo", "Lo instalo en la computadora o el servidor de tu escuela, con respaldos, y te enseño a usarlo.", "Instalar"),
         ("Traer tus pruebas", "Envíame pruebas en Word, PDF, Google Forms u hojas de cálculo y las cargo con sus respuestas revisadas.", "Mis%20pruebas"),
         ("Algo que le falta", "Otro tipo de pregunta, el logo de tu escuela, una conexión con otro sistema.", "A%20medida")],
  write="Escríbeme",
  sup="Para que siga siendo gratis", sup_p="Una sola persona hace QuizBuilder en su tiempo libre. Si te ahorra una noche de calificar, puedes ayudar a que continúe.",
  una="Escanea el QR con la app de tu banco. ¡Muchas gracias!", close="Cerrar",
  foot="Gratis y de código abierto, bajo la GNU GPL v3.", docs="Guía del docente (en inglés)", issues="Reportar un problema", lic="Licencia", code="Código fuente"),
}

CSS = """
:root{--ink:#17130f;--ink2:#5d544b;--honey:#f59400;--deep:#b45309;--paper:#fbf9f5;--line:#e9e3d9;--teal:#0d8f8e}
*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth;scroll-padding-top:76px}
body{font:17px/1.6 Inter,system-ui,sans-serif;color:var(--ink);background:var(--paper)}
h1,h2,h3{font-family:'Bricolage Grotesque',Inter,sans-serif;line-height:1.12;letter-spacing:-.02em}
h2{font-size:clamp(1.7rem,4vw,2.5rem);margin-bottom:.6em}h3{font-size:1.25rem;margin-bottom:.3em}
a{color:var(--deep)}img{max-width:100%;display:block}
.w{max-width:1120px;margin:0 auto;padding:0 22px}section{padding:clamp(56px,8vw,96px) 0}
header{position:sticky;top:0;z-index:9;background:rgb(251 249 245/.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header .w{display:flex;align-items:center;gap:22px;min-height:62px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;font:700 1.2rem 'Bricolage Grotesque',Inter;text-decoration:none;color:var(--ink);margin-right:auto}.brand img{width:32px;border-radius:8px}.brand b{color:var(--deep)}
nav{display:flex;gap:20px;flex-wrap:wrap}nav a{color:var(--ink2);text-decoration:none;font-size:.95rem;padding:6px 0}nav a:hover{color:var(--ink)}
.lang{border:1px solid var(--line);background:#fff;border-radius:9px;padding:5px 12px!important;font-weight:600}
.btn{display:inline-block;background:var(--deep);color:#fff;font-weight:700;text-decoration:none;padding:.75em 1.4em;border-radius:12px;border:0;font-size:1rem;cursor:pointer}.btn:hover{filter:brightness(1.1)}
.btn.o{background:#fff;color:var(--ink);border:1px solid var(--line)}
.hero{background:#17130f radial-gradient(900px 420px at 85% 0,rgb(245 148 0/.32),transparent 70%);color:#fff;padding:clamp(48px,7vw,88px) 0}
.hero .w{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
.hero h1{font-size:clamp(2.2rem,5.4vw,3.9rem)}.hero em{font-style:normal;color:#ffb638}.hero p{font-size:1.2rem;color:#d9d2c8;margin:1.2em 0 1.6em;max-width:34em}
.row{display:flex;gap:12px;flex-wrap:wrap}.hero .btn{background:var(--honey);color:var(--ink)}.hero .btn.o{background:none;color:#fff;border-color:rgb(255 255 255/.3)}
.facts{list-style:none;padding:0;margin-top:28px;color:#b9b0a5;font-size:.95rem}.facts li::before{content:'✓ ';color:#ffb638}
.pair{position:relative;min-height:430px}.pair .s{border-radius:14px;width:88%;box-shadow:0 20px 50px rgb(0 0 0/.5)}.pair .p{position:absolute;right:0;top:70px;width:46%;border-radius:22px;border:6px solid #000;box-shadow:0 20px 50px rgb(0 0 0/.6)}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;list-style:none;padding:0;counter-reset:s}.steps li{counter-increment:s;border-top:3px solid var(--honey);padding-top:14px}.steps li::before{content:counter(s);font:700 1rem 'Bricolage Grotesque';color:var(--deep)}.steps p{color:var(--ink2)}
.shot{border:1px solid var(--line);border-radius:16px;box-shadow:0 12px 40px rgb(60 40 10/.1);margin-top:40px;width:100%}
.note{background:#fff;border:1px solid var(--line);border-left:4px solid var(--teal);border-radius:12px;padding:18px 22px;margin-top:28px;max-width:60em}
.two{display:grid;grid-template-columns:1.9fr 1fr;gap:26px}.two figure{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden}.two img{width:100%;height:340px;object-fit:cover;object-position:top}.two figcaption{padding:18px 22px}.two p{color:var(--ink2)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:48px;margin-top:56px}.cols ul{padding-left:1.1em}.cols li{margin-bottom:.55em}
.white{background:#fff;border-block:1px solid var(--line)}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:28px}.card{min-width:0;border:1px solid var(--line);border-radius:16px;padding:22px;background:var(--paper)}.card ol{padding-left:1.2em}.card li{margin-bottom:.7em}.card p{color:var(--ink2);margin-bottom:.9em}
.cmd{display:block;background:#17130f;border-radius:10px;padding:12px;margin-top:8px}.cmd code{display:block;color:#f3ead9;font:13px/1.6 'JetBrains Mono',monospace;white-space:pre-wrap;overflow-wrap:anywhere}.cmd button{margin-top:8px;min-height:34px;border:0;border-radius:8px;padding:4px 14px;font-weight:600;cursor:pointer}
code{font-family:'JetBrains Mono',monospace;font-size:.9em}.small{color:var(--ink2);font-size:.95rem;margin-top:20px;max-width:62em}
.dark{background:#17130f;color:#fff}.dark p{color:#d9d2c8;max-width:40em;margin-bottom:1.4em}.dark .btn{background:var(--honey);color:var(--ink)}.dark .btn.o{background:none;color:#fff;border-color:rgb(255 255 255/.3)}
footer{padding:36px 0;color:var(--ink2);font-size:.95rem}footer .w{display:flex;gap:18px;flex-wrap:wrap}footer span{margin-right:auto}
dialog{border:0;border-radius:18px;padding:26px;max-width:340px;text-align:center;margin:auto}dialog::backdrop{background:rgb(0 0 0/.6)}dialog img{margin:16px auto}
@media(max-width:860px){.hero .w,.two,.cols,.three{grid-template-columns:1fr}.steps{grid-template-columns:1fr 1fr}.pair{min-height:0;max-width:420px;padding-bottom:36%}header{position:static}header .w{padding-block:10px;gap:10px}nav{order:3;width:100%;gap:2px 16px}.two img{height:auto;max-height:420px}}
@media(max-width:520px){.steps{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

def page(l):
    t = T[l]; R = "" if l == "en" else "../"
    link = lambda h: h if h.startswith(("#", "http")) else R + h
    cmd = lambda c: f"<span class='cmd'><code>{c}</code><button type='button' data-ok='{t['copied']}'>{t['copy']}</button></span>"
    steps = lambda items, tail="": "<ol>" + "".join(f"<li>{x}{tail if i == len(items) - 1 else ''}</li>" for i, x in enumerate(items)) + "</ol>"
    img = lambda n, alt, cls="", lazy=True: f'<img src="{R}assets/{n}-{l}.jpg" alt="{alt}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>'
    base = "https://mnavas.github.io/quizbuilder-page/"
    return f"""<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="{base}assets/paper-{l}.jpg">
<link rel="alternate" hreflang="en" href="{base}"><link rel="alternate" hreflang="es" href="{base}es/">
<link rel="icon" type="image/png" href="{R}icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700;800&family=Inter:wght@400;600;700&family=JetBrains+Mono&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<!-- Written by build.py: edit the texts there -->
<header><div class="w"><a class="brand" href="{R or './'}{'es/' if l == 'es' else ''}"><img src="{R}icon.png" alt="">Quiz<b style="margin-left:-10px">Builder</b></a>
<nav>{''.join(f'<a href="{link(h)}">{x}</a>' for h, x in t['nav'])}</nav><a class="lang" lang="{t['other'][2]}" href="{R}{t['other'][0] or './'}" style="text-decoration:none">{t['other'][1]}</a></div></header>

<section class="hero"><div class="w"><div><h1>{t['h1']}</h1><p>{t['lead']}</p>
<div class="row"><a class="btn" href="#install">{t['cta']}</a><a class="btn o" href="#how">{t['cta2']}</a></div>
<ul class="facts">{''.join(f'<li>{x}</li>' for x in t['facts'])}</ul></div>
<div class="pair">{img('sheet', t['cap_sheet'], 's', False)}{img('phone', t['cap_phone'], 'p', False)}</div></div></section>

<section id="how"><i id="features"></i><div class="w"><h2>{t['how']}</h2>
<ol class="steps">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in t['steps'])}</ol>
<p class="note">{t['honest']}</p>{img('paper', t['how'], 'shot')}</div></section>

<section class="white"><div class="w"><h2>{t['ways']}</h2>
<div class="two">{''.join(f'<figure>{img(n, a)}<figcaption><h3>{a}</h3><p>{b}</p></figcaption></figure>' for n, a, b in t['cards'])}</div>
<div class="cols"><div><h3>{t['more']}</h3><ul>{''.join(f'<li>{x}</li>' for x in t['list_'])}</ul></div><div><h3>{t['not_']}</h3><ul>{''.join(f'<li>{x}</li>' for x in t['nots'])}</ul></div></div></div></section>

<section id="install"><i id="deploy"></i><div class="w"><h2>{t['install']}</h2><p>{t['install_sub']}</p>
<div class="three" style="--paper:#fff"><div class="card"><h3>Windows</h3>{steps(t['win'])}</div>
<div class="card"><h3>Mac</h3>{steps(t['mac'], cmd('curl -fsSL https://github.com/mnavas/quizbuilder/archive/main.tar.gz | tar xz &amp;&amp; cd quizbuilder-main &amp;&amp; ./quizbuilder install'))}</div>
<div class="card"><h3>Linux</h3>{steps(t['lin'], cmd('git clone https://github.com/mnavas/quizbuilder.git' + chr(10) + 'cd quizbuilder' + chr(10) + './quizbuilder install'))}</div></div>
<p class="small">{t['after'].replace('{R}', R)}</p></div></section>

<section class="dark" id="app"><div class="w"><h2>{t['app']}</h2><p>{t['app_p']}</p><div class="row"><a class="btn" href="{REPO}/releases/download/v1.0.0/QuizBuilder.apk">{t['app_b']}</a><a class="btn o" href="{R}pages/app.html">{t['app_l']}</a></div></div></section>

<section id="help"><i id="services"></i><div class="w"><h2>{t['help_']}</h2><p>{t['help_p']}</p>
<div class="three" style="--paper:#fff">{''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p><a href="{MAIL}QuizBuilder%20{s}">{t["write"]} →</a></div>' for a, b, s in t['helps'])}</div></div></section>

<section class="white" id="support"><div class="w"><h2>{t['sup']}</h2><p style="max-width:40em;margin-bottom:1.4em">{t['sup_p']}</p>
<div class="row"><a class="btn" href="https://github.com/sponsors/mnavas">GitHub Sponsors</a><a class="btn o" href="https://paypal.me/warionv">PayPal</a><button class="btn o" onclick="una.showModal()">De Una · Banco Pichincha</button></div></div></section>

<footer><div class="w"><span>{t['foot']}</span><a href="{REPO}">{t['code']}</a><a href="{REPO}/blob/main/docs/teacher-guide.md">{t['docs']}</a><a href="{REPO}/issues">{t['issues']}</a><a href="{R}LICENSE">{t['lic']}</a></div></footer>
<dialog id="una" onclick="if(event.target===this)this.close()"><h3>De Una · Banco Pichincha</h3><p>{t['una']}</p><img src="{R}assets/deuna-qr.png" alt="QR De Una" width="240"><button class="btn o" onclick="una.close()">{t['close']}</button></dialog>
<script>document.querySelectorAll('.cmd button').forEach(b=>b.onclick=()=>navigator.clipboard.writeText(b.previousElementSibling.textContent).then(()=>{{const x=b.textContent;b.textContent=b.dataset.ok;setTimeout(()=>b.textContent=x,1600)}}))</script>
</body>
</html>
"""

(HERE / "es").mkdir(exist_ok=True)
(HERE / "index.html").write_text(page("en"), encoding="utf-8")
(HERE / "es" / "index.html").write_text(page("es"), encoding="utf-8")
print("index.html and es/index.html written")
