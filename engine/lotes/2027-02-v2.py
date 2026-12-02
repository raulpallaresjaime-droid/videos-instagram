# Febrero 2027 · versión 2 (aprobada por Raúl el 2-12-2026): alarga 9 reels según la norma de duración.
# Se aplica ENCIMA de lo que genera engine/lotes/2027-02.py (si se vuelve a ejecutar aquel, hay que ejecutar este después).
# Solo cambia spec.json (no caption.txt: en Metricool solo se sustituyen vídeo y portada).
# Uso desde la raíz del repo: python3 engine/lotes/2027-02-v2.py
import glob, json, re, sys
sys.path.insert(0, "engine")
from nuevo import *
from nuevo import _base

def carpeta(slug):
    return glob.glob(f"videos/2027-02-*_{slug}")[0]

def cargar(slug):
    f = carpeta(slug) + "/spec.json"
    return f, json.load(open(f))

def idx(spec, titulo):
    for i, e in enumerate(spec["scenes"]):
        if titulo in re.sub("<[^>]+>", "", e.get("title", "")):
            return i
    raise SystemExit(f"no encuentro la escena «{titulo}»")

def ya(spec, escenas):
    tit = {e.get("title") for e in spec["scenes"]}
    return any(e.get("title") in tit for e in escenas)

def tras(spec, titulo, *escenas):
    if ya(spec, escenas): return  # ya aplicado
    i = idx(spec, titulo) + 1
    spec["scenes"][i:i] = list(escenas)

def antes(spec, titulo, *escenas):
    if ya(spec, escenas): return  # ya aplicado
    i = idx(spec, titulo)
    spec["scenes"][i:i] = list(escenas)

def cambia(spec, i, campo, viejo, nuevo):
    e = spec["scenes"][i]
    if nuevo in e[campo]: return  # ya aplicado
    if viejo not in e[campo]:
        raise SystemExit(f"escena {i}: no encuentro «{viejo}» en {campo}")
    e[campo] = e[campo].replace(viejo, nuevo)

def fuente(spec, texto):
    e = spec["scenes"][-1]
    e["html"] = re.sub(r'(<div class="disc in" data-t="1">).*?(<br>)', lambda m: m.group(1) + texto + m.group(2), e["html"])

def guarda(f, spec):
    for i, e in enumerate(spec["scenes"]):
        for cue in re.findall(r'data-cue="([^"]+)"', e.get("html", "")):
            if _base(cue) not in _base(e["say"]):
                raise SystemExit(f"{f}: escena {i}: cue «{cue}» no está en el texto")
    spec.pop("coverMs", None)  # la portada se vuelve a elegir con el vídeo nuevo
    json.dump(spec, open(f, "w"), ensure_ascii=False, indent=1)
    n = sum(len(e["say"]) for e in spec["scenes"])
    print(f"{f}: {n} caracteres ≈ {n/16.5:.0f} s")

# ───────────── Buffett después de los 50 (2-3-2027): en pasado y más completo
f, s = cargar("buffett-despues-50")
i = idx(s, "talento")
s["scenes"][i]["title"] = 'No fue solo <em class="c-orange">talento</em>'
cambia(s, i, "say", "Buffett es un inversor buenísimo, eso nadie lo duda. Pero lo que de verdad explica su fortuna es otra cosa: lleva más de setenta y cinco años invirtiendo. Como dice Housel, su habilidad es invertir, pero su secreto es el tiempo.",
       "Buffett fue un inversor buenísimo, eso nadie lo duda. Pero lo que de verdad explica su fortuna es otra cosa: estuvo más de ochenta años invirtiendo, desde 1942 hasta 2026. Como dice Housel, su habilidad era invertir, pero su secreto fue el tiempo.")
