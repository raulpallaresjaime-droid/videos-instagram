# Marzo 2027 · primeros reels pendientes (tanda del 13-12-2026, con el saldo de ElevenLabs hasta el 3-01).
# Uso desde la raíz del repo: python3 engine/lotes/2027-03.py
import sys
sys.path.insert(0, "engine")
from nuevo import *

# ───────────── 4-3-2027 · nadie · Ley de Benford (tema propuesto por Raúl)
guardar("2027-03-04_nadie_ley-benford", "nadie", NADIE, "La ley de Benford", [
    hook("Piensa en una factura, en la población de una ciudad o en el precio de una acción. ¿Por qué cifra empieza? Lo lógico sería pensar que cualquiera, con la misma probabilidad. Pues no. Casi uno de cada tres de esos números empieza por uno.",
         big("1", t="0", cls="c-orange", style="text-align:center;font-size:260px") +
         q('¿Por qué <em class="c-orange">tantos</em> empiezan por 1?', t="0.4") +
         row(pill("≈ 1 de cada 3", "sand", c="casi uno de cada tres", lg=True), style="margin-top:50px")),
    portada("nadie", 'Por qué casi todo <em class="c-orange">empieza por 1</em>',
            "Esto es lo que nadie te cuenta sobre la ley de Benford."),
    esc('Lo que esperas y lo que <em class="c-orange">pasa</em>',
        "Si las cifras se repartieran por igual, cada una, del uno al nueve, saldría un once por ciento de las veces. Pero en muchísimos datos reales, el uno es la primera cifra un treinta por ciento de las veces. El dos, un diecisiete. Y el nueve, menos de un cinco por ciento.",
        bars(("Si fuera al azar", "sand", 37, "11,1 %", "por igual"),
             ("Empieza por 1", "teal", 100, "30,1 %", "treinta por ciento"),
             ("Empieza por 2", "navy", 58, "17,6 %", "el dos"),
             ("Empieza por 9", "orange", 15, "4,6 %", "el nueve")),
        sub="Ley de Benford: probabilidad de la primera cifra"),
    esc('Las cosas crecen <em class="c-teal">multiplicando</em>',
        "¿Por qué pasa esto? Porque casi todo crece multiplicando, no sumando. Imagina algo que vale cien euros y crece un diez por ciento cada año. Para pasar de cien a doscientos necesita unos siete años. Siete años seguidos empezando por uno.",
        row(pill("100 €", "sand", c="cien euros", lg=True), pill("+10 % al año", "teal", c="diez por ciento", lg=True)) +
        big("≈ 7,3 años", c="siete años", cls="c-teal", style="text-align:center;margin-top:50px") +
        note("de 100 a 200: todo ese tiempo empieza por 1", c="empezando por uno"),
        sub="Ejemplo ilustrativo al 10 % anual"),
    esc('Cada vez <em class="c-orange">más rápido</em>',
        "Pero luego todo va más deprisa. De doscientos a trescientos tarda unos cuatro años. De trescientos a cuatrocientos, unos tres. Y de novecientos a mil, solo un año. Al llegar a mil vuelve a empezar por uno, y otra vez se queda ahí unos siete años.",
        bars(("De 100 a 200", "teal", 100, "7,3 años", "trescientos tarda"),
             ("De 200 a 300", "navy", 58, "4,3 años", "unos cuatro"),
             ("De 300 a 400", "navy", 42, "3 años", "unos tres"),
             ("De 900 a 1.000", "orange", 15, "1,1 años", "solo un año")) +
        note("Y al llegar a 1.000, otra vez empieza por 1", c="vuelve a empezar"),
        sub="Crecimiento del 10 % anual · ejemplo ilustrativo"),
    esc('La cuenta <em class="c-teal">cuadra</em>',
        "Si lo sumas todo, de cien a mil tarda unos veinticuatro años. Y más de siete de esos años los pasa empezando por uno. Es decir, un treinta por ciento del tiempo. Justo lo que dice la ley de Benford.",
        bars(("De 100 a 1.000", "navy", 100, "≈ 24 años", "veinticuatro"),
             ("Empezando por 1", "teal", 30, "≈ 7,3 años", "más de siete")) +
        big("30 %", c="treinta por ciento", cls="c-teal", style="text-align:center;margin-top:40px") +
        note("del tiempo empieza por 1", c="justo lo que dice"),
        sub="Ejemplo ilustrativo al 10 % anual"),
    esc('Dónde se <em class="c-navy">cumple</em>',
        "Por eso aparece en la población de las ciudades, en los precios, en las cotizaciones o en los importes de las facturas: datos que crecen y que van de unos pocos a muchos miles. Ojo, no funciona con números asignados, como un DNI o un teléfono.",
        row(pill("Poblaciones", "teal", c="población", lg=True), pill("Precios", "teal", c="los precios", lg=True), style="gap:20px") +
        row(pill("Cotizaciones", "navy", c="cotizaciones", lg=True), pill("Facturas", "navy", c="facturas", lg=True), style="gap:20px;margin-top:24px") +
        row(pill("DNI o teléfonos: no", "orange", c="no funciona", lg=True), style="margin-top:50px")),
    esc('Cómo pillaron al <em class="c-orange">tramposo</em>',
        "Y aquí viene lo mejor. Cuando alguien se inventa números, suele repartirlos demasiado por igual. En 1993, un responsable de la Tesorería del estado de Arizona hizo veintitrés cheques a un proveedor que no existía, por casi dos millones de dólares. Más del noventa por ciento empezaban por siete, ocho o nueve. Justo al revés de lo que dice Benford. Lo condenaron por fraude.",
        row(pill("1993 · Arizona", "sand", c="en 1993", lg=True)) +
        row(card("Cheques falsos", "23", "navy", c="veintitrés", val=True, style="min-width:300px"),
            card("Importe", "≈ 2 M$", "orange", c="dos millones", val=True, style="min-width:300px"), style="gap:24px;margin-top:40px") +
        big("&gt; 90 %", c="noventa por ciento", cls="c-orange", style="text-align:center;margin-top:40px") +
        note("empezaban por 7, 8 o 9", c="siete, ocho o nueve"),
        sub="Caso documentado por Mark Nigrini (Journal of Accountancy, 1999)"),
    esc('Lo usan auditores y <em class="c-teal">Hacienda</em>',
        "Por eso muchos auditores y agencias tributarias usan este test para decidir qué cuentas revisar. Incluso se aplicó a los datos de déficit que los países mandaban a la Unión Europea: entre los del euro, los de Grecia eran los que más se desviaban. Eso sí, no demuestra un fraude. Solo te dice dónde mirar.",
        steps(("1", "Auditores y Hacienda", "Para elegir qué cuentas revisar", "teal", "auditores"),
              ("2", "Datos de déficit de la UE", "Grecia, la que más se desviaba del euro", "navy", "grecia"),
              ("!", "No es una prueba", "Solo te dice dónde mirar", "orange", "no demuestra")),
        sub="Rauch y otros, German Economic Review (2011)"),
    final('Los números de verdad no se reparten por igual. Por eso los <em class="c-orange">inventados</em> se notan.',
          "Los números de verdad no se reparten por igual. Y precisamente por eso, los inventados se notan.",
          "Ley de Benford: P(1) = log₁₀ 2 ≈ 30,1 %. Caso Arizona (1993): M. Nigrini, Journal of Accountancy (1999). Grecia: Rauch y otros, German Economic Review (2011). Ejemplos ilustrativos al 10 %."),
], """
¿Sabías que casi 1 de cada 3 números de la vida real empieza por 1? 🤯

Se llama ley de Benford. Como casi todo crece multiplicando, una cifra tarda mucho en pasar de 100 a 200 (unos 7 años al 10 % anual) y muy poco en pasar de 900 a 1.000. Por eso el 1 aparece un 30 % de las veces y el 9, menos de un 5 %.

Y por eso se usa para cazar cuentas inventadas: en 1993, en Arizona, 23 cheques falsos por casi 2 millones de dólares empezaban casi todos por 7, 8 o 9.

Guárdalo y compártelo con quien crea que los números salen al azar 📌

Contenido educativo, no es recomendación de inversión.

#finanzaspersonales #leydebenford #inversion #educacionfinanciera #loquenadietecuenta
""")

