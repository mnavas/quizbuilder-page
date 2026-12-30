"""Ready-made quizzes that live only on the website (the other seven come from quizbuilder/examples/ready_made.py).
Edit here and run python3 build.py: it writes downloads/<name>-<language>.json."""
import json
from pathlib import Path

def doc(t): return {"type": "doc", "content": [{"type": "paragraph", "content": [{"type": "text", "text": t}]}]}
def mc(p, right, *wrong, at=0, why=None):
    o = list(wrong); o.insert(at, right)
    return {"type": "multiple_choice", "prompt": p, "options": o, "correct_answer": right, **({"explanation_json": doc(why)} if why else {})}
def tf(p, yes, why=None):
    return {"type": "true_false", "prompt": p, "correct_answer": "true" if yes else "false", **({"explanation_json": doc(why)} if why else {})}
def scale(words, area, *prompts, reverse=False):
    n = len(words)
    return [{"type": "scale", "prompt": p, "options": words, "correct_answer": {"area": area, "values": {"abcdef"[i]: (n - 1 - i if reverse else i) for i in range(n)}}} for p in prompts]
def note(p): return {"type": "long_text", "prompt": p, "points": 0}

OFTEN = {"en": ["Never", "Some days", "Most days", "Every day"], "es": ["Nunca", "Algunos días", "Casi todos los días", "Todos los días"]}