cambia(s, i, "html", 'data-cue="setenta y cinco años">+75 años invirtiendo', 'data-cue="ochenta años">+80 años invirtiendo')
cambia(s, i, "html", "Su habilidad es invertir. Su secreto es", "Su habilidad era invertir. Su secreto fue")
i = idx(s, "empezado tarde")
cambia(s, i, "say", "Housel hace otra cuenta.", "Housel hizo otra cuenta.")
cambia(s, i, "say", "con la misma rentabilidad, tendría unos doce millones", "con la misma rentabilidad, habría tenido unos doce millones")
tras(s, "Lo mejor llega",
     esc('Lo que pones tú y lo que pone el <em class="c-teal">tiempo</em>', "Y fíjate en de dónde sale ese dinero. Tú pusiste diez mil euros. El resto, casi ciento cuarenta mil, lo puso el tiempo. Más del noventa por ciento de lo que tienes a los sesenta y cinco no lo aportaste tú.",
         bars(("Lo que pusiste", "sand", 7, "10.000 €", "pusiste diez mil"), ("Lo que puso el tiempo", "teal", 100, "139.745 €", "lo puso el tiempo")) +
         big("&gt; 90 %", c="noventa por ciento", cls="c-teal", style="text-align:center;margin-top:40px") + note("no lo aportaste tú", c="no lo aportaste"), sub="10.000 € al 7 % de los 25 a los 65 · ejemplo ilustrativo"),
     esc('Empezar diez años <em class="c-orange">antes</em>', "Ahora, la misma cuenta empezando a los treinta y cinco en vez de a los veinticinco. Mismo dinero, mismo siete por ciento. A los sesenta y cinco tendrías unos setenta y seis mil euros. Esos diez años de retraso te cuestan casi la mitad.",
         bars(("Desde los 25", "teal", 100, "149.745 €", "veinticinco"), ("Desde los 35", "orange", 51, "76.123 €", "setenta y seis mil")) +
         row(pill("10 años de retraso ≈ la mitad", "orange", c="casi la mitad", lg=True), style="margin-top:40px"), sub="10.000 € al 7 % hasta los 65 · ejemplo ilustrativo"))
tras(s, "empezado tarde",
     esc('¿Y tú qué puedes <em class="c-teal">hacer</em>?', "¿Y tú qué puedes hacer? No necesitas ser Buffett. Empieza cuanto antes, aunque sea con poco. Aporta algo cada mes. Y, sobre todo, no lo interrumpas: cada vez que sacas el dinero, el reloj vuelve a cero.",
         steps(("1", "Empieza cuanto antes", "Aunque sea con poco", "teal", "cuanto antes"), ("2", "Aporta cada mes", None, "navy", "cada mes"), ("3", "No lo interrumpas", "Si sacas el dinero, el reloj vuelve a cero", "orange", "no lo interrumpas"))))
fuente(s, "Datos aproximados: Morgan Housel, La psicología del dinero (2020). Ejemplos ilustrativos al 7 % anual.")
guarda(f, s)

# ───────────── No invertir solo en tu país (23-2-2027)
f, s = cargar("no-solo-tu-pais")
i = idx(s, "España,")
cambia(s, i, "say", "Con ellos, la espera habría sido bastante más corta.", "Con ellos, la espera se acortó mucho: según el cálculo, entre siete y diez años.")
cambia(s, i, "html", ">Índice sin dividendos<", ">Sin dividendos · con ellos, entre 7 y 10 años<")
i = idx(s, "sesgo")
cambia(s, i, "say", "Pero España pesa menos del uno por ciento de la bolsa mundial.", "Pero España pesa menos del uno por ciento de la bolsa mundial: en torno a un cero coma ocho.")
cambia(s, i, "html", "España: < 1 % de la bolsa mundial", "España: ≈ 0,8 % de la bolsa mundial")
s["scenes"][i]["sub"] = "MSCI ACWI, finales de 2025 · dato aproximado"
tras(s, "Comprar el",
     esc('Qué hay <em class="c-teal">dentro</em>', "Un solo fondo global te da miles de empresas de decenas de países: Apple, Nestlé, Toyota o Samsung… y también Iberdrola o el Santander, cada una en su justa medida.",
         row(pill("Apple", "sand", c="apple", lg=True), pill("Nestlé", "sand", c="nestlé", lg=True), pill("Toyota", "sand", c="toyota", lg=True), pill("Samsung", "sand", c="samsung", lg=True)) +
         row(pill("Iberdrola", "teal", c="iberdrola", lg=True), pill("Santander", "teal", c="santander", lg=True), style="margin-top:24px") +
         note("Cada una en su justa medida", c="justa medida")),
     esc('El riesgo <em class="c-orange">divisa</em>', "Eso sí, al comprar el mundo compras también otras monedas. Si el dólar baja frente al euro, tus acciones americanas valen menos en euros, aunque en dólares no se hayan movido. Es un riesgo más, y conviene conocerlo antes de empezar.",
         card("Si el dólar baja frente al euro", 'Tus acciones americanas valen <em style="color:#E8915A">menos en euros</em>', "navy", c="dólar baja") +
         note("Aunque en dólares no se hayan movido", c="no se hayan movido") + row(pill("Un riesgo más: conócelo", "orange", c="conviene conocerlo", lg=True), style="margin-top:30px")))