# ───────────── 7-3-2027 · fondo · EBITDA, EBIT o FCF
guardar("2027-03-07_fondo_ebitda-ebit-fcf", "fondo", 'EBITDA, EBIT o <span class="c-teal">FCF</span>', "EBITDA, EBIT o FCF", [
    hook("Una empresa dice que gana cien mil euros. Otra, que gana setenta mil. Y una tercera, que solo genera veinte mil. Y son la misma empresa. ¿Cuál es la cifra buena?",
         big("100.000 €", t="0", cls="c-teal", style="text-align:center") +
         big("70.000 €", c="setenta mil", cls="c-navy", style="text-align:center;margin-top:20px") +
         big("20.000 €", c="veinte mil", cls="c-orange", style="text-align:center;margin-top:20px") +
         q('Y son la <em class="c-orange">misma</em> empresa', c="misma empresa")),
    portada("fondo", 'EBITDA, EBIT o <em class="c-teal">FCF</em>',
            "Hoy, en finanzas a fondo: EBITDA, EBIT y flujo de caja libre. Qué mide cada uno y cuál mirar."),
    esc('Café <em class="c-navy">Lumen</em>',
        "Volvamos a nuestra cafetería inventada, Café Lumen. Vende quinientos mil euros al año. Después de pagar el café, los sueldos y el alquiler, le quedan cien mil. Ese es su EBITDA: el beneficio antes de intereses, impuestos, depreciaciones y amortizaciones.",
        bars(("Ventas", "sand", 100, "500.000 €", "quinientos mil"),
             ("Costes", "navy", 80, "−400.000 €", "los sueldos"),
             ("EBITDA", "teal", 20, "100.000 €", "ese es su ebitda")),
        sub="Ejemplo ilustrativo"),
    esc('1 · EBITDA: lo que da el <em class="c-teal">negocio</em>',
        "El EBITDA te dice cuánto genera el negocio en sí, sin mirar cómo se financia ni lo que gastó en máquinas. Por eso sirve para comparar empresas parecidas. Pero tiene una trampa: hace como si las máquinas no se gastaran nunca.",
        card("EBITDA", "Lo que genera el negocio, antes de deuda, impuestos y desgaste", "teal", c="en sí") +
        row(pill("Sirve para comparar", "teal", c="comparar", lg=True), pill("Ignora el desgaste", "orange", c="una trampa", lg=True), style="margin-top:40px;gap:20px")),
    esc('2 · EBIT: cuenta el <em class="c-navy">desgaste</em>',
        "La cafetera de Café Lumen costó ciento cincuenta mil euros y dura cinco años. Cada año pierde treinta mil de valor: eso es la amortización. Si la restas, el EBIT, el beneficio de explotación, queda en setenta mil. Es una cifra más honesta: las cafeteras se gastan.",
        bars(("EBITDA", "teal", 100, "100.000 €", "ciento cincuenta"),
             ("Amortización", "orange", 30, "−30.000 €", "treinta mil"),
             ("EBIT", "navy", 70, "70.000 €", "queda en setenta")),
        sub="Cafetera de 150.000 € a 5 años · ejemplo ilustrativo"),
    esc('3 · FCF: el dinero que <em class="c-orange">sobra</em>',
        "Y el flujo de caja libre es el dinero que de verdad queda. Al EBITDA le restas los impuestos, el dinero que se queda atascado en existencias y cobros pendientes, y lo que gastas este año en máquinas nuevas. A Café Lumen, de cien mil le quedan veinte mil.",
        bars(("EBITDA", "teal", 100, "100.000 €", "le restas"),
             ("Impuestos", "sand", 15, "−15.000 €", "los impuestos"),
             ("Circulante", "sand", 15, "−15.000 €", "atascado"),
             ("Inversión", "orange", 50, "−50.000 €", "máquinas nuevas"),
             ("FCF", "navy", 20, "20.000 €", "veinte mil")),
        sub="Ejemplo ilustrativo"),
    esc('El aviso de <em class="c-orange">Buffett</em>',
        "Warren Buffett lo dijo con mucha gracia en su carta a los accionistas del año 2000. Ante las empresas que solo presumen de EBITDA, se preguntaba si sus directivos creen que el ratoncito Pérez paga las inversiones.",
        card("Warren Buffett · carta de 2000", "«¿Creen que el ratoncito Pérez paga las inversiones?»", "navy", c="ratoncito") +
        note("Las máquinas se pagan con dinero de verdad", c="paga las inversiones", style="margin-top:40px"),
        sub="Carta a los accionistas de Berkshire Hathaway (2000), traducción libre"),
    esc('¿Cuál <em class="c-teal">miro</em>?',
        "Entonces, ¿cuál miras? El EBITDA, para comparar negocios parecidos. El EBIT, para saber cuánto gana de verdad después del desgaste. Y el flujo de caja libre, para saber cuánto dinero puede repartir, devolver deuda o reinvertir. Si una empresa tiene mucho EBITDA y nada de caja, pregúntate dónde se va el dinero.",
        steps(("1", "EBITDA", "Para comparar negocios parecidos", "teal", "para comparar"),
              ("2", "EBIT", "Lo que gana tras el desgaste", "navy", "el desgaste"),
              ("3", "FCF", "El dinero que puede repartir o reinvertir", "ink", "puede repartir"),
              ("!", "Mucho EBITDA y nada de caja", "¿Dónde se va el dinero?", "orange", "nada de caja"))),
    final('El EBITDA dice lo que <em class="c-teal">podría</em> ganar. La caja, lo que <em class="c-orange">de verdad</em> queda.',
          "El EBITDA te dice lo que el negocio podría ganar. La caja, lo que de verdad queda.",
          "Ejemplo ilustrativo (Café Lumen). Cita: carta de Warren Buffett a los accionistas de Berkshire Hathaway (2000)."),
], """
La misma empresa puede «ganar» 100.000 €, 70.000 € o 20.000 €. ¿Cuál es la cifra buena? 🧮

🔸 EBITDA → lo que genera el negocio, antes de deuda, impuestos y desgaste. Sirve para comparar.
🔹 EBIT → descuenta el desgaste de las máquinas (la amortización).
🔸 FCF → el dinero que de verdad sobra después de impuestos, circulante e inversiones.

Como decía Buffett, las máquinas no las paga el ratoncito Pérez.

Guárdalo para repasar 📌

Contenido educativo, no es recomendación de inversión.

#finanzas #analisisfundamental #inversion #educacionfinanciera #finanzasafondo
""")

