# Reel urgente: bolsa de EE. UU. casi 24 h · ejecutar desde la raíz: python3 engine/lotes/2026-12-bolsa-23h.py
import sys
sys.path.insert(0, "engine")
from nuevo import *

HB = "#finanzaspersonales #bolsa #educacionfinanciera #inversion"

guardar("2026-12-06_bolsa_bolsa-23-horas", "bolsa", 'La bolsa, casi <span class="c-teal">24 horas</span>', "La bolsa de EE. UU., abierta casi 24 horas", [
 hook("¿Sabías que desde el lunes vas a poder comprar acciones de Apple a las cuatro de la madrugada? No es una broma. La bolsa de Estados Unidos está a punto de cambiar su horario.",
      big("04:00", t=0, cls="c-orange", style="text-align:center") + note("de la madrugada", t=0.3) + row(pill("Comprar Apple", "sand", c="acciones de apple", lg=True), style="margin-top:40px") + q('¿Es <em class="c-teal">broma</em>?', c="no es una broma")),
 portada("bolsa", 'La bolsa de EE. UU., abierta casi <em class="c-teal">24 horas</em>', "Hoy, en finanzas desde cero: la bolsa americana, abierta casi veinticuatro horas."),
 esc('Hasta <em class="c-navy">ahora</em>', "Hasta ahora, la sesión normal de Wall Street va de nueve y media de la mañana a cuatro de la tarde, hora de Nueva York. Desde España, de tres y media de la tarde a diez de la noche. Antes y después hay sesiones ampliadas, pero de madrugada, todo cerrado.",
     card("Sesión normal · hora de Nueva York", "9:30 → 16:00", "navy", c="nueva york", val=True) + card("Desde España", "15:30 → 22:00", "teal", c="desde españa", val=True, style="margin-top:30px;width:100%") + row(pill("De madrugada: cerrado", "orange", c="todo cerrado", lg=True), style="margin-top:40px"), sub="Horario de invierno"),
 esc('Qué <em class="c-teal">cambia</em>', "Ahora, el Nasdaq, uno de los dos grandes mercados de Estados Unidos, pasa a negociar veintitrés horas al día, de lunes a viernes. Y también NYSE Arca, una de las bolsas de Nueva York. La fecha prevista es el domingo 6 de diciembre a las nueve de la noche de Nueva York. En España, las tres de la madrugada del lunes. Eso sí, si los sistemas de datos y de liquidación están listos a tiempo.",
     big("23 h / 5 días", c="veintitrés horas", cls="c-teal", style="text-align:center") + row(pill("Nasdaq", "navy", c="el nasdaq", lg=True), pill("NYSE Arca", "navy", c="nyse arca", lg=True), style="margin-top:30px") + card("Inicio previsto", "Lunes 7 dic · 03:00 (España)", "navy", c="las tres de la madrugada", val=True, style="margin-top:40px;width:100%") + note("Si los sistemas están listos a tiempo", c="listos a tiempo")),
 esc('El nuevo horario, <em class="c-navy">en España</em>', "Así queda en hora de España. De tres de la madrugada a diez de la mañana, la nueva sesión nocturna. De diez a tres y media, la sesión previa a la apertura. De tres y media a diez de la noche, la sesión normal. De diez a dos, la sesión de después del cierre. Y de dos a tres, una hora de pausa. El fin de semana, cerrado.",
     steps(("1", "03:00 → 10:00", "Sesión nocturna (nueva)", "teal", "nueva sesión nocturna"), ("2", "10:00 → 15:30", "Antes de la apertura", "navy", "de diez a tres"), ("3", "15:30 → 22:00", "Sesión normal", "ink", "la sesión normal"), ("4", "22:00 → 02:00", "Después del cierre", "navy", "de diez a dos"), ("5", "02:00 → 03:00", "Pausa de una hora", "orange", "hora de pausa")), sub="Hora peninsular · horario de invierno", layout="stage top"),
 esc('¿Por qué <em class="c-teal">de noche</em>?', "¿Y por qué de noche? Porque el mundo no duerme a la vez. Cuando en Nueva York es de madrugada, en Tokio, Seúl o Hong Kong es pleno día. Y muchos inversores asiáticos quieren comprar acciones americanas en su horario. De hecho, son buena parte de los que ya operan de noche.",
     row(pill("Tokio", "teal", c="tokio", lg=True), pill("Seúl", "teal", c="seúl", lg=True), pill("Hong Kong", "teal", c="hong kong", lg=True)) + card("Nueva York: madrugada", "Asia: pleno día", "navy", c="pleno día", style="margin-top:40px;width:100%") + note("Inversores asiáticos, en su horario", c="inversores asiáticos")),
 esc('Pero <em class="c-orange">ojo</em>', "Pero ojo. Imagina un mercadillo a las cuatro de la madrugada: pocos puestos y pocos compradores. Con las acciones pasa igual. De noche habrá menos gente, menos liquidez, y más diferencia entre el precio al que puedes comprar y el precio al que puedes vender. Esa diferencia se llama horquilla. Y la pagas tú.",
     row(card("De día", "Compra 100,05 · Venta 99,95", "teal", c="pasa igual", style="min-width:420px"), card("De noche", "Compra 100,50 · Venta 99,50", "orange", c="menos liquidez", style="min-width:420px"), style="gap:30px") + row(pill("Horquilla: la pagas tú", "orange", c="la pagas tú", lg=True), style="margin-top:40px"), sub="Ejemplo ilustrativo"),
 esc('¿Y a <em class="c-navy">ti</em> qué te cambia?', "¿Y a ti, qué te cambia? Primero, la mayor parte del dinero seguirá moviéndose en el horario normal. Segundo, no todos los brókers lo van a ofrecer desde el primer día. Y tercero, si inviertes a largo plazo, casi nada: no necesitas comprar a las cuatro de la madrugada.",
     steps(("1", "El volumen seguirá de día", "En el horario normal", "navy", "seguirá moviéndose"), ("2", "No todos los brókers", "Al menos, no desde el primer día", "orange", "no todos los brókers"), ("3", "A largo plazo, casi nada", "No hace falta madrugar", "teal", "a largo plazo"))),
 final('Que la bolsa no cierre no significa que tú tengas que estar <em class="c-teal">despierto</em>.', "Que la bolsa no cierre no significa que tú tengas que estar despierto.", "Fuentes: Nasdaq (solicitud a la SEC, nov. 2026) y NYSE Arca (memorando RM-26-08, 10 nov. 2026). Fecha prevista, sujeta a los sistemas SIP y DTCC."),
], f"""
¿Sabías que desde el lunes vas a poder comprar acciones de Apple a las 4 de la madrugada? 🌙

El Nasdaq pasa a negociar 23 horas al día, de lunes a viernes. En hora de España:
🔸 03:00-10:00 → nueva sesión nocturna
🔹 10:00-15:30 → antes de la apertura
🔸 15:30-22:00 → sesión normal
🔹 22:00-02:00 → después del cierre
🔸 02:00-03:00 → pausa

Pero de noche habrá menos liquidez y horquillas más amplias. Y si inviertes a largo plazo, no hace falta madrugar.

Guárdalo y compártelo con quien invierta en bolsa americana 📌

{HB} #wallstreet""")