fuente(s, "Datos: Nikkei 225 e IBEX 35 (índices de precios) y MSCI ACWI. Datos aproximados.")
guarda(f, s)

# ───────────── ¿Amortizar la hipoteca o invertir? (16-2-2027)
f, s = cargar("hipoteca-o-invertir")
tras(s, "Lo que no sale",
     esc('Los <em class="c-orange">impuestos</em> cambian la cuenta', "Hagamos la cuenta con impuestos. Lo que ganas invirtiendo tributa en el IRPF como ahorro: un diecinueve por ciento hasta seis mil euros de ganancia, y un veintiuno entre seis mil y cincuenta mil. Por encima, más. Así que, para igualar ese tres por ciento seguro y libre de impuestos, tu inversión tiene que dar alrededor de un tres coma siete o un tres coma ocho por ciento. Y sin sustos.",
         card("Amortizar al 3 %", "3 % seguro · sin impuestos", "teal", c="libre de impuestos") +
         bars(("Si tributas al 19 %", "navy", 97, "≈ 3,7 %", "diecinueve por ciento"), ("Si tributas al 21 %", "navy", 100, "≈ 3,8 %", "veintiuno")) +
         note("Lo que tiene que dar tu inversión para empatar", c="tres coma siete"), sub="IRPF, base del ahorro (19 % y 21 % hasta 50.000 €) · ejemplo ilustrativo"))
antes(s, "todo o nada",
     esc('Ojo a la <em class="c-orange">comisión</em>', "Y antes de amortizar, mira tu contrato: el banco puede cobrarte una comisión. Desde la ley hipotecaria de 2019, en las hipotecas variables el máximo es un cero coma quince por ciento en los cinco primeros años, o un cero coma veinticinco en los tres primeros. En las fijas, hasta un dos por ciento los diez primeros años, y un uno y medio después.",
         card("Hipoteca variable", "0,15 % (5 primeros años) o 0,25 % (3 primeros)", "navy", c="hipotecas variables") +
         card("Hipoteca fija", "2 % (10 primeros años) · 1,5 % después", "orange", c="en las fijas", style="margin-top:30px;width:100%"), sub="Ley 5/2019 · comisiones máximas"))
fuente(s, "IRPF (base del ahorro) y Ley 5/2019. Ejemplo ilustrativo; rentabilidades no garantizadas.")
guarda(f, s)

# ───────────── ROE, ROA, ROCE y ROIC (21-2-2027)
f, s = cargar("roe-roa-roce-roic")
tras(s, "ROCE y",
     esc('Hagamos la cuenta: <em class="c-teal">Café Lumen</em>', "Hagamos la cuenta con Café Lumen. Su negocio usa quinientos mil euros de capital: el local, las máquinas y lo que necesita para funcionar. Gana cien mil antes de intereses e impuestos: su ROCE es un veinte por ciento. Después de pagar un veinticinco por ciento de impuestos le quedan setenta y cinco mil: un ROIC del quince. Si su WACC es un ocho, crea valor.",
         card("Capital invertido", "500.000 €", "sand", c="quinientos mil", val=True) +
         bars(("ROCE", "navy", 100, "20 %", "su roce"), ("ROIC", "teal", 75, "15 %", "un roic"), ("WACC", "orange", 40, "8 %", "su wacc"), style="margin-top:40px") +
         row(pill("ROIC &gt; WACC → crea valor", "teal", c="crea valor", lg=True), style="margin-top:30px"), sub="Ejemplo ilustrativo"))