# ───────────── 9-3-2027 · nadie · Intereses de la hipoteca los primeros años
guardar("2027-03-09_nadie_intereses-hipoteca", "nadie", NADIE, "Los intereses de tu hipoteca", [
    hook("Llevas diez años pagando tu hipoteca. Has pagado más de cien mil euros. Y todavía debes ciento cincuenta y dos mil de los doscientos mil que pediste. ¿Dónde ha ido tu dinero?",
         big("10 años", t="0", cls="c-orange", style="text-align:center") +
         row(pill("Pagado: 101.185 €", "sand", c="más de cien mil", lg=True), style="margin-top:40px") +
         row(pill("Aún debes: 152.040 €", "orange", c="todavía debes", lg=True), style="margin-top:24px") +
         q('¿Dónde ha ido tu <em class="c-orange">dinero</em>?', c="donde ha ido")),
    portada("nadie", 'Los intereses de tu <em class="c-orange">hipoteca</em>',
            "Esto es lo que nadie te cuenta sobre los intereses de tu hipoteca."),
    esc('La <em class="c-navy">hipoteca</em> del ejemplo',
        "Imagina una hipoteca de doscientos mil euros a treinta años, a un tres por ciento fijo, que es más o menos el tipo medio de las nuevas hipotecas en España. La cuota sale de unos ochocientos cuarenta y tres euros al mes. Siempre la misma. Pero por dentro cambia muchísimo.",
        row(card("Préstamo", "200.000 €", "navy", c="doscientos mil", val=True, style="min-width:300px"),
            card("Plazo", "30 años", "", c="treinta años", val=True, style="min-width:300px"), style="gap:24px") +
        row(card("Tipo fijo", "3 %", "teal", c="tres por ciento", val=True, style="min-width:300px"),
            card("Cuota", "843 €/mes", "orange", c="ochocientos cuarenta", val=True, style="min-width:300px"), style="gap:24px;margin-top:24px"),
        sub="Ejemplo ilustrativo · tipo medio en España ≈ 3 % (INE, sept. 2026)"),
    esc('La primera <em class="c-orange">cuota</em>',
        "Fíjate en la primera cuota. De esos ochocientos cuarenta y tres euros, quinientos son intereses para el banco. Solo trescientos cuarenta y tres bajan tu deuda. Casi el sesenta por ciento de lo que pagas no reduce lo que debes.",
        bars(("Intereses", "orange", 100, "500 €", "quinientos"),
             ("Baja tu deuda", "teal", 69, "343 €", "trescientos cuarenta y tres")) +
        big("≈ 60 %", c="sesenta por ciento", cls="c-orange", style="text-align:center;margin-top:40px") +
        note("de la primera cuota son intereses", c="no reduce"),
        sub="Sistema de amortización francés · ejemplo ilustrativo"),
    esc('¿Por qué <em class="c-navy">pasa</em>?',
        "¿Por qué? Porque los intereses se calculan sobre lo que todavía debes. Al principio debes casi todo, así que pagas muchos intereses. Con los años la deuda baja, los intereses también, y cada vez más parte de la cuota va a devolver el préstamo. Es el sistema de amortización francés, el habitual en España.",
        cols(("500 €", "orange", 100, "Año 1", "debes casi todo"), ("394 €", "orange", 79, "Año 10", "la deuda baja"), ("237 €", "orange", 47, "Año 20", "los intereses también"), ("2 €", "orange", 1, "Último", "cada vez más"), h=460, w=180) +
        note("Intereses de la cuota (1.er mes de cada año)", c="amortizacion frances", style="margin-top:70px"),
        sub="Ejemplo ilustrativo"),
    esc('El punto de <em class="c-teal">cruce</em>',
        "En esta hipoteca, hasta el séptimo año no empiezas a devolver más préstamo que intereses. Y en los primeros diez años pagas más de la mitad de todos los intereses de la hipoteca: unos cincuenta y tres mil euros de un total de ciento tres mil.",
        row(pill("Año 7: cruce", "teal", c="séptimo año", lg=True)) +
        bars(("10 primeros años", "orange", 100, "53.225 €", "primeros diez"),
             ("20 años restantes", "sand", 95, "50.330 €", "ciento tres mil"), style="margin-top:40px") +
        note("Más de la mitad de los intereses, en el primer tercio", c="más de la mitad"),
        sub="Ejemplo ilustrativo · intereses totales ≈ 103.555 €"),
    esc('Por eso amortizar <em class="c-teal">pronto</em> rinde más',
        "Por eso, si un día te sobra dinero y decides amortizar, cuanto antes lo hagas, más intereses te ahorras, porque ese dinero deja de generar intereses todos los años que quedan. Eso sí: mira antes si tu banco cobra comisión por amortizar, y no te quedes sin colchón para imprevistos.",
        steps(("1", "Cuanto antes, más ahorro", "Ese dinero deja de generar intereses", "teal", "cuanto antes"),
              ("2", "Mira la comisión", "Algunos bancos cobran por amortizar", "navy", "comisión"),
              ("3", "Guarda un colchón", "Para imprevistos", "orange", "colchón"))),
    final('Al principio, tu hipoteca paga sobre todo <em class="c-orange">al banco</em>. Al final, a ti.',
          "Al principio, tu hipoteca paga sobre todo al banco. Al final, te paga a ti.",
          "Ejemplo ilustrativo: 200.000 € a 30 años al 3 % fijo (cuota francesa). Tipo medio de las nuevas hipotecas sobre vivienda ≈ 3 %: INE, septiembre de 2026."),
], """
Llevas 10 años pagando tu hipoteca, has pagado más de 100.000 €… y aún debes 152.000 de los 200.000 que pediste 😳

En una hipoteca de 200.000 € a 30 años al 3 %, de la primera cuota (843 €) 500 € son intereses. Hasta el séptimo año no devuelves más préstamo que intereses, y en los primeros 10 años pagas más de la mitad de todos los intereses.

Por eso, si decides amortizar, cuanto antes mejor (mira antes la comisión y guarda un colchón).

Guárdalo y compártelo con quien esté a punto de firmar una hipoteca 📌

Contenido educativo, no es recomendación de inversión.

#finanzaspersonales #hipoteca #inversion #educacionfinanciera #loquenadietecuenta
""")

