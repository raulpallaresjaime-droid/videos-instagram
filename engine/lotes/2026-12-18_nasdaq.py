# Reel extra de actualidad (encargo del CEO, 13-12-2026): recomposición del Nasdaq-100, entra Anthropic.
# Uso desde la raíz del repo: python3 engine/lotes/2026-12-18_nasdaq.py
import sys
sys.path.insert(0, "engine")
from nuevo import *

guardar("2026-12-18_bolsa_nasdaq100-anthropic", "bolsa", 'El <span class="c-teal">Nasdaq-100</span>', "Anthropic entra en el Nasdaq-100", [
    hook("Este viernes, los fondos que copian al Nasdaq-100 van a comprar miles de millones de dólares en acciones de Anthropic. Y aun así, Anthropic entrará pesando alrededor de un uno por ciento. ¿Por qué tan poco?",
         big("18-12", t="0", cls="c-teal", style="text-align:center") +
         note("los fondos del Nasdaq-100 compran Anthropic", t="0.3", style="margin:20px 0;color:#cfcabd") +
         row(pill("≈ 1 %", "orange", c="uno por ciento", lg=True), style="margin-top:30px") +
         q('¿Por qué <em class="c-orange">tan poco</em>?', c="por que tan poco")),
    portada("bolsa", 'Anthropic entra en el <em class="c-teal">Nasdaq-100</em>',
            "Hoy, en la serie de bolsa: Anthropic entra en el Nasdaq-100. Y por qué casi no pesa… todavía."),
    esc('Qué es el <em class="c-teal">Nasdaq-100</em>',
        "El Nasdaq-100 es una lista con las cien mayores empresas que cotizan en el Nasdaq, sin contar los bancos. Cada diciembre se revisa: entran las que han crecido y salen las que se han quedado atrás. Y los fondos que lo copian tienen que comprar y vender a la vez.",
        row(pill("100 empresas", "navy", c="cien mayores", lg=True)) +
        row(pill("Sin bancos", "sand", c="sin contar", lg=True), style="margin-top:24px") +
        row(pill("Revisión cada diciembre", "teal", c="cada diciembre", lg=True), style="margin-top:24px") +
        note("Los fondos indexados compran y venden a la vez", c="tienen que comprar", style="margin-top:50px")),
    esc('Los cambios de <em class="c-orange">este año</em>',
        "Este año entran cinco: Anthropic, General Motors, Hilton, Kimberly-Clark y Medline. Y salen otras cinco: Alnylam, CoreWeave, DexCom, Microchip y Old Dominion. El cambio es oficial el lunes 21 de diciembre, así que los fondos compran al cierre del viernes 18.",
        row(col(pill("Entran", "teal", c="entran cinco", lg=True), pill("Anthropic", "sand", c="anthropic"), pill("General Motors", "sand", c="general motors"),
                pill("Hilton", "sand", c="hilton"), pill("Kimberly-Clark", "sand", c="kimberly"), pill("Medline", "sand", c="medline"), style="gap:16px"),
            col(pill("Salen", "orange", c="salen otras", lg=True), pill("Alnylam", "sand", c="alnylam"), pill("CoreWeave", "sand", c="coreweave"),
                pill("DexCom", "sand", c="dexcom"), pill("Microchip", "sand", c="microchip"), pill("Old Dominion", "sand", c="old dominion"), style="gap:16px"),
            style="gap:60px;align-items:flex-start") +
        note("Efectivo el lunes 21-12 · los fondos compran el viernes 18-12", c="lunes 21", style="margin-top:40px"),
        sub="Fuente: Nasdaq, 11-12-2026"),
    esc('Una entrada <em class="c-teal">exprés</em>',
        "Anthropic acaba de salir a bolsa, y antes habría tenido que esperar meses. Pero este año Nasdaq creó una regla nueva, la entrada rápida: si una empresa recién salida a bolsa está entre las cuarenta más grandes, puede entrar en pocas semanas. Es la misma regla por la que entró SpaceX en julio.",
        steps(("1", "Sale a bolsa", "Antes había que esperar meses", "navy", "salir a bolsa"),
              ("2", "Está entre las 40 mayores", "Por tamaño en bolsa", "teal", "cuarenta"),
              ("3", "Entra en pocas semanas", "Así entró SpaceX en julio", "orange", "pocas semanas")),
        sub="«Fast Entry», regla de Nasdaq de 2026"),
    esc('Por qué pesa <em class="c-orange">tan poco</em>',
        "En el índice, cada empresa pesa según su tamaño. Pero hay un límite: si menos de un tercio de sus acciones se pueden comprar en bolsa, solo cuenta como mucho tres veces el valor de esas acciones. Y en Anthropic, la mayoría siguen en manos de fundadores, empleados e inversores, que todavía no pueden venderlas.",
        card("La regla", "Menos de ⅓ en bolsa → cuenta como máximo 3 × lo que se puede comprar", "navy", c="hay un limite") +
        row(pill("Fundadores", "sand", c="fundadores"), pill("Empleados", "sand", c="empleados"), pill("Inversores", "sand", c="inversores"), style="margin-top:40px;gap:16px") +
        note("Acciones bloqueadas: todavía no se pueden vender", c="todavia no pueden", style="margin-top:30px")),
    esc('Hagamos la <em class="c-teal">cuenta</em>',
        "Imagina una empresa que vale mil euros, pero de la que solo se pueden comprar cincuenta euros en acciones. Tres veces cincuenta son ciento cincuenta. Para el índice, esa empresa no cuenta como mil, sino como ciento cincuenta. Por eso Anthropic entra con alrededor del uno por ciento.",
        bars(("Lo que vale", "navy", 100, "1.000 €", "vale mil"),
             ("Se puede comprar", "orange", 5, "50 €", "cincuenta euros"),
             ("Cuenta en el índice", "teal", 15, "150 €", "tres veces")) +
        row(pill("Anthropic: ≈ 1 % del índice", "teal", c="alrededor del uno", lg=True), style="margin-top:50px"),
        sub="Ejemplo ilustrativo"),
    esc('Irá <em class="c-teal">subiendo</em>',
        "Pero esto cambia con el tiempo. Cuando vencen los bloqueos, los antiguos dueños pueden vender, hay más acciones en bolsa y el peso sube. Le pasó a SpaceX: entró en julio con alrededor de un uno coma tres por ciento y, en la revisión de septiembre, pasó a casi un tres. Para Anthropic, la próxima oportunidad es la revisión de marzo.",
        bars(("SpaceX · julio", "navy", 46, "≈ 1,3 %", "entro en julio"),
             ("SpaceX · septiembre", "teal", 100, "≈ 2,8 %", "casi un tres")) +
        row(pill("Anthropic: próxima revisión en marzo", "orange", c="revision de marzo", lg=True), style="margin-top:50px"),
        sub="Datos aproximados"),
    esc('¿Y a ti en qué te <em class="c-navy">afecta</em>?',
        "¿Y a ti en qué te afecta? Si tienes un fondo o un ETF que copia el Nasdaq-100, desde el lunes ya tienes un poquito de Anthropic. Y si su peso sube, tendrás más sin hacer nada. Eso es lo bueno de un índice: se actualiza solo.",
        card("Tu fondo del Nasdaq-100", "Desde el 21-12 ya incluye un poco de Anthropic", "teal", c="ya tienes") +
        row(pill("Se actualiza solo", "navy", c="se actualiza solo", lg=True), style="margin-top:50px")),
    final('Un índice no te pide que elijas a los ganadores: los va metiendo <em class="c-teal">él solo</em>.',
          "Porque un índice no te pide que elijas a los ganadores. Los va metiendo él solo.",
          "Fuentes: Nasdaq (11-12-2026) y metodología del Nasdaq-100. Pesos: estimaciones de mercado (J.P. Morgan, LSEG); datos aproximados."),
], """
Hoy, al cierre, los fondos del Nasdaq-100 compran miles de millones en acciones de Anthropic… y aun así entra pesando alrededor del 1 % 🤔

El 21 de diciembre entran Anthropic, General Motors, Hilton, Kimberly-Clark y Medline, y salen Alnylam, CoreWeave, DexCom, Microchip y Old Dominion.

¿Por qué pesa tan poco? Porque casi todas sus acciones siguen bloqueadas, y el índice solo cuenta como máximo 3 veces lo que se puede comprar en bolsa. A SpaceX le pasó igual: entró con ≈1,3 % y en septiembre ya pesaba casi un 3 %.

Si tienes un fondo del Nasdaq-100, ya tienes un poquito de Anthropic, y tendrás más sin hacer nada.

Guárdalo y compártelo con quien tenga un fondo del Nasdaq 📌

Contenido educativo, no es recomendación de inversión.

#finanzaspersonales #bolsa #educacionfinanciera #inversion #nasdaq100
""")
