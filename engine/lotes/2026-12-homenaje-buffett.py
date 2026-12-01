# Reel homenaje a Warren Buffett (murió el 1-12-2026) · python3 engine/lotes/2026-12-homenaje-buffett.py
# La serie es provisional: la portada no la nombra en la voz, así que se puede cambiar sin volver a pagar voz.
import sys
sys.path.insert(0, "engine")
from nuevo import *

HB = "#finanzaspersonales #bolsa #educacionfinanciera #inversion"
CARPETA = "2026-12-04_bolsa_homenaje-buffett"

guardar(CARPETA, "bolsa", 'Warren <span class="c-teal">Buffett</span>', "Las lecciones que deja Warren Buffett", [
 hook("Ha muerto Warren Buffett, a los noventa y seis años. Y nos deja algo más valioso que su fortuna: una forma de pensar el dinero que cualquiera puede aplicar.",
      q('Warren <em class="c-teal">Buffett</em>', t=0, style="font-size:76px") + note("1930 – 2026", t=0.3, style="margin-top:20px;font-size:40px") + q('Una forma de pensar el <em class="c-teal">dinero</em>', c="una forma de pensar", style="margin-top:60px;font-size:46px")),
 portada("bolsa", 'Las lecciones de <em class="c-teal">Warren Buffett</em>', "Hoy, un pequeño homenaje: las lecciones que nos deja."),
 esc('Empezó con <em class="c-navy">once años</em>', "Compró su primera acción en 1942, con once años: tres acciones de una petrolera, a treinta y ocho dólares cada una. Las vendió en cuanto ganó un par de dólares… y luego vio cómo subían hasta casi doscientos. Fue su primera lección: la paciencia.",
     row(pill("1942", "navy", c="1942", lg=True), pill("11 años", "navy", c="once años", lg=True)) +
     bars(("Compra", "sand", 19, "38 $", "treinta y ocho"), ("Vende", "orange", 20, "≈ 40 $", "en cuanto ganó"), ("Después", "teal", 100, "≈ 200 $", "casi doscientos"), style="margin-top:40px") +
     note("Primera lección: la paciencia", c="la paciencia")),
 esc('<em class="c-teal">Berkshire</em> Hathaway', "En 1965 tomó el control de Berkshire Hathaway, una fábrica textil en apuros, y la convirtió en uno de los mayores conglomerados del mundo. Entre 1965 y 2024, sus acciones ganaron de media casi un veinte por ciento al año. El S&P 500, algo más de un diez.",
     card("1965", "Una textil en apuros", "sand", c="fábrica textil") +
     bars(("Berkshire", "teal", 100, "19,9 % al año", "casi un veinte"), ("S&amp;P 500", "navy", 52, "10,4 % al año", "algo más de un diez"), style="margin-top:40px"),
     sub="Rentabilidad anual compuesta 1965-2024 · carta de Berkshire 2024"),
 esc('El secreto: el <em class="c-orange">tiempo</em>', "Y hay un dato que lo resume todo. Según Morgan Housel, casi toda su fortuna llegó después de cumplir cincuenta años. No solo porque fuera muy bueno, sino porque estuvo más de ochenta años invirtiendo. El interés compuesto necesita tiempo. Y él se lo dio.",
     big("≈ 99 %", c="casi toda su fortuna", cls="c-orange", style="text-align:center") + note("de su fortuna llegó después de los 50", c="cincuenta años") +
     row(pill("+80 años invirtiendo", "teal", c="ochenta años", lg=True), style="margin-top:40px"), sub="Morgan Housel, «La psicología del dinero» · dato aproximado"),
 esc('Cómo <em class="c-navy">invertía</em>', "Su forma de invertir era fácil de explicar y difícil de cumplir. Comprar buenas empresas, que entendiera, a un precio razonable. Y quedárselas mucho tiempo. Decía que su plazo favorito para tener una acción era para siempre.",
     steps(("1", "Buenas empresas", "Con ventajas que duren", "teal", "buenas empresas"), ("2", "Que entienda", None, "navy", "que entendiera"), ("3", "A un precio razonable", None, "ink", "precio razonable"), ("∞", "Y quedárselas", "Su plazo favorito: para siempre", "orange", "para siempre"))),
 esc('Miedo y <em class="c-orange">codicia</em>', "Otra de sus reglas: ser prudente cuando los demás son codiciosos, y atreverse cuando los demás tienen miedo. En octubre de 2008, en plena crisis, cuando casi todos vendían, escribió en The New York Times que él estaba comprando acciones.",
     row(card("Todos codiciosos", "Tú, prudente", "orange", c="codiciosos", style="min-width:420px"), card("Todos con miedo", "Tú, atrévete", "teal", c="tienen miedo", style="min-width:420px"), style="gap:30px") +
     card("The New York Times · octubre de 2008", "«Buy American. I Am.»", "navy", c="new york times", style="margin-top:40px;width:100%")),
 esc('Su consejo para <em class="c-teal">todos</em>', "Y para la mayoría de la gente, su consejo era aún más simple: un fondo indexado barato. En 2008 apostó un millón de dólares a que un fondo del S&P 500 ganaría durante diez años a una selección de fondos de inversión alternativos. Ganó de calle: un siete por ciento al año, frente a un dos.",
     card("La apuesta · 2008-2017", "1 millón de dólares", "sand", c="apostó un millón", val=True) +
     bars(("Fondo indexado", "teal", 100, "≈ 7,1 % al año", "un siete por ciento"), ("Fondos elegidos", "orange", 31, "≈ 2,2 % al año", "frente a un dos"), style="margin-top:40px"), sub="Datos aproximados"),
 esc('Y no se lo <em class="c-navy">quedó</em>', "Y su dinero no se lo quedó. En 2006 se comprometió a donar más del noventa y nueve por ciento de su fortuna. Y en 2010 creó con Bill y Melinda Gates el Giving Pledge, para animar a otros grandes millonarios a donar la mayor parte de la suya.",
     big("&gt; 99 %", c="noventa y nueve", cls="c-teal", style="text-align:center") + note("de su fortuna, a donaciones", c="de su fortuna") +
     card("2010 · The Giving Pledge", "Con Bill y Melinda Gates", "navy", c="giving pledge", style="margin-top:40px;width:100%")),
 final('Para hacerse rico no hace falta ser un genio. Hace falta <em class="c-teal">paciencia</em>… y <em class="c-orange">tiempo</em>.', "Buffett nos enseñó que para hacerse rico no hace falta ser un genio. Hace falta paciencia… y tiempo. Gracias, Warren.", "Fuentes: Berkshire Hathaway (comunicado 1-12-2026 y carta 2024), Morgan Housel y The Giving Pledge. Datos aproximados."),
], f"""
Ha muerto Warren Buffett, a los 96 años. Gracias por todo lo que nos enseñaste 🕊️

🔸 Empezó a invertir con 11 años
🔹 Convirtió una textil en apuros, Berkshire Hathaway, en uno de los mayores conglomerados del mundo
🔸 Casi toda su fortuna llegó después de los 50: el interés compuesto necesita tiempo
🔹 Para la mayoría, su consejo era un fondo indexado barato
🔸 Se comprometió a donar más del 99 % de su fortuna

Para hacerse rico no hace falta ser un genio. Hace falta paciencia… y tiempo.

Guárdalo y compártelo con quien esté empezando a invertir 📌

Contenido educativo, no es recomendación de inversión.

{HB} #warrenbuffett""")