# ───────────── 11-3-2027 · bolsa · El PER y los múltiplos básicos
guardar("2027-03-11_bolsa_per-multiplos", "bolsa", 'El <span class="c-teal">PER</span>', "El PER: ¿cara o barata?", [
    hook("Una acción cuesta diez euros y otra cuesta cien. ¿Cuál es más cara? Seguramente piensas que la de cien. Pues puede que no. Con una sola división lo sabes.",
         row(pill("10 €", "teal", t="0", lg=True), pill("100 €", "orange", t="0.3", lg=True), style="gap:40px") +
         q('¿Cuál es más <em class="c-orange">cara</em>?', c="cual es mas cara") +
         note("Spoiler: puede que no la que crees", c="puede que no", style="margin-top:30px;color:#cfcabd")),
    portada("bolsa", 'El PER: ¿cara o <em class="c-teal">barata</em>?',
            "Hoy, en la serie de bolsa: el PER. Cómo saber si una acción está cara o barata."),
    esc('El precio solo no dice <em class="c-orange">nada</em>',
        "El precio de una acción, por sí solo, no te dice nada. Lo importante es cuánto pagas por cada euro que gana la empresa. Igual que con un piso: no es lo mismo pagar cien mil euros por uno que se alquila por cien al mes que por uno que se alquila por quinientos.",
        row(card("Piso A", "100.000 € · alquiler 100 €/mes", "orange", c="cien al mes", style="min-width:440px")) +
        row(card("Piso B", "100.000 € · alquiler 500 €/mes", "teal", c="quinientos", style="min-width:440px"), style="margin-top:24px") +
        note("Mismo precio, muy distinto negocio", c="no es lo mismo", style="margin-top:40px")),
    esc('La <em class="c-teal">división</em>',
        "El PER es precio entre beneficio. Coges el precio de la acción y lo divides entre el beneficio que le toca a cada acción en un año. Si una acción vale veinte euros y la empresa gana dos euros por acción, su PER es diez.",
        card("PER", "Precio ÷ beneficio por acción", "teal", c="precio entre beneficio") +
        big("20 € ÷ 2 € = 10", c="su per es diez", cls="c-navy", style="text-align:center;margin-top:50px;font-size:80px")),
    esc('Qué <em class="c-navy">significa</em>',
        "Un PER de diez quiere decir que pagas diez veces lo que la empresa gana en un año. Dicho fácil: si el beneficio no cambiara, tardarías diez años en recuperar lo que pagaste. Con un PER de cuarenta, tardarías cuarenta.",
        bars(("PER 10", "teal", 25, "10 años", "un per de diez"),
             ("PER 40", "orange", 100, "40 años", "un per de cuarenta")) +
        note("Años para recuperar tu dinero si el beneficio no cambiara", c="tardarías diez"),
        sub="Simplificación: el beneficio real sube y baja"),
    esc('Volvamos a la <em class="c-orange">pregunta</em>',
        "Volvamos a la pregunta del principio. La acción de diez euros gana veinticinco céntimos por acción: su PER es cuarenta. La de cien euros gana diez euros por acción: su PER es diez. La barata era la de cien.",
        row(card("Acción de 10 €", "Gana 0,25 € · PER 40", "orange", c="veinticinco céntimos", style="min-width:440px")) +
        row(card("Acción de 100 €", "Gana 10 € · PER 10", "teal", c="gana diez euros", style="min-width:440px"), style="margin-top:24px") +
        row(pill("La «barata» era la de 100 €", "teal", c="la barata", lg=True), style="margin-top:40px"),
        sub="Ejemplo ilustrativo"),
    esc('Un PER alto no siempre es <em class="c-navy">caro</em>',
        "Ojo, un PER alto no siempre es malo. Si los beneficios van a crecer mucho, puede tener sentido pagar más hoy. Y un PER muy bajo a veces es una trampa: el mercado espera que los beneficios caigan. Por eso el PER se compara siempre con empresas del mismo sector y con su propia historia.",
        steps(("1", "PER alto", "Puede tener sentido si va a crecer mucho", "navy", "un per alto"),
              ("2", "PER muy bajo", "A veces es una trampa", "orange", "muy bajo"),
              ("3", "Compara bien", "Con su sector y con su propia historia", "teal", "se compara"))),
    esc('Sus <em class="c-teal">primos</em>',
        "El PER tiene primos que siguen la misma idea. El precio entre ventas, para empresas que todavía no ganan dinero. Y el precio entre valor en libros, muy usado en bancos. Siempre es lo mismo: cuánto pagas por cada euro de algo.",
        row(pill("Precio / ventas", "navy", c="entre ventas", lg=True)) +
        row(pill("Precio / valor en libros", "navy", c="valor en libros", lg=True), style="margin-top:24px") +
        note("Cuánto pagas por cada euro de algo", c="cuánto pagas", style="margin-top:50px")),
    final('No mires cuánto cuesta una acción. Mira cuánto pagas por lo que <em class="c-teal">gana</em>.',
          "No mires cuánto cuesta una acción. Mira cuánto pagas por lo que gana.",
          "Ejemplos ilustrativos."),
], """
Una acción vale 10 € y otra 100 €. ¿Cuál es más cara? 🤔 Puede que no la que crees.

El PER es precio ÷ beneficio por acción. Te dice cuántas veces pagas lo que la empresa gana en un año. Una acción de 10 € que gana 0,25 € tiene un PER de 40; una de 100 € que gana 10 €, un PER de 10.

Ojo: un PER alto no siempre es caro, ni uno bajo siempre es una ganga. Compáralo con su sector y con su historia.

Guárdalo y compártelo con quien mire solo el precio de las acciones 📌

Contenido educativo, no es recomendación de inversión.

#finanzaspersonales #bolsa #per #educacionfinanciera #inversion
""")