antes(s, "Mismo ROE",
     esc('El truco <em class="c-navy">DuPont</em>', "Y hay un truco para ver de dónde sale un ROE: partirlo en tres. El margen: cuánto ganas por cada euro que vendes. La rotación: cuánto vendes por cada euro de activos. Y el apalancamiento: cuánta deuda usas. Margen, por rotación, por apalancamiento: eso es el ROE. Si sube solo por el tercero, cuidado.",
         steps(("1", "Margen", "Beneficio ÷ ventas", "teal", "el margen"), ("×", "Rotación", "Ventas ÷ activos", "navy", "la rotación"), ("×", "Apalancamiento", "Activos ÷ fondos propios", "orange", "el apalancamiento"), ("=", "ROE", "Si solo sube por la deuda, cuidado", "ink", "eso es el roe"))))
guarda(f, s)

# ───────────── Cíclicos vs defensivos (25-2-2027)
f, s = cargar("ciclicos-defensivos")
tras(s, "Las defensivas",
     esc('Cómo <em class="c-teal">reconocerlas</em>', "¿Y cómo las reconoces? Fíjate en el sector. Suelen ser cíclicos los bancos, los coches, la construcción, las materias primas, el turismo o las aerolíneas. Y defensivos, la alimentación, las eléctricas, la salud o las telecos. En el IBEX, por ejemplo, IAG o ArcelorMittal se mueven mucho más con la economía que Iberdrola.",
         row(pill("Bancos", "orange", c="los bancos"), pill("Coches", "orange", c="los coches"), pill("Construcción", "orange", c="la construcción"), pill("Materias primas", "orange", c="materias primas"), pill("Turismo", "orange", c="el turismo")) +
         row(pill("Alimentación", "teal", c="la alimentación"), pill("Eléctricas", "teal", c="las eléctricas"), pill("Salud", "teal", c="la salud"), pill("Telecos", "teal", c="las telecos"), style="margin-top:24px") +
         row(pill("IAG · ArcelorMittal", "orange", c="iag", lg=True), pill("Iberdrola", "teal", c="que iberdrola", lg=True), style="margin-top:40px"), sub="Ejemplos ilustrativos"))
tras(s, "rebotan",
     esc('Un número: la <em class="c-navy">beta</em>', "Hay un número que lo resume: la beta. Mide cuánto se mueve una acción cuando se mueve la bolsa. Una beta de uno se mueve igual que el mercado. Una cíclica suele tener una beta mayor de uno: si la bolsa cae un diez por ciento, ella puede caer un quince. Una defensiva suele estar por debajo de uno.",
         bars(("Bolsa", "navy", 67, "−10 %", "la bolsa cae"), ("Beta 1,5 (cíclica)", "orange", 100, "−15 %", "caer un quince"), ("Beta 0,5 (defensiva)", "teal", 33, "−5 %", "por debajo de uno")), sub="Ejemplo ilustrativo"))
guarda(f, s)

# ───────────── Valoración por múltiplos (14-2-2027)
f, s = cargar("multiplos")
tras(s, "La mediana",
     esc('Del múltiplo al <em class="c-teal">precio</em>', "Veámoslo de principio a fin. Tu empresa tiene un EBITDA de cien millones, y los comparables cotizan, de mediana, a unas diez veces. Su valor como negocio, el EV, son unos mil millones. Le restas la deuda neta, doscientos millones, y quedan ochocientos para los accionistas. Con cien millones de acciones, unos ocho euros por acción.",
         steps(("1", "EBITDA 100 M × 10", "EV ≈ 1.000 M", "navy", "unos mil millones"), ("2", "− Deuda neta 200 M", "Equity ≈ 800 M", "orange", "deuda neta"), ("3", "÷ 100 M acciones", "≈ 8 € por acción", "teal", "ocho euros")), sub="Ejemplo ilustrativo"))