Q = {
"new-year": {
 "en": ("New Year's party", "Twelve questions for the wait until midnight.", [
  mc("Which country is the first to enter the new year?", "Kiribati", "Australia", "Japan", "New Zealand", at=2, why="Its Line Islands, in the Pacific, are 14 hours ahead of Greenwich."),
  mc("How many grapes do people eat at midnight in Spain?", "12", "7", "10", "24", at=1, why="One with each stroke of the clock."),
  mc("What do people burn in the streets of Ecuador on 31 December?", "Dolls of the old year", "Christmas trees", "Calendars", "Paper boats", at=0, why="They are called años viejos."),
  mc("January is named after a Roman god with two faces. Who?", "Janus", "Jupiter", "Mars", "Saturn", at=3, why="He looks at the past and at the future."),
  mc("Which Scottish poet gave us the words of “Auld Lang Syne”?", "Robert Burns", "Walter Scott", "Robert Louis Stevenson", "Arthur Conan Doyle", at=1),
  mc("In which city does a ball of lights come down at midnight in Times Square?", "New York", "London", "Chicago", "Toronto", at=2),
  mc("How many seconds are there in a day?", "86,400", "3,600", "24,000", "144,000", at=0, why="24 × 60 × 60."),
  mc("In much of Latin America, what does red underwear bring on New Year's Eve?", "Love", "Money", "Health", "Travel", at=3, why="Yellow is the one for money."),
  tf("Chinese New Year is always on 1 January.", False, "It follows the moon, and falls between 21 January and 20 February."),
  mc("How many days will the year 2028 have?", "366", "364", "365", "367", at=1, why="It's a leap year."),
  mc("Where is New Year's Eve called Hogmanay?", "Scotland", "Ireland", "Norway", "Canada", at=2),
  mc("What do you get for walking around the block with an empty suitcase at midnight?", "A year of travel", "A new house", "A new job", "Good weather", at=0, why="At least, that's what they say in several Latin American countries.")]),
 "es": ("Fiesta de fin de año", "Doce preguntas para esperar la medianoche.", [
  mc("¿Qué país es el primero en recibir el año nuevo?", "Kiribati", "Australia", "Japón", "Nueva Zelanda", at=2, why="Sus islas de la Línea, en el Pacífico, van 14 horas por delante de Greenwich."),
  mc("¿Cuántas uvas se comen a medianoche en España?", "12", "7", "10", "24", at=1, why="Una con cada campanada."),
  mc("¿Qué se quema en las calles del Ecuador el 31 de diciembre?", "Los años viejos", "Los árboles de Navidad", "Los calendarios", "Barcos de papel", at=0, why="Son muñecos que representan el año que se va."),
  mc("Enero viene de un dios romano de dos caras. ¿Cuál?", "Jano", "Júpiter", "Marte", "Saturno", at=3, why="Mira al pasado y al futuro."),
  mc("¿Qué poeta escocés nos dejó la letra de «Auld Lang Syne»?", "Robert Burns", "Walter Scott", "Robert Louis Stevenson", "Arthur Conan Doyle", at=1),
  mc("¿En qué ciudad baja una bola de luces a medianoche, en Times Square?", "Nueva York", "Londres", "Chicago", "Toronto", at=2),
  mc("¿Cuántos segundos tiene un día?", "86.400", "3.600", "24.000", "144.000", at=0, why="24 × 60 × 60."),
  mc("En buena parte de América Latina, ¿qué trae la ropa interior roja en fin de año?", "Amor", "Dinero", "Salud", "Viajes", at=3, why="La amarilla es la del dinero."),
  tf("El Año Nuevo chino es siempre el 1 de enero.", False, "Sigue a la luna y cae entre el 21 de enero y el 20 de febrero."),
  mc("¿Cuántos días tendrá el año 2028?", "366", "364", "365", "367", at=1, why="Es bisiesto."),
  mc("¿Dónde se llama Hogmanay a la fiesta de fin de año?", "Escocia", "Irlanda", "Noruega", "Canadá", at=2),
  mc("¿Qué consigues si das la vuelta a la manzana con una maleta vacía a medianoche?", "Un año de viajes", "Una casa nueva", "Un trabajo nuevo", "Buen clima", at=0, why="Al menos eso se dice en varios países de América Latina.")])},
"ecuador": {
 "en": ("How well do you know Ecuador?", "Fifteen questions about the country in the middle of the world.", [
  mc("Which is the highest mountain in Ecuador?", "Chimborazo", "Cotopaxi", "Cayambe", "Antisana", at=1, why="6,263 metres."),
  tf("The summit of Chimborazo is the point on the surface farthest from the centre of the Earth.", True, "The Earth is wider at the equator, so it beats Everest."),
  mc("Which currency does Ecuador use?", "The US dollar", "The sucre", "The peso", "The sol", at=0, why="Since 2000. Before that it was the sucre."),
  mc("Where does the “Panama hat” come from?", "Ecuador", "Panama", "Cuba", "Colombia", at=3, why="It's woven from toquilla straw. The best known come from Montecristi."),
  mc("In which year did Charles Darwin visit the Galápagos?", "1835", "1735", "1885", "1905", at=2),
  tf("Quito was one of the first cities on the World Heritage list.", True, "In 1978, together with Kraków."),
  mc("Which thick soup, with twelve grains, is eaten in Holy Week?", "Fanesca", "Locro", "Encebollado", "Sancocho", at=1),
  mc("When do people drink colada morada?", "Around the Day of the Dead", "At Christmas", "At Carnival", "On Independence Day", at=0, why="In early November, with bread babies called guaguas de pan."),
  mc("How many provinces does Ecuador have?", "24", "12", "18", "32", at=2),
  mc("What is remembered on 24 May?", "The Battle of Pichincha", "The founding of Quito", "The arrival of Darwin", "Labour Day", at=1, why="In 1822; it sealed the independence of what is now Ecuador."),
  tf("Ecuador was the first country to recognise the rights of nature in its constitution.", True, "In 2008."),
  mc("In which sport did Jefferson Pérez win Ecuador's first Olympic medal?", "Race walking", "Swimming", "Boxing", "Weightlifting", at=3, why="Gold in the 20 km, Atlanta 1996."),
  mc("In which sport did Richard Carapaz win Olympic gold?", "Cycling", "Football", "Athletics", "Tennis", at=0, why="In the road race at Tokyo 2020."),
  mc("Which colour is NOT one of the three stripes of Ecuador's flag?", "Green", "Yellow", "Blue", "Red", at=2),
  mc("What is north of Quito, at a monument called Mitad del Mundo?", "The equator", "The border with Peru", "The highest town", "The Amazon river", at=1, why="The monument stands about 240 metres from where GPS puts the line.")]),
 "es": ("¿Cuánto conoces Ecuador?", "Quince preguntas sobre el país de la mitad del mundo.", [
  mc("¿Cuál es la montaña más alta del Ecuador?", "Chimborazo", "Cotopaxi", "Cayambe", "Antisana", at=1, why="6.263 metros."),
  tf("La cumbre del Chimborazo es el punto de la superficie más lejano del centro de la Tierra.", True, "La Tierra es más ancha en el ecuador, por eso le gana al Everest."),
  mc("¿Qué moneda usa el Ecuador?", "El dólar", "El sucre", "El peso", "El sol", at=0, why="Desde el año 2000. Antes era el sucre."),
  mc("¿De dónde es el «sombrero de Panamá»?", "Ecuador", "Panamá", "Cuba", "Colombia", at=3, why="Se teje con paja toquilla. Los más conocidos son los de Montecristi."),
  mc("¿En qué año visitó Charles Darwin las Galápagos?", "1835", "1735", "1885", "1905", at=2),
  tf("Quito fue una de las primeras ciudades en la lista del Patrimonio Mundial.", True, "En 1978, junto con Cracovia."),
  mc("¿Qué sopa espesa, con doce granos, se come en Semana Santa?", "Fanesca", "Locro", "Encebollado", "Sancocho", at=1),
  mc("¿Cuándo se toma la colada morada?", "Por el Día de los Difuntos", "En Navidad", "En Carnaval", "El Día de la Independencia", at=0, why="A inicios de noviembre, con guaguas de pan."),
  mc("¿Cuántas provincias tiene el Ecuador?", "24", "12", "18", "32", at=2),
  mc("¿Qué se recuerda el 24 de mayo?", "La Batalla de Pichincha", "La fundación de Quito", "La llegada de Darwin", "El Día del Trabajo", at=1, why="En 1822; selló la independencia de lo que hoy es Ecuador."),
  tf("Ecuador fue el primer país en reconocer los derechos de la naturaleza en su constitución.", True, "En 2008."),
  mc("¿En qué deporte ganó Jefferson Pérez la primera medalla olímpica del Ecuador?", "Marcha", "Natación", "Boxeo", "Halterofilia", at=3, why="Oro en los 20 km, en Atlanta 1996."),
  mc("¿En qué deporte ganó Richard Carapaz el oro olímpico?", "Ciclismo", "Fútbol", "Atletismo", "Tenis", at=0, why="En la prueba de ruta de Tokio 2020."),
  mc("¿Qué color NO está en las tres franjas de la bandera del Ecuador?", "Verde", "Amarillo", "Azul", "Rojo", at=2),
  mc("¿Qué hay al norte de Quito, junto al monumento Mitad del Mundo?", "La línea ecuatorial", "La frontera con Perú", "El pueblo más alto", "El río Amazonas", at=1, why="El monumento está a unos 240 metros de donde el GPS ubica la línea.")])},
"planets": {
 "en": ("The solar system", "Twelve questions for a class.", [
  mc("How many planets go around the Sun?", "8", "7", "9", "10", at=1, why="Pluto has been a dwarf planet since 2006."),
  tf("The Sun is a star.", True, "It looks bigger than the others because it's much closer."),
  mc("Which planet is closest to the Sun?", "Mercury", "Venus", "Mars", "Earth", at=0),
  mc("Which planet is the hottest?", "Venus", "Mercury", "Mars", "Jupiter", at=1, why="Its thick air keeps the heat in, so it beats Mercury."),
  mc("Which one is called the red planet?", "Mars", "Jupiter", "Saturn", "Neptune", at=2, why="Its dust is full of rust."),
  mc("Which planet is the largest?", "Jupiter", "Saturn", "Earth", "Uranus", at=3),
  mc("Which planet has rings you can see with a small telescope?", "Saturn", "Mars", "Venus", "Mercury", at=0),
  mc("How many moons does the Earth have?", "1", "2", "3", "None", at=1),
  mc("About how long does the Earth take to go around the Sun?", "365 days", "24 hours", "28 days", "100 days", at=2),
  mc("What gives us day and night?", "The Earth turns on itself", "The Sun moves around us", "The Moon covers the Sun", "Clouds", at=0),
  mc("About how long does sunlight take to reach us?", "8 minutes", "1 second", "8 hours", "1 day", at=3),
  mc("Which planet is the farthest from the Sun?", "Neptune", "Uranus", "Saturn", "Jupiter", at=1)]),
 "es": ("El sistema solar", "Doce preguntas para una clase.", [
  mc("¿Cuántos planetas giran alrededor del Sol?", "8", "7", "9", "10", at=1, why="Plutón es un planeta enano desde 2006."),
  tf("El Sol es una estrella.", True, "Se ve más grande que las otras porque está mucho más cerca."),
  mc("¿Qué planeta está más cerca del Sol?", "Mercurio", "Venus", "Marte", "La Tierra", at=0),
  mc("¿Qué planeta es el más caliente?", "Venus", "Mercurio", "Marte", "Júpiter", at=1, why="Su aire espeso guarda el calor, y por eso le gana a Mercurio."),
  mc("¿A cuál llamamos el planeta rojo?", "Marte", "Júpiter", "Saturno", "Neptuno", at=2, why="Su polvo está lleno de óxido."),
  mc("¿Qué planeta es el más grande?", "Júpiter", "Saturno", "La Tierra", "Urano", at=3),
  mc("¿Qué planeta tiene anillos que se ven con un telescopio pequeño?", "Saturno", "Marte", "Venus", "Mercurio", at=0),
  mc("¿Cuántas lunas tiene la Tierra?", "1", "2", "3", "Ninguna", at=1),
  mc("¿Cuánto tarda la Tierra en dar la vuelta al Sol, más o menos?", "365 días", "24 horas", "28 días", "100 días", at=2),
  mc("¿Por qué hay día y noche?", "La Tierra gira sobre sí misma", "El Sol se mueve a nuestro alrededor", "La Luna tapa al Sol", "Por las nubes", at=0),
  mc("¿Cuánto tarda la luz del Sol en llegar a nosotros, más o menos?", "8 minutos", "1 segundo", "8 horas", "1 día", at=3),
  mc("¿Qué planeta está más lejos del Sol?", "Neptuno", "Urano", "Saturno", "Júpiter", at=1)])},
"check-in": {
 "en": ("How has your week been?", "To open a conversation. It isn't a test and it doesn't diagnose anything.", [
  *scale(OFTEN["en"], "Energy", "I slept well.", "I had energy for what I had to do."), *scale(OFTEN["en"], "Energy", "I felt worn out.", reverse=True),
  *scale(OFTEN["en"], "Mood", "I enjoyed something.", "I felt calm."), *scale(OFTEN["en"], "Mood", "Worries got in the way of my day.", reverse=True),
  *scale(OFTEN["en"], "Company", "I had somebody to talk to.", "I spent time with people I like."),
  note("What would you like to talk about today?")]),
 "es": ("¿Cómo estuvo tu semana?", "Para abrir una conversación. No es una prueba ni diagnostica nada.", [
  *scale(OFTEN["es"], "Energía", "Dormí bien.", "Tuve energía para lo que tenía que hacer."), *scale(OFTEN["es"], "Energía", "Me sentí sin fuerzas.", reverse=True),
  *scale(OFTEN["es"], "Ánimo", "Disfruté de algo.", "Me sentí en calma."), *scale(OFTEN["es"], "Ánimo", "Las preocupaciones me complicaron el día.", reverse=True),
  *scale(OFTEN["es"], "Compañía", "Tuve con quién hablar.", "Pasé tiempo con gente que me agrada."),
  note("¿De qué te gustaría hablar hoy?")])},
}

def write(folder):
    for name, langs in Q.items():
        for l, (title, desc, qs) in langs.items():
            survey = name == "check-in"
            data = {"quizbuilder_version": "1", "test": {"title": title, "description": desc, **({"show_score": "never"} if survey else {}), "blocks": [{"title": None, "questions": qs}]}}
            (Path(folder) / f"{name}-{l}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