# ───────────── 14-3-2027 · fondo · Un LBO paso a paso (solo si queda saldo de ElevenLabs)
if "lbo" in sys.argv:
    guardar("2027-03-14_fondo_lbo", "fondo", 'Un <span class="c-teal">LBO</span> paso a paso', "Un LBO paso a paso", [
        hook("Un fondo pone treinta y dos millones de euros. Cinco años después recupera ochenta y cuatro. Casi multiplica su dinero por tres sin que la empresa haya duplicado su beneficio. ¿Cómo?",
             big("32 M€", t="0", cls="c-navy", style="text-align:center") +
             note("se convierten en", t="0.3", style="margin:20px 0;color:#cfcabd") +
             big("84 M€", c="ochenta y cuatro", cls="c-teal", style="text-align:center;margin-top:20px") +
             q('¿<em class="c-orange">Cómo</em>?', c="como")),
        portada("fondo", 'Un <em class="c-teal">LBO</em> paso a paso',
                "Hoy, en finanzas a fondo: un LBO paso a paso. Comprar una empresa con deuda."),
        esc('1 · La <em class="c-navy">compra</em>',
            "Un fondo de private equity compra una empresa que gana diez millones de EBITDA al año. Paga ocho veces esa cifra: ochenta millones. Pero solo pone treinta y dos de su bolsillo. Los otros cuarenta y ocho los pide prestados. Eso es un LBO: una compra apalancada.",
            row(card("EBITDA", "10 M€", "", c="diez millones", val=True, style="min-width:300px"),
                card("Precio (8×)", "80 M€", "navy", c="ochenta millones", val=True, style="min-width:300px"), style="gap:24px") +
            bars(("Fondo", "teal", 40, "32 M€", "treinta y dos"), ("Deuda", "orange", 60, "48 M€", "cuarenta y ocho"), style="margin-top:40px"),
            sub="Ejemplo ilustrativo"),
        esc('2 · La deuda la paga la <em class="c-orange">empresa</em>',
            "El truco es que esa deuda no la devuelve el fondo: la devuelve la propia empresa, con el dinero que genera cada año. En cinco años, la empresa paga intereses y además devuelve veintiocho millones. La deuda baja de cuarenta y ocho a veinte.",
            bars(("Deuda al comprar", "orange", 100, "48 M€", "no la devuelve"), ("Deuda a 5 años", "orange", 42, "20 M€", "de cuarenta y ocho a veinte")) +
            row(pill("Devuelto: 28 M€", "teal", c="veintiocho", lg=True), style="margin-top:40px"),
            sub="Ejemplo ilustrativo"),
        esc('3 · El negocio <em class="c-teal">crece</em>',
            "Mientras tanto, el fondo mejora el negocio y el EBITDA sube de diez a trece millones. Si vende al mismo múltiplo, ocho veces, la empresa vale ciento cuatro millones.",
            bars(("EBITDA año 0", "sand", 77, "10 M€", "de diez"), ("EBITDA año 5", "teal", 100, "13 M€", "a trece")) +
            big("13 × 8 = 104 M€", c="ciento cuatro", cls="c-navy", style="text-align:center;margin-top:50px;font-size:80px"),
            sub="Ejemplo ilustrativo"),
        esc('4 · La <em class="c-teal">salida</em>',
            "Al vender, primero se devuelven los veinte millones que quedan de deuda. Lo que sobra, ochenta y cuatro millones, es para el fondo. Puso treinta y dos y se lleva ochenta y cuatro.",
            bars(("Precio de venta", "navy", 100, "104 M€", "al vender"), ("Deuda pendiente", "orange", 19, "−20 M€", "veinte millones"), ("Para el fondo", "teal", 81, "84 M€", "lo que sobra")),
            sub="Ejemplo ilustrativo"),
        esc('MOIC e <em class="c-navy">IRR</em>',
            "Esto se mide con dos números. El MOIC, cuántas veces multiplicas el dinero: ochenta y cuatro entre treinta y dos, dos coma seis veces. Y la IRR, la rentabilidad anual equivalente: en cinco años, un veintiuno por ciento al año.",
            row(card("MOIC", "2,6×", "teal", c="cuántas veces", val=True, style="min-width:300px"),
                card("IRR", "≈ 21 %", "navy", c="veintiuno", val=True, style="min-width:300px"), style="gap:24px") +
            note("84 ÷ 32 ≈ 2,6 · en 5 años ≈ 21 % anual", c="ochenta y cuatro entre"),
            sub="Ejemplo ilustrativo"),
        esc('Las tres <em class="c-teal">palancas</em>',
            "Fíjate de dónde sale la ganancia. De tres sitios: el negocio crece, la empresa devuelve la deuda con su propio dinero, y a veces se vende a un múltiplo más alto que el de compra. Aquí no hizo falta la tercera.",
            steps(("1", "Crecer", "El EBITDA sube", "teal", "el negocio crece"),
                  ("2", "Pagar deuda", "Con el dinero de la propia empresa", "navy", "devuelve la deuda"),
                  ("3", "Múltiplo", "Vender más caro de lo que se compró", "ink", "múltiplo más alto"))),
        esc('Y si sale <em class="c-orange">mal</em>',
            "Pero la deuda corta por los dos lados. Si el EBITDA cae a ocho millones y la empresa solo consigue bajar la deuda a treinta y cinco, al vender a ocho veces valdría sesenta y cuatro. Quitando la deuda, al fondo le quedan veintinueve. Menos de lo que puso.",
            bars(("Valor de venta", "navy", 100, "64 M€", "sesenta y cuatro"), ("Deuda pendiente", "orange", 55, "−35 M€", "treinta y cinco"), ("Para el fondo", "orange", 45, "29 M€", "veintinueve")) +
            row(pill("Pierde dinero", "orange", c="menos de lo que puso", lg=True), style="margin-top:40px"),
            sub="Ejemplo ilustrativo"),
        final('La deuda <em class="c-teal">multiplica</em> lo que pasa. Lo bueno y lo <em class="c-orange">malo</em>.',
              "La deuda no crea valor por sí sola. Multiplica lo que pasa. Lo bueno y lo malo.",
              "Ejemplo ilustrativo y simplificado (sin comisiones ni impuestos)."),
    ], """
Un fondo pone 32 millones y 5 años después recupera 84. ¿Cómo? 💼

Así funciona un LBO (compra apalancada):
1️⃣ Compra una empresa con poco dinero propio y mucha deuda.
2️⃣ La deuda la devuelve la propia empresa con lo que genera.
3️⃣ Si el negocio crece, al vender todo lo que sobra tras pagar la deuda es para el fondo.

Resultado: MOIC 2,6× e IRR ≈ 21 % al año. Pero si el negocio va mal, la misma deuda puede hacer que pierda dinero.

Guárdalo para repasar 📌

Contenido educativo, no es recomendación de inversión.

#finanzas #privateequity #inversion #educacionfinanciera #finanzasafondo
""")