guarda(f, s)

# ───────────── Regla del 4 % (9-2-2027)
f, s = cargar("regla-4")
tras(s, "La letra pequeña",
     esc('El peor <em class="c-orange">momento</em>', "Y hay un riesgo que casi nadie te cuenta: el orden en que llegan los años. Si la bolsa cae un treinta por ciento justo el año que te jubilas, y tú sigues sacando lo mismo, vendes barato al principio y tu cartera puede no recuperarse nunca. La misma caída diez años después hace mucho menos daño. Se llama riesgo de secuencia.",
         row(card("Caída al jubilarte", "Vendes barato justo al principio", "orange", c="justo el año", style="min-width:420px"), card("Caída 10 años después", "Hace mucho menos daño", "teal", c="diez años después", style="min-width:420px"), style="gap:30px") +
         row(pill("Riesgo de secuencia", "orange", c="riesgo de secuencia", lg=True), style="margin-top:40px")))
tras(s, "sirve",
     esc('Una regla <em class="c-teal">flexible</em>', "¿Y cómo se hace eso? Muchos planifican con una regla flexible: en los años malos retiran algo menos, por ejemplo un diez por ciento menos, y en los buenos lo recuperan. Con ese pequeño ajuste, la cartera suele aguantar mucho mejor las crisis. Y si además guardas uno o dos años de gastos en liquidez, no tendrás que vender en plena caída.",
         steps(("↓", "Años malos", "Retira algo menos (−10 %)", "orange", "años malos"), ("↑", "Años buenos", "Lo recuperas", "teal", "los buenos"), ("€", "1-2 años de gastos en liquidez", "Para no vender en plena caída", "navy", "en liquidez")), sub="Ejemplo ilustrativo"))
guarda(f, s)

# ───────────── Value vs growth (18-2-2027)
f, s = cargar("value-vs-growth")
tras(s, "Cómo distinguirlos",
     esc('Otras <em class="c-navy">pistas</em>', "Además del PER, hay otras pistas. Las value suelen cotizar cerca de lo que vale su patrimonio en libros y suelen pagar dividendos altos. Las growth reinvierten casi todo lo que ganan para seguir creciendo, así que muchas apenas reparten dividendos.",
         row(card("Value", "Precio cerca del valor en libros · dividendos altos", "navy", c="las value", style="min-width:420px"), card("Growth", "Reinvierten casi todo · pocos dividendos", "teal", c="las growth", style="min-width:420px"), style="gap:30px")))
tras(s, "Quién gana",
     esc('Cómo <em class="c-teal">invertir</em> en cada estilo', "Si quieres apostar por un estilo, no hace falta elegir acciones una a una. Hay fondos y ETF indexados que siguen índices value o growth, como el MSCI World Value o el MSCI World Growth. Pero ojo: con uno solo, tu cartera depende de que a ese estilo le toque su década.",
         row(pill("MSCI World Value", "navy", c="msci world value", lg=True), pill("MSCI World Growth", "teal", c="msci world growth", lg=True)) +
         note("Con uno solo, dependes de que le toque su década", c="su década", style="margin-top:40px")))
guarda(f, s)

# ───────────── Calidad del beneficio (11-2-2027)
f, s = cargar("calidad-beneficio")
tras(s, "Se convierte en caja",
     esc('Un ratio <em class="c-teal">sencillo</em>', "Hay un ratio muy sencillo para comprobarlo: divide el flujo de caja de las operaciones entre el beneficio neto. Si sale cerca de uno, o por encima, buena señal. Si sale muy por debajo de uno varios años seguidos, como en nuestro ejemplo, cero coma dos, investiga antes de comprar.",
         card("Calidad del beneficio", "Flujo de caja operativo ÷ beneficio neto", "sand", c="divide el flujo") +
         bars(("Sano", "teal", 100, "≈ 1 o más", "buena señal"), ("Nuestro ejemplo", "orange", 20, "0,2", "cero coma dos"), style="margin-top:40px"), sub="Ejemplo ilustrativo"))
guarda(f, s)
