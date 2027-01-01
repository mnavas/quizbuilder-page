#!/usr/bin/env python3
"""Writes the whole website in English and Spanish: the front page (texts here), one page per use (texts in uses.py),
the browser version (play/app.js), the quizzes in quizzes.py and sitemap.xml. Then: python3 build.py"""
from pathlib import Path
import html, json, re
import quizzes
from uses import ORDER, U, W

HERE = Path(__file__).parent
REPO = "https://github.com/mnavas/quizbuilder"
MAIL = "mailto:warionv@gmail.com?subject="
DOCKER = "https://www.docker.com/products/docker-desktop/"

T = {
"en": dict(
  title="QuizBuilder: questions for anything. Practise, play, test, ask",
  desc="Study for an exam, test a seminar, train your team, run a survey, play trivia at home. On phones, on the big screen or on paper. Free, on your own computer.",
  h1="Questions<br>for anything.<br><em>Practise, play,<br>test, ask.</em>",
  lead="Study for an exam. Play trivia with your family. Test a class or a whole company. Ask people what they think. Write the questions once and use them on phones, on the big screen or on paper.",
  cta="Try it now, in your browser", cta2="Install the full version",
  facts=["Free, with no limit of people", "Answers stay on your own computer", "The installed version works without internet, on your own Wi-Fi", "English and Spanish"],
  uses_h="What will you use it for?", see="See how", go="Try it now",
  two_h="Two ways to use it", two_=[("In your browser, now", "Practise, play in teams on the TV, pass a tablet around, print, or send a quiz as a link. Nothing to install.", "Open it"), ("On your computer, for everybody's phone", "Every phone is a buzzer or an answer sheet. Results by name, groups, paper read from a photo, sound and pictures. Half an hour to set up.", "Install it")],
  uses=[
    ("Study for an exam", "University admission, GRE, SAT, a driving licence, a language. Build your own question bank, or have an AI write one with the <a href='{R}pages/examples.html#ai'>guide here</a>. Random questions each time, every answer explained, and offline on your phone.", "Exam questions aren't included: you bring or write them.", "admission-practice", "Try 10 questions"),
    ("Trivia night", "The TV shows the question and every phone is a buzzer. Points for being right and for being fast, a podium at the end. For the family, a bar, or a night with friends.", "", "trivia-night", "Get 3 rounds"),
    ("Courses and seminars", "Find out in a minute whether the room followed you. Give the final test by link or on paper, and ask at the end how it went.", "", "course-feedback", "Get the feedback form"),
    ("Your company", "Inductions, safety, product knowledge, skills tests for hiring. And the live quiz at the team meeting, without paying a subscription for it.", "", "safety-induction", "Get a safety induction"),
    ("Psychologists and interviewers", "Your own questionnaire, answered on their phone, on paper that you photograph, or by you as you talk. Each scale is added up, reversed items too.", "It adds up; it doesn't interpret or compare with a norm. Use questionnaires you have the right to use.", "", ""),
    ("Instructors who want them to want to", "A race against the clock on the projector, spelling bees with sound, different questions each time, practice at home. Homeschooling too. And when it has to be paper, your phone grades it.", "", "", ""),
    ("Parties and groups", "How well do you know the couple? Weddings, birthdays, farewells, youth groups, book clubs, icebreakers at an event.", "", "how-well-do-you-know", "Get the party game"),
    ("Clubs, NGOs and research", "Olympiads and contests, museum and library quizzes, team surveys, field questionnaires on paper where there's no signal. The answers come out as a spreadsheet.", "", "team-survey", "Get a team survey"),
  ],
  inside="The eight examples are also inside QuizBuilder, under <b>Tests → Examples</b>. There is <a href='{R}downloads/Naruto_Tribia.json'>Naruto</a> and <a href='{R}downloads/super-mario-trivia.json'>Super Mario</a> trivia too, <a href='{R}downloads/Kanji_for_taveling.json'>kanji for travelling</a> and a <a href='{R}downloads/spelling-bee-example.zip'>spelling bee with sound</a>. To open a file: Tests → Import.",
  how="On paper, read by your phone",
  steps=[
    ("Write it, or paste it", "Copy a test you already have in Word or a PDF. Put an asterisk before each right answer and it becomes questions."),
    ("Print it", "One for each person, or up to five versions to photocopy, with the answers in different places."),
    ("Photograph the sheets", "Point your phone at the code on your screen; there's no app to install. One photo per sheet, and the grade appears."),
    ("Done", "Grades by name in your group's grade book, or totals by area for a questionnaire. Ready to download as a spreadsheet."),
  ],
  honest="<b>It doesn't guess.</b> When a mark isn't clear, you see that piece of the photo and you decide. The reading happens on your own computer, not on a website.",
  cap_sheet="The answer sheet, as your phone sees it", cap_phone="Your phone, a moment later",
  ways="Write it once, use it any way",
  cards=[
    ("live", "Play it live", "Everybody joins with a PIN and answers on their phone, against the clock. For a TV, a projector or a meeting room."),
    ("buzz", "Every phone is a button", "Nothing to install: they open the address or scan the code."),
    ("results", "Ask, and see the whole picture", "Totals by area, how many chose each answer, and every comment in one place."),
    ("opinion", "Answered by link", "Tests and surveys, with a short code. If the connection drops, they carry on where they were."),
  ],
  more="Also",
  list_=["Checkboxes, true or false, short answers with several spellings, essays, reading passages", "Pictures, recordings, video and formulas",
    "Paste questions from Word or a PDF, or bring a spreadsheet", "Time limits, opening hours, one code per person", "Random questions for each person", "Which questions most people got wrong", "Groups with a grade book, by name",
    "Correct the answer key and grades already given are corrected too", "A backup of everything in one file"],
  not_="What to know first",
  nots=["One computer has to run it: yours, or your school's or company's. Phones and other computers use it over the same Wi-Fi. For people in other places it needs a server.",
    "Live games play multiple choice and true or false. Surveys are answered by link or on paper.",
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
  app="To study anywhere, offline", app_p="With the Android app you scan a code, download the questions with their sounds and pictures, and practise on the bus without internet: flashcards, on your own, or with a partner.",
  app_b="Download the app (APK)", app_l="More about the app",
  help_="Would you like a hand?", help_p="QuizBuilder is free. If you'd rather not set it up yourself, write to me.",
  helps=[("Set it up", "I install it on your computer or server, at home, at school or at your company, with backups, and show you how it works.", "Setup"),
         ("Bring your questions", "Send me tests or questionnaires in Word, PDF, Google Forms or spreadsheets, and I load them with their answers checked.", "Migration"),
         ("Something it lacks", "Another kind of question, your logo, a connection to another system.", "Custom%20work")],
  write="Write to me",
  sup="Keep it free", sup_p="One person makes QuizBuilder in their spare time. If it gave you a good evening or saved you a long one, you can help keep it going.",
  una="Scan it with your bank's app. Thank you!", close="Close",
  foot="Free and open source, under the GNU GPL v3.", docs="Guide", issues="Report a problem", lic="License", code="Source code"),
"es": dict(
  title="QuizBuilder: preguntas para todo. Practicar, jugar, evaluar, preguntar",
  desc="Estudia para un examen, evalúa un seminario, capacita a tu equipo, haz una encuesta, juega trivia en casa. En teléfonos, en la pantalla grande o en papel. Gratis, en tu propia computadora.",
  h1="Preguntas<br>para todo.<br><em>Practicar, jugar,<br>evaluar, opinar.</em>",
  lead="Estudia para un examen. Juega trivia con tu familia. Evalúa a un curso o a toda una empresa. Pregunta qué opina la gente. Escribe las preguntas una vez y úsalas en teléfonos, en la pantalla grande o en papel.",
  cta="Pruébalo ya, en tu navegador", cta2="Instalar la versión completa",
  facts=["Gratis y sin límite de personas", "Las respuestas se quedan en tu computadora", "La versión instalada funciona sin internet, en tu propia red Wi-Fi", "En español e inglés"],
  uses_h="¿Para qué lo vas a usar?", see="Mira cómo", go="Pruébalo ya",
  two_h="Dos formas de usarlo", two_=[("En tu navegador, ahora", "Practica, jueguen por equipos en la tele, pasa una tablet de mano en mano, imprime o envía un cuestionario como enlace. Sin instalar nada.", "Abrirlo"), ("En tu computadora, para el teléfono de todos", "Cada teléfono es un botón o una hoja de respuestas. Resultados por nombre, grupos, papel leído con una foto, sonido e imágenes. Media hora para instalarlo.", "Instalarlo")],
  uses=[
    ("Estudiar para un examen", "Admisión a la universidad, GRE, SAT, licencia de conducir, un idioma. Arma tu propio banco de preguntas, o pide a una IA que lo escriba con <a href='{R}pages/examples.html#ai'>esta guía (en inglés)</a>. Preguntas al azar cada vez, cada respuesta explicada, y sin internet en tu teléfono.", "No incluye preguntas de exámenes: las traes o las escribes tú.", "admission-practice", "Prueba 10 preguntas"),
    ("Noche de trivia", "La tele muestra la pregunta y cada teléfono es un botón. Puntos por acertar y por ser rápido, y un podio al final. Para la familia, un bar o una noche con amigos.", "", "trivia-night", "Descarga 3 rondas"),
    ("Cursos y seminarios", "Averigua en un minuto si la sala te siguió. Toma la prueba final por enlace o en papel, y pregunta al final qué tal estuvo.", "", "course-feedback", "Descarga la encuesta"),
    ("Tu empresa", "Inducciones, seguridad, conocimiento de productos, pruebas de capacidades para contratar. Y el juego de preguntas en la reunión del equipo, sin pagar una suscripción.", "", "safety-induction", "Descarga una inducción"),
    ("Psicología y entrevistas", "Tu propio cuestionario, contestado en su teléfono, en papel que tú fotografías, o por ti mientras conversan. Cada escala se suma, también los ítems invertidos.", "Suma; no interpreta ni compara con una norma. Usa cuestionarios que tengas derecho a usar.", "", ""),
    ("Instructores que quieren despertar ganas", "Una carrera contra el reloj en el proyector, concursos de deletreo con sonido, preguntas distintas cada vez, práctica en casa. También para educar en el hogar. Y cuando toca papel, lo califica tu teléfono.", "", "", ""),
    ("Fiestas y grupos", "¿Cuánto conoces a los novios? Bodas, cumpleaños, despedidas, grupos juveniles, clubes de lectura, para romper el hielo en un evento.", "", "how-well-do-you-know", "Descarga el juego"),
    ("Clubes, ONG e investigación", "Olimpiadas y concursos, juegos en museos y bibliotecas, encuestas de equipo, cuestionarios de campo en papel donde no hay señal. Las respuestas salen en una hoja de cálculo.", "", "team-survey", "Descarga una encuesta"),
  ],
  inside="Los ocho ejemplos también están dentro de QuizBuilder, en <b>Pruebas → Ejemplos</b>. En inglés hay además trivia de <a href='{R}downloads/Naruto_Tribia.json'>Naruto</a> y de <a href='{R}downloads/super-mario-trivia.json'>Super Mario</a>, <a href='{R}downloads/Kanji_for_taveling.json'>kanji para viajar</a> y un <a href='{R}downloads/spelling-bee-example.zip'>concurso de deletreo con sonido</a>. Para abrir un archivo: Pruebas → Importar.",
  how="En papel, leído por tu teléfono",
  steps=[
    ("Escríbela o pégala", "Copia una prueba que ya tienes en Word o PDF. Pon un asterisco antes de cada respuesta correcta y se convierte en preguntas."),
    ("Imprímela", "Una para cada persona, o hasta cinco versiones para fotocopiar, con las respuestas en distinto lugar."),
    ("Fotografía las hojas", "Apunta tu teléfono al código de la pantalla; no hay que instalar ninguna app. Una foto por hoja, y aparece la nota."),
    ("Listo", "Las notas por nombre en el registro de tu grupo, o los totales por área si es un cuestionario. Todo se descarga en una hoja de cálculo."),
  ],
  honest="<b>No adivina.</b> Si una marca no está clara, ves ese pedazo de la foto y decides tú. La lectura se hace en tu propia computadora, no en una página de internet.",
  cap_sheet="La hoja de respuestas, como la ve tu teléfono", cap_phone="Tu teléfono, un momento después",
  ways="Escríbela una vez, úsala como quieras",
  cards=[
    ("live", "Juéguenla en vivo", "Todos entran con un PIN y responden en su teléfono, contra el reloj. En una tele, un proyector o una sala de reuniones."),
    ("buzz", "Cada teléfono es un botón", "No hay que instalar nada: abren la dirección o escanean el código."),
    ("results", "Pregunta y mira el conjunto", "Totales por área, cuántas personas eligieron cada respuesta, y todos los comentarios en un solo lugar."),
    ("opinion", "Se contesta con un enlace", "Pruebas y encuestas, con un código corto. Si se cae la conexión, continúan donde estaban."),
  ],
  more="Además",
  list_=["Casillas, verdadero o falso, respuestas cortas con varias formas de escribirlas, ensayos y lecturas", "Imágenes, grabaciones, video y fórmulas",
    "Pega preguntas desde Word o un PDF, o trae una hoja de cálculo", "Límite de tiempo, horario de apertura, un código por persona", "Preguntas al azar para cada persona", "Qué preguntas fallaron casi todos", "Grupos con registro de notas, por nombre",
    "Si corriges una respuesta, se corrigen también las notas ya puestas", "Un respaldo de todo en un solo archivo"],
  not_="Lo que conviene saber antes",
  nots=["Una computadora tiene que hacerlo funcionar: la tuya, la de tu escuela o la de tu empresa. Los teléfonos y las otras computadoras lo usan por la misma red Wi-Fi. Para personas en otros lugares hace falta un servidor.",
    "En vivo se juegan preguntas de opción múltiple y verdadero o falso. Las encuestas se contestan por enlace o en papel.",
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
  app="Para estudiar en cualquier parte, sin internet", app_p="Con la app de Android escaneas un código, descargas las preguntas con sus sonidos e imágenes y practicas en el bus sin internet: con tarjetas, a solas o con alguien. La app está en inglés.",
  app_b="Descargar la app (APK)", app_l="Más sobre la app (en inglés)",
  help_="¿Quieres una mano?", help_p="QuizBuilder es gratis. Si prefieres no instalarlo por tu cuenta, escríbeme.",
  helps=[("Instalarlo", "Lo instalo en tu computadora o servidor, en casa, en la escuela o en tu empresa, con respaldos, y te enseño a usarlo.", "Instalar"),
         ("Traer tus preguntas", "Envíame pruebas o cuestionarios en Word, PDF, Google Forms u hojas de cálculo y las cargo con sus respuestas revisadas.", "Mis%20pruebas"),
         ("Algo que le falta", "Otro tipo de pregunta, tu logo, una conexión con otro sistema.", "A%20medida")],
  write="Escríbeme",
  sup="Para que siga siendo gratis", sup_p="Una sola persona hace QuizBuilder en su tiempo libre. Si te dio una buena noche o te ahorró una larga, puedes ayudar a que continúe.",
  una="Escanea el QR con la app de tu banco. ¡Muchas gracias!", close="Cerrar",
  foot="Gratis y de código abierto, bajo la GNU GPL v3.", docs="Guía (en inglés)", issues="Reportar un problema", lic="Licencia", code="Código fuente"),
}

# The top menu, the same on every page (also the hand-written ones, see `hand` at the end). Edit it only here.
MENU = [   # name in English, in Spanish, where it goes: "#..." is a part of the front page, "pages/..." exists only in English
    ("play", "Try it now", "Pruébalo ya", "play/"), ("uses", "Uses", "Usos", "#uses"), ("install", "Install", "Instalar", "#install"),
    ("examples", "Examples", "Ejemplos", "pages/examples.html"), ("app", "App", "App", "#app"), ("help", "Help", "Ayuda", "#help"),
    ("support", "Support", "Apoyar", "#support"), ("developer", "Developer", "Desarrollador", "https://mnavas.github.io/")]
MENU_CSS = """
.top{position:sticky;top:0;z-index:100;background:rgb(251 249 245/.94);backdrop-filter:blur(8px);border-bottom:1px solid #e9e3d9;font:16px/1.6 Inter,system-ui,sans-serif}
.top .w{max-width:1120px;margin:0 auto;padding:0 22px;display:flex;align-items:center;gap:22px;min-height:62px;flex-wrap:wrap}
.top .brand{display:flex;align-items:center;gap:10px;font:700 1.2rem 'Bricolage Grotesque',Inter,sans-serif;text-decoration:none;color:#17130f;margin-right:auto}.top .brand img{width:32px;border-radius:8px}.top .brand b{color:#b45309;margin-left:-10px}
.top nav{display:flex;gap:2px 20px;flex-wrap:wrap}.top nav a{color:#5d544b;text-decoration:none;font-size:.95rem;padding:6px 0}.top nav a:hover{color:#17130f}.top nav a[aria-current]{color:#b45309;font-weight:600}
.top .lang{border:1px solid #e9e3d9;background:#fff;color:#b45309;border-radius:9px;padding:5px 12px;font-size:.95rem;font-weight:600;text-decoration:none}
@media(max-width:860px){.top{position:static}.top .w{padding-block:10px;gap:10px}.top nav{order:3;width:100%;gap:2px 16px}}
"""

CSS = """
:root{--ink:#17130f;--ink2:#5d544b;--honey:#f59400;--deep:#b45309;--paper:#fbf9f5;--line:#e9e3d9;--teal:#0d8f8e}
*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth;scroll-padding-top:76px}
body{font:17px/1.6 Inter,system-ui,sans-serif;color:var(--ink);background:var(--paper)}
h1,h2,h3{font-family:'Bricolage Grotesque',Inter,sans-serif;line-height:1.12;letter-spacing:-.02em}
h2{font-size:clamp(1.7rem,4vw,2.5rem);margin-bottom:.6em}h3{font-size:1.25rem;margin-bottom:.3em}
a{color:var(--deep)}img{max-width:100%;display:block}
.w{max-width:1120px;margin:0 auto;padding:0 22px}section{padding:clamp(56px,8vw,96px) 0}
.btn{display:inline-block;background:var(--deep);color:#fff;font-weight:700;text-decoration:none;padding:.75em 1.4em;border-radius:12px;border:0;font-size:1rem;cursor:pointer}.btn:hover{filter:brightness(1.1)}
.btn.o{background:#fff;color:var(--ink);border:1px solid var(--line)}
.hero{background:#17130f radial-gradient(900px 420px at 85% 0,rgb(245 148 0/.32),transparent 70%);color:#fff;padding:clamp(48px,7vw,88px) 0}
.hero .w{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
.hero h1{font-size:clamp(2.2rem,5.4vw,3.9rem)}.hero em{font-style:normal;color:#ffb638}.hero p{font-size:1.2rem;color:#d9d2c8;margin:1.2em 0 1.6em;max-width:34em}
.row{display:flex;gap:12px;flex-wrap:wrap}.hero .btn{background:var(--honey);color:var(--ink)}.hero .btn.o{background:none;color:#fff;border-color:rgb(255 255 255/.3)}
.facts{list-style:none;padding:0;margin-top:28px;color:#b9b0a5;font-size:.95rem}.facts li::before{content:'✓ ';color:#ffb638}
.pair{position:relative;min-height:430px}.pair .s{border-radius:14px;width:88%;box-shadow:0 20px 50px rgb(0 0 0/.5)}.pair .p{position:absolute;right:0;top:70px;width:46%;border-radius:22px;border:6px solid #000;box-shadow:0 20px 50px rgb(0 0 0/.6)}
.uses{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.uses article{background:#fff;border:1px solid var(--line);border-top:4px solid var(--honey);border-radius:16px;padding:22px;display:flex;flex-direction:column}.uses article:nth-child(3n+2){border-top-color:var(--teal)}.uses article:nth-child(3n){border-top-color:#7c5cff}.uses p{color:var(--ink2)}.uses .but{font-size:.92rem;margin-top:.7em;padding-left:12px;border-left:3px solid var(--line)}.uses h3 a{color:inherit;text-decoration:none}.uses h3 a:hover{text-decoration:underline}.uses .get{margin-top:auto;padding-top:14px;font-weight:700;display:flex;gap:20px}.get a{padding:4px 0}
.use .s{justify-self:center;border-radius:14px;box-shadow:0 20px 50px rgb(0 0 0/.5);max-height:420px;object-fit:cover;object-position:top}.hero.use h1{font-size:clamp(2.1rem,4.6vw,3.3rem)}.cols ol{padding-left:1.3em}.sample{list-style:none;padding:0!important}.sample li{border-left:3px solid var(--honey);padding-left:14px;margin-bottom:1em}.sample span{display:block;color:var(--ink2)}.chips a{border:1px solid var(--line);background:#fff;border-radius:99px;padding:8px 16px;text-decoration:none;color:var(--ink)}.chips a:hover{border-color:var(--deep)}.cols h2{font-size:clamp(1.4rem,3vw,1.9rem)}.cols .btn{margin-top:4px}
.trio{display:grid;grid-template-columns:1.45fr .55fr 1.35fr;gap:20px;margin-top:36px;align-items:start}.trio img{border:1px solid var(--line);border-radius:14px;box-shadow:0 12px 40px rgb(60 40 10/.1)}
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
@media(max-width:860px){.hero .w,.two,.cols,.three{grid-template-columns:1fr}.uses{grid-template-columns:1fr 1fr}.trio{grid-template-columns:1.6fr .6fr}.trio img:last-child{grid-column:1/-1}.steps{grid-template-columns:1fr 1fr}.pair{min-height:0;max-width:420px;padding-bottom:48%}.two img{height:auto;max-height:420px}}
@media(max-width:560px){.uses,.steps{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

BASE = "https://mnavas.github.io/quizbuilder-page/"
CARDS = ["exam", "trivia", "course", "company", "questionnaire", "teacher", "party", "survey"]   # same order as `uses` above
where = lambda l, k: f"es/para/{U[k]['es']['slug']}.html" if l == "es" else f"for/{U[k]['en']['slug']}.html"
path = lambda l, k, R="": R + where(l, k)
playing = lambda l, k: f"{'es/' if l == 'es' else ''}play/?q={U[k]['q']}&amp;as={U[k]['way']}"

def card(l, i, name, text, note, t):
    k, R = CARDS[i], "" if l == "en" else "../"
    return (f'<article><h3><a href="{path(l, k, R)}">{name}</a></h3><p>{text}</p>' + (f'<p class="but">{note}</p>' if note else "")
            + f'<p class="get"><a href="{R}{playing(l, k)}">{t["go"]}</a><a href="{path(l, k, R)}">{t["see"]}</a></p></article>')

def head(l, title, desc, here, en, es, image, R, extra=""):
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE}assets/{image}-{l}.jpg"><meta property="og:url" content="{BASE}{here}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{BASE}{here}"><link rel="alternate" hreflang="en" href="{BASE}{en}"><link rel="alternate" hreflang="es" href="{BASE}{es}"><link rel="alternate" hreflang="x-default" href="{BASE}{en}">
<link rel="icon" type="image/png" href="{R}icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700;800&family=Inter:wght@400;600;700&family=JetBrains+Mono&display=swap" rel="stylesheet">
<style>{CSS}{MENU_CSS}</style>{extra}
</head>
<body>
"""

def top(l, R, other, here="", front=False):
    """The top menu. `other`: this page in the other language (None: no link). `here`: the MENU entry to mark."""
    es = l == "es"; home = R + ("es/" if es else "") or "./"
    def to(h):
        if h.startswith("http"): return h
        if h.startswith("#"): return h if front else home + h
        return (R if h.startswith("pages/") else home.removeprefix("./")) + h
    links = "".join(f'<a href="{to(h)}"{" aria-current=" + chr(34) + "page" + chr(34) if k == here else ""}>{b if es else a}</a>' for k, a, b, h in MENU)
    lang = "" if other is None else f'<a class="lang" lang="{"en" if es else "es"}" href="{R + other or "./"}">{"English" if es else "Español"}</a>'
    return f"""<header class="top"><div class="w"><a class="brand" href="{home}"><img src="{R}icon.png" alt="">Quiz<b>Builder</b></a>
<nav>{links}</nav>{lang}</div></header>
"""

def foot(l, R):
    t = T[l]
    return f"""<footer><div class="w"><span>{t['foot']}</span><a href="{REPO}">{t['code']}</a><a href="{REPO}/issues">{t['issues']}</a><a href="{R}LICENSE">{t['lic']}</a></div></footer>
</body>
</html>
"""

def samples(l, name):
    data = json.loads((HERE / "downloads" / f"{name}-{l}.json").read_text(encoding="utf-8"))["test"]
    qs = [q for b in data["blocks"] for q in b["questions"]]
    pick = [q for q in qs if q["type"] != "long_text"][:3]
    tf = ["Verdadero", "Falso"] if l == "es" else ["True", "False"]
    return "".join(f"<li><b>{html.escape(q['prompt'])}</b><span>{' · '.join(html.escape(o) for o in q.get('options') or tf)}</span></li>" for q in pick)

def use_page(l, k):
    u, t, w = U[k], U[k][l], W[l]
    R = "../../" if l == "es" else "../"
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    play = R + playing(l, k); own = f"{R}{'es/' if l == 'es' else ''}play/#own"
    first, second = (f'<a class="btn" href="{own}">{w["own"]}</a>', f'<a class="btn o" href="{play}">{t["try_"]}</a>') if k == "kahoot" else (f'<a class="btn" href="{play}">{t["try_"]}</a>', f'<a class="btn o" href="{own}">{w["own"]}</a>')
    return (head(l, t["title"], t["desc"], where(l, k), where("en", k), where("es", k), u["img"], R) + "<!-- Written by build.py from uses.py -->\n" + top(l, R, where("en" if l == "es" else "es", k))
        + f"""<section class="hero use"><div class="w"><div><h1>{t['h1']}</h1><p>{t['lead']}</p><div class="row">{first}{second}</div><ul class="facts"><li>{w['nothing']}</li></ul></div>
<img class="s" src="{R}assets/{u['img']}-{l}.jpg" alt="{html.escape(t['name'])}"></div></section>
<section><div class="w"><div class="cols" style="margin-top:0"><div><h2>{w['now']}</h2><ol>{li(t['now'])}</ol></div><div><h2>{w['full']}</h2><p>{w['full_p']}</p><ul>{li(t['full'])}</ul><p><a href="{R}{'es/' if l == 'es' else ''}#install">{w['install']} →</a></p></div></div></div></section>
<section class="white"><div class="w"><div class="cols" style="margin-top:0"><div><h3>{w['sample']}</h3><ul class="sample">{samples(l, u['q'])}</ul><p><a href="{play}">{t['try_']} →</a></p></div><div><h3>{w['know']}</h3><ul>{li(t['know'])}</ul></div></div></div></section>
<section><div class="w"><h3>{w['others']}</h3><p class="row chips">{''.join(f'<a href="{R}{where(l, o)}">{U[o][l]["name"]}</a>' for o in ORDER if o != k)}</p></div></section>
""" + foot(l, R))

def play_page(l):
    R = "../../" if l == "es" else "../"
    title, desc = {"en": ("Practise, play in teams, ask or print: a quiz in your browser, free", "Use ready-made quizzes or paste your own questions. Play on the TV, practise, pass a tablet around, print, or send it as a link. No account, nothing to install."),
                   "es": ("Practica, juega en equipos, pregunta o imprime: cuestionarios en tu navegador, gratis", "Usa cuestionarios listos o pega tus preguntas. Jueguen en la tele, practica, pasa una tablet, imprime o envíalo como enlace. Sin cuenta y sin instalar nada.")}[l]
    here = lambda x: "es/play/" if x == "es" else "play/"
    no = {"en": "This page needs JavaScript, or your browser is too old. Try an up-to-date Firefox, Chrome, Edge or Safari.", "es": "Esta página necesita JavaScript, o tu navegador es muy antiguo. Prueba con Firefox, Chrome, Edge o Safari actualizados."}[l]
    return head(l, title, desc, here(l), "play/", "es/play/", "live", R, f'<link rel="stylesheet" href="{R}play/play.css">') + top(l, R, here("en" if l == "es" else "es"), "play") + f"""<main id="app" class="w"><p class="lead">{no}</p></main>
<script type="module" src="{R}play/app.js"></script>
""" + foot(l, R)

quizzes.write(HERE / "downloads")

def page(l):
    t = T[l]; R = "" if l == "en" else "../"
    cmd = lambda c: f"<span class='cmd'><code>{c}</code><button type='button' data-ok='{t['copied']}'>{t['copy']}</button></span>"
    steps = lambda items, tail="": "<ol>" + "".join(f"<li>{x}{tail if i == len(items) - 1 else ''}</li>" for i, x in enumerate(items)) + "</ol>"
    img = lambda n, alt, cls="", lazy=True: f'<img src="{R}assets/{n}-{l}.jpg" alt="{alt}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>'
    base = "https://mnavas.github.io/quizbuilder-page/"
    return f"""<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title><meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="{base}assets/live-{l}.jpg">
<meta property="og:url" content="{base}{'es/' if l == 'es' else ''}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><link rel="canonical" href="{base}{'es/' if l == 'es' else ''}"><link rel="alternate" hreflang="en" href="{base}"><link rel="alternate" hreflang="es" href="{base}es/"><link rel="alternate" hreflang="x-default" href="{base}">
<link rel="icon" type="image/png" href="{R}icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@700;800&family=Inter:wght@400;600;700&family=JetBrains+Mono&display=swap" rel="stylesheet">
<style>{CSS}{MENU_CSS}</style>
</head>
<body>
<!-- Written by build.py: edit the texts there -->
{top(l, R, "" if l == "es" else "es/", front=True)}
<section class="hero"><div class="w"><div><h1>{t['h1']}</h1><p>{t['lead']}</p>
<div class="row"><a class="btn" href="play/">{t['cta']}</a><a class="btn o" href="#install">{t['cta2']}</a></div>
<ul class="facts">{''.join(f'<li>{x}</li>' for x in t['facts'])}</ul></div>
<div class="pair">{img('live', t['cards'][0][1], 's', False)}{img('buzz', t['cards'][1][1], 'p', False)}</div></div></section>

<section id="uses"><i id="features"></i><div class="w"><h2>{t['uses_h']}</h2>
<div class="uses">{''.join(card(l, i, a, b.replace("{R}", R), n, t) for i, (a, b, n, *_) in enumerate(t['uses']))}</div>
<p style="margin-top:22px"><a href="{path(l, 'kahoot', R)}">{U['kahoot'][l]['name']} →</a></p>
<p class="small">{t['inside'].replace('{R}', R)}</p></div></section>

<section class="white" id="two"><div class="w"><h2>{t['two_h']}</h2><div class="cols" style="margin-top:0">{''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p><a class="btn{" o" if k else ""}" href="{"#install" if k else "play/"}">{c}</a></div>' for k, (a, b, c) in enumerate(t['two_']))}</div></div></section>

<section id="ways"><div class="w"><h2>{t['ways']}</h2>
<div class="two">{''.join(f'<figure>{img(n, a)}<figcaption><h3>{a}</h3><p>{b}</p></figcaption></figure>' for n, a, b in t['cards'])}</div>
</div></section>

<section class="white" id="how"><div class="w"><h2>{t['how']}</h2>
<ol class="steps">{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in t['steps'])}</ol>
<p class="note">{t['honest']}</p><div class="trio">{img('sheet', t['cap_sheet'])}{img('phone', t['cap_phone'])}{img('paper', t['how'])}</div></div></section>

<section><div class="w"><div class="cols" style="margin-top:0"><div><h3>{t['more']}</h3><ul>{''.join(f'<li>{x}</li>' for x in t['list_'])}</ul></div><div><h3>{t['not_']}</h3><ul>{''.join(f'<li>{x}</li>' for x in t['nots'])}</ul></div></div></div></section>

<section class="white" id="install"><i id="deploy"></i><div class="w"><h2>{t['install']}</h2><p>{t['install_sub']}</p>
<div class="three"><div class="card"><h3>Windows</h3>{steps(t['win'])}</div>
<div class="card"><h3>Mac</h3>{steps(t['mac'], cmd('curl -fsSL https://github.com/mnavas/quizbuilder/archive/main.tar.gz | tar xz &amp;&amp; cd quizbuilder-main &amp;&amp; ./quizbuilder install'))}</div>
<div class="card"><h3>Linux</h3>{steps(t['lin'], cmd('git clone https://github.com/mnavas/quizbuilder.git' + chr(10) + 'cd quizbuilder' + chr(10) + './quizbuilder install'))}</div></div>
<p class="small">{t['after'].replace('{R}', R)}</p></div></section>

<section class="dark" id="app"><div class="w"><h2>{t['app']}</h2><p>{t['app_p']}</p><div class="row"><a class="btn" href="{REPO}/releases/latest/download/quizbuilder.apk">{t['app_b']}</a><a class="btn o" href="{R}pages/app.html">{t['app_l']}</a></div></div></section>

<section id="help"><i id="services"></i><div class="w"><h2>{t['help_']}</h2><p>{t['help_p']}</p>
<div class="three" style="--paper:#fff">{''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p><a href="{MAIL}QuizBuilder%20{s}">{t["write"]} →</a></div>' for a, b, s in t['helps'])}</div></div></section>

<section class="white" id="support"><div class="w"><h2>{t['sup']}</h2><p style="max-width:40em;margin-bottom:1.4em">{t['sup_p']}</p>
<div class="row"><a class="btn" href="https://github.com/sponsors/mnavas">GitHub Sponsors</a><a class="btn o" href="https://paypal.me/warionv">PayPal</a><button class="btn o" onclick="una.showModal()">De Una · Banco Pichincha</button></div></div></section>

<footer><div class="w"><span>{t['foot']}</span><a href="{REPO}">{t['code']}</a><a href="{REPO}/blob/main/docs/instructor-guide.md">{t['docs']}</a><a href="{REPO}/issues">{t['issues']}</a><a href="{R}LICENSE">{t['lic']}</a></div></footer>
<dialog id="una" onclick="if(event.target===this)this.close()"><h3>De Una · Banco Pichincha</h3><p>{t['una']}</p><img src="{R}assets/deuna-qr.png" alt="QR De Una" width="240"><button class="btn o" onclick="una.close()">{t['close']}</button></dialog>
<script>document.querySelectorAll('.cmd button').forEach(b=>b.onclick=()=>navigator.clipboard.writeText(b.previousElementSibling.textContent).then(()=>{{const x=b.textContent;b.textContent=b.dataset.ok;setTimeout(()=>b.textContent=x,1600)}}))</script>
</body>
</html>
"""

def moved(l, to):
    """A page that no longer exists: old links go on to `to`."""
    url, name = BASE + where(l, to), html.escape(U[to][l]["name"])
    return f'''<!DOCTYPE html>
<html lang="{l}"><head><meta charset="utf-8"><title>{name}</title><meta name="robots" content="noindex"><link rel="canonical" href="{url}"><meta http-equiv="refresh" content="0; url={url}"></head>
<body><p><a href="{url}">{name}</a></p></body></html>
'''

for name, l in (("for/360-feedback.html", "en"), ("es/para/evaluacion-360.html", "es")):
    (HERE / name).write_text(moved(l, "survey"), encoding="utf-8")
files = {"index.html": page("en"), "es/index.html": page("es"), "play/index.html": play_page("en"), "es/play/index.html": play_page("es"),
         **{where(l, k): use_page(l, k) for k in ORDER for l in ("en", "es")}}
for name, text in files.items():
    (HERE / name).parent.mkdir(parents=True, exist_ok=True)
    (HERE / name).write_text(text, encoding="utf-8")
# Hand-written pages: only the menu between the marks is replaced. The article has its own language buttons.
hand = {"pages/install.html": ("install", "es/"), "pages/examples.html": ("examples", "es/"), "pages/app.html": ("app", "es/"), "articles/naruto-trivia-live-game.html": ("", None)}
for name, (here, other) in hand.items():
    text = (HERE / name).read_text(encoding="utf-8")
    for mark, new in (("/* menu: build.py */", MENU_CSS), ("<!-- menu: build.py -->", "\n" + top("en", "../", other, here))):
        parts = text.split(mark)
        assert len(parts) == 3, f"{name}: {mark} must be there twice, around the menu"
        text = parts[0] + mark + new + mark + parts[2]
    (HERE / name).write_text(text, encoding="utf-8")
urls = [re.sub(r"index\.html$", "", n) for n in files] + list(hand)
(HERE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
print(len(files), "pages and sitemap.xml written")
