# Genera spec.json del episodio 15 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'tanques'

S = []
def sc(say, mood='inquietud', **kw):
    b = kw.pop('bg', FB)
    kw['bg'] = f"img/{b if has(b) else FB}.jpg"
    S.append(dict(say=say, mood=mood, **kw))

def timeline(items, title=None):
    ev = ''.join(f'<div class="e in" data-cue="{c}"><div class="d">{d}</div><div class="t">{t}</div></div>' for d, t, c in items)
    head = f'<div class="h3 dim in" data-t="0" style="margin-bottom:80px">{title}</div>' if title else ''
    return f'<div class="ov center">{head}<div class="tl">{ev}</div></div>'

T, I, M = 'tension', 'inquietud', 'melancolia'

# ======================= GANCHO =======================
sc("5 de julio de 1943, pasadas las dos de la madrugada. Los soldados alemanes esperan en sus carros la orden de atacar. Pero, de repente, el cielo se ilumina al otro lado. "
   "Es la artillería soviética, que dispara primero. Sabían exactamente cuándo y por dónde iban a atacar.", T,
   bg='artilleria', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">5 de julio de 1943 · madrugada</div><div class="big in" data-t="0.3" style="font-size:190px">Kursk</div>'
        '<div class="h2 red in tw" data-cue="sabian exactamente" style="margin-top:20px">Los estaban esperando</div></div>')
sc("Así empezó la batalla de Kursk, en el corazón de Rusia. Miles de carros de combate, millones de hombres y un objetivo para Hitler: recuperar la iniciativa en el este. "
   "Fue la última vez que lo intentó.", M,
   bg='artilleria', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 15</div>'
        '<div class="h1 in" data-cue="la batalla de kursk">Kursk</div>'
        '<div class="date in" data-cue="la ultima vez" style="margin-top:30px">La última ofensiva de Hitler en el este</div></div>')

# ======================= DESPUÉS DE STALINGRADO =======================
sc("Para entender Kursk hay que volver a febrero de 1943. En Stalingrado se había rendido el 6.º Ejército alemán. Unos 90.000 prisioneros caminaban hacia los campos soviéticos. "
   "Por primera vez, la Wehrmacht parecía vencible.", I,
   bg='stalingrado',
   html='<div class="ov left"><div class="date in" data-cue="febrero de 1943">Febrero de 1943</div><div class="h2 in tw" data-cue="en stalingrado">Stalingrado</div>'
        '<div class="h3 in" data-cue="unos 90.000 prisioneros">≈ 90.000 prisioneros</div><div class="h3 red in" data-cue="parecia vencible" style="margin-top:20px">La Wehrmacht, vencible</div></div>', shade=True)
sc("Pero en marzo, el mariscal Erich von Manstein lanzó un contraataque brillante y recuperó la ciudad de Járkov. El frente se estabilizó. "
   "Y en el mapa quedó una forma extraña: un enorme saliente soviético que se metía en las líneas alemanas, alrededor de la ciudad de Kursk.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="erich von manstein">Erich von Manstein</div><div class="h3 in" data-cue="jarkov">Recupera Járkov</div>'
        '<div class="h3 red in" data-cue="un enorme saliente" style="margin-top:30px">El saliente de Kursk</div></div>')
sc("Aquel saliente medía unos 250 kilómetros de norte a sur y se adentraba unos 150 hacia el oeste. Para los generales alemanes era una tentación: "
   "si lo atacaban a la vez por el norte y por el sur, podían cortarlo y rodear a cientos de miles de soldados soviéticos.", I,
   bg='mapa',
   html='<div class="ov center"><div class="h3 in" data-cue="unos 250 kilometros">≈ 250 km de norte a sur</div>'
        '<div class="h2 in tw" data-cue="por el norte y por el sur" style="margin-top:20px">Norte + sur = cerco</div><div class="h3 red in" data-cue="cientos de miles">Cientos de miles de soldados</div></div>')
sc("La ciudad de Kursk, una capital de provincia de unos cien mil habitantes antes de la guerra, había sido liberada por el Ejército Rojo en febrero de 1943, tras más de un año de ocupación alemana. "
   "Sus vecinos sabían lo que significaba volver a caer: hambre, deportaciones a Alemania para trabajar y fusilamientos. Por eso muchos se pusieron a cavar.", M,
   bg='aldea',
   html='<div class="ov left"><div class="h2 in tw" data-cue="la ciudad de kursk">La ciudad de Kursk</div><div class="date in" data-cue="en febrero de 1943">Liberada en febrero de 1943</div>'
        '<div class="h3 red in" data-cue="volver a caer" style="margin-top:30px">No querían volver a caer</div></div>', shade=True)
sc("Manstein quería atacar enseguida, en mayo, antes de que los soviéticos se recuperaran y fortificaran el saliente. "
   "Su idea era golpear rápido, mientras el enemigo todavía estaba desordenado tras el invierno.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="atacar enseguida">Manstein: atacar ya</div><div class="h2 in tw" data-cue="en mayo">En mayo</div>'
        '<div class="h3 red in" data-cue="antes de que" style="margin-top:30px">Antes de que se fortificaran</div></div>')
sc("La operación recibió un nombre: Ciudadela. El 15 de abril, Hitler firmó la orden. Decía que la victoria de Kursk debía ser «un faro para el mundo».", T,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="ciudadela">Operación<br>Ciudadela</div><div class="date in" data-cue="el 15 de abril">15 de abril de 1943</div>'
        '<div class="q in" data-cue="un faro para el mundo" style="margin-top:30px">«Un faro para el mundo»</div></div>')

# ======================= LA ESPERA =======================
sc("Pero Hitler dudó. Quería esperar a sus nuevas armas: el carro Panther, recién salido de fábrica, y más carros Tiger. La ofensiva se retrasó una y otra vez: mayo, junio… "
   "Al final, se fijó para el 5 de julio.", I,
   bg='panther',
   html='<div class="ov left"><div class="h3 in" data-cue="hitler dudo">Hitler duda</div><div class="h2 in tw" data-cue="el carro panther">Panther · Tiger</div>'
        '<div class="h3 in" data-cue="mayo, junio">Mayo… junio…</div><div class="date in" data-cue="el 5 de julio" style="margin-top:20px">5 de julio</div></div>', shade=True)
sc("El general Heinz Guderian, el gran experto alemán en carros, le pidió que no atacara. Según contó en sus memorias, Hitler le respondió: "
   "«Tiene razón. Cada vez que pienso en este ataque, se me revuelve el estómago».", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="heinz guderian">Heinz Guderian</div><div class="h3 in" data-cue="que no atacara">«No ataque»</div>'
        '<div class="q in" data-cue="se me revuelve el estomago" style="margin-top:30px">«Se me revuelve el estómago»</div></div>')
sc("Cada semana de retraso fue un regalo para el enemigo. Porque al otro lado, los soviéticos sabían lo que se preparaba. "
   "Lo sabían por sus espías, por los informes británicos que descifraban las comunicaciones alemanas y por sus propios exploradores.", T,
   bg='mapa',
   html='<div class="ov center"><div class="h2 in tw" data-cue="un regalo">Un regalo para el enemigo</div>'
        '<div class="h3 in" data-cue="sus espias" style="margin-top:20px">Espías · Descifrado británico · Exploradores</div></div>')
sc("Uno de esos canales era un espía soviético dentro del propio servicio británico de descifrado: John Cairncross, que trabajaba en Bletchley Park. "
   "Pasó a Moscú información detallada sobre los preparativos alemanes, incluidos datos de la Luftwaffe en la zona.", I,
   bg='mapa',
   html='<div class="ov left"><div class="h3 in" data-cue="un espia sovietico">Un espía soviético</div><div class="h2 in tw" data-cue="john cairncross" style="margin-top:20px">John Cairncross</div>'
        '<div class="h3 in" data-cue="bletchley park">Bletchley Park</div></div>', shade=True)

# ======================= LA TRAMPA SOVIÉTICA =======================
sc("En Moscú, Stalin quería atacar primero. Pero sus generales, Gueorgui Zhúkov y Aleksandr Vasilevski, le convencieron de algo distinto: "
   "esperar a los alemanes detrás de unas defensas enormes, desgastarlos, y solo entonces contraatacar.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="stalin quería atacar">Stalin quería atacar</div><div class="h2 in tw" data-cue="zhukov">Zhúkov · Vasilevski</div>'
        '<div class="h3 red in" data-cue="desgastarlos" style="margin-top:30px">Esperar, desgastar, contraatacar</div></div>')
sc("Y construyeron las defensas más profundas de la historia. Varias líneas de trincheras, campos de minas, búnkeres y cañones antitanque, una detrás de otra, "
   "hasta unos 300 kilómetros de profundidad.", T,
   bg='trincheras',
   html='<div class="ov center"><div class="h3 in" data-cue="trincheras">Trincheras · minas · búnkeres</div>'
        '<div class="big red in" data-cue="unos 300 kilometros" style="margin-top:20px">300 km</div><div class="h3 in" data-cue="de profundidad">de profundidad</div></div>')
sc("Cavaron miles de kilómetros de trincheras. Pusieron cientos de miles de minas. Y trabajaron en ello no solo los soldados: cientos de miles de civiles de la región, "
   "muchos de ellos mujeres, cavaron con palas durante semanas.", I,
   bg='trincheras',
   html='<div class="ov left"><div class="h3 in" data-cue="miles de kilometros">Miles de km de trincheras</div><div class="h3 in" data-cue="cientos de miles de minas">Cientos de miles de minas</div>'
        '<div class="h2 in tw" data-cue="muchos de ellos mujeres" style="margin-top:20px">Civiles con palas</div></div>', shade=True)
sc("Detrás de las líneas alemanas actuaban además los partisanos soviéticos. En el verano de 1943 lanzaron la llamada «guerra de los raíles»: "
   "volaron vías de tren por miles de puntos para cortar el suministro de los ejércitos alemanes.", T,
   bg='partisanos',
   html='<div class="ov left"><div class="h2 in tw" data-cue="los partisanos">Los partisanos</div><div class="q in" data-cue="guerra de los railes" style="margin-top:20px">«La guerra de los raíles»</div>'
        '<div class="h3 red in" data-cue="volaron vias" style="margin-top:20px">Vías voladas por miles</div></div>', shade=True)
sc("Dentro del saliente reunieron casi dos millones de soldados y unos 5.000 carros, según los historiadores David Glantz y Jonathan House. Al otro lado, los alemanes juntaron "
   "unos 780.000 hombres y casi 3.000 carros: la mayor concentración de blindados que habían reunido nunca.", T,
   bg='mapa',
   html='<div class="ov center"><div class="h3 dim in" data-cue="casi dos millones">URSS</div><div class="h2 in" data-cue="casi dos millones">≈ 2.000.000 · ≈ 5.000 carros</div>'
        '<div class="h3 dim in" data-cue="al otro lado" style="margin-top:30px">Alemania</div><div class="h2 red in" data-cue="unos 780.000">≈ 780.000 · ≈ 3.000 carros</div></div>')

# ======================= LAS ARMAS =======================
sc("Los alemanes confiaban en sus nuevas máquinas. El Tiger, un carro pesado de 57 toneladas con un cañón capaz de destruir a otro carro a más de un kilómetro. "
   "Y el Panther, más rápido y moderno, que debutaba en combate.", I,
   bg='tiger',
   html='<div class="ov left"><div class="h2 in tw" data-cue="el tiger">Tiger</div><div class="h3 in" data-cue="57 toneladas">57 toneladas · tiro a +1 km</div>'
        '<div class="h2 in tw" data-cue="y el panther" style="margin-top:20px">Panther</div><div class="h3 in" data-cue="debutaba">Debut en combate</div></div>', shade=True)
sc("Pero el Panther llegó demasiado pronto. Tenía averías en el motor y en la transmisión. Algunos se incendiaron solos antes de entrar en combate. "
   "Y había muy pocos Tiger: la mayoría de los carros alemanes eran modelos más antiguos.", I,
   bg='panther',
   html='<div class="ov center"><div class="h3 in" data-cue="demasiado pronto">Demasiado pronto</div><div class="h3 red in" data-cue="se incendiaron solos">Averías · incendios</div>'
        '<div class="h3 in" data-cue="muy pocos tiger" style="margin-top:30px">Muy pocos Tiger</div></div>', shade=True)
sc("Los soviéticos tenían sobre todo el T-34: menos blindado, pero sencillo, fiable y fabricado por decenas de miles. "
   "Y un avión de ataque que los alemanes temían: el Il-2 Shturmovik, que estrenó en Kursk unas pequeñas bombas contra carros que caían en racimo.", I,
   bg='t34',
   html='<div class="ov left"><div class="h2 in tw" data-cue="el t-34">T-34</div><div class="h3 in" data-cue="sencillo, fiable">Sencillo · fiable · masivo</div>'
        '<div class="h2 in tw" data-cue="shturmovik" style="margin-top:20px">Il-2 Shturmovik</div></div>', shade=True)
sc("Los alemanes respondieron también desde el aire. El piloto Hans-Ulrich Rudel probó en Kursk un bombardero en picado Stuka armado con dos cañones bajo las alas, "
   "pensado para cazar carros desde arriba, donde el blindaje era más fino.", I,
   bg='stuka',
   html='<div class="ov left"><div class="h3 in" data-cue="desde el aire">Desde el aire</div><div class="h2 in tw" data-cue="stuka">Stuka con cañones</div>'
        '<div class="h3 in" data-cue="donde el blindaje era mas fino" style="margin-top:20px">Cazar carros desde arriba</div></div>', shade=True)

# ======================= 5 DE JULIO =======================
sc("Y llegó el 5 de julio. Por la noche, los soviéticos dispararon sobre las posiciones alemanas antes de que empezara el ataque. Hicieron daño, pero no lo detuvieron. "
   "Al amanecer, los carros alemanes se lanzaron contra el saliente desde el norte y desde el sur.", T,
   bg='artilleria',
   html='<div class="ov left"><div class="date in" data-cue="el 5 de julio">5 de julio de 1943</div><div class="h3 in" data-cue="dispararon">Bombardeo soviético preventivo</div>'
        '<div class="h2 red in tw" data-cue="desde el norte y desde el sur" style="margin-top:30px">Ataque por el norte y por el sur</div></div>', shade=True)
sc("En el norte atacaba el 9.º Ejército del general Walter Model. Se encontró con las defensas del general Konstantín Rokossovski y avanzó muy despacio, metro a metro, entre minas y cañones. "
   "En una semana apenas ganó poco más de diez kilómetros.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="walter model">Norte: Walter Model</div><div class="h3 in" data-cue="rokossovski">Frente a Rokossovski</div>'
        '<div class="h2 red in tw" data-cue="poco mas de diez kilometros" style="margin-top:30px">≈ 10 km en una semana</div></div>')
sc("Los campos de minas destrozaban las cadenas de los carros. Los cañones antitanque soviéticos, escondidos y agrupados, disparaban a la vez contra el mismo carro. "
   "Y desde el aire, los aviones de los dos bandos se disputaban el cielo.", T,
   bg='batalla',
   html='<div class="ov center"><div class="h3 in" data-cue="los campos de minas">Minas</div><div class="h3 in" data-cue="los canones antitanque">Cañones antitanque agrupados</div>'
        '<div class="h3 in" data-cue="desde el aire">Combate en el aire</div></div>', shade=True)
sc("Muchos de los nuevos cazacarros alemanes Ferdinand quedaron inmovilizados. No tenían ametralladora para defenderse de cerca, y la infantería soviética los atacaba con granadas y botellas de gasolina.", I,
   bg='ferdinand',
   html='<div class="ov left"><div class="h2 in tw" data-cue="ferdinand">Ferdinand</div><div class="h3 red in" data-cue="no tenian ametralladora">Sin ametralladora</div>'
        '<div class="h3 in" data-cue="botellas de gasolina" style="margin-top:20px">Granadas y botellas de gasolina</div></div>', shade=True)
sc("Los combates más duros del norte fueron en torno a Ponyri, un pueblo con una estación de tren. Cambió de manos varias veces en pocos días. "
   "Los soldados lo llamaron el pequeño Stalingrado de Kursk.", T,
   bg='batalla',
   html='<div class="ov left"><div class="h2 in tw" data-cue="ponyri">Ponyri</div><div class="h3 in" data-cue="cambio de manos">Cambió de manos varias veces</div>'
        '<div class="q red in" data-cue="el pequeno stalingrado" style="margin-top:30px">«El pequeño Stalingrado»</div></div>', shade=True)

# ======================= EL SUR =======================
sc("En el sur, el ataque era más fuerte. Lo dirigía Manstein, con las mejores divisiones blindadas, entre ellas tres divisiones de las SS. "
   "Avanzaron más, unos 30 o 35 kilómetros, a un precio enorme. Al otro lado resistía el general Nikolái Vatutin.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="lo dirigia manstein">Sur: Manstein</div><div class="h3 in" data-cue="tres divisiones de las ss">Divisiones blindadas · SS</div>'
        '<div class="h2 in tw" data-cue="unos 30 o 35 kilometros" style="margin-top:20px">≈ 30-35 km</div><div class="h3 in" data-cue="nikolai vatutin">Frente a Vatutin</div></div>')
sc("El objetivo era llegar a una pequeña estación de tren llamada Prójorovka, y desde allí romper hacia Kursk. "
   "Los soviéticos lanzaron contra ellos su reserva: el 5.º Ejército de Carros de la Guardia, con unos 800 blindados.", T,
   bg='mapa',
   html='<div class="ov center"><div class="h2 in tw" data-cue="projorovka">Prójorovka</div><div class="h3 in" data-cue="su reserva" style="margin-top:20px">La reserva soviética</div>'
        '<div class="big red in" data-cue="unos 800 blindados">≈ 800</div><div class="h3 in" data-cue="unos 800 blindados">blindados</div></div>')

# ======================= PRÓJOROVKA =======================
sc("El 12 de julio, junto a Prójorovka, cientos de carros chocaron en campos de trigo y colinas suaves. Los carros soviéticos cargaron a toda velocidad "
   "para acortar distancias, porque de lejos los cañones alemanes eran más precisos.", T,
   bg='batalla',
   html='<div class="ov left"><div class="date in" data-cue="el 12 de julio">12 de julio de 1943</div><div class="h2 in tw" data-cue="cientos de carros chocaron">Choque de carros</div>'
        '<div class="h3 red in" data-cue="a toda velocidad" style="margin-top:30px">Carga a toda velocidad</div></div>', shade=True)
sc("Algunos carros soviéticos ni siquiera llegaron a disparar. Lanzados a toda velocidad, cayeron en una profunda zanja antitanque que habían cavado sus propios ingenieros días antes. "
   "Los que lograron salir quedaron a tiro de los cañones alemanes.", T,
   bg='batalla',
   html='<div class="ov center"><div class="h3 in" data-cue="ni siquiera llegaron a disparar">Ni siquiera dispararon</div>'
        '<div class="h2 red in tw" data-cue="una profunda zanja antitanque" style="margin-top:20px">Su propia zanja antitanque</div></div>', shade=True)
sc("Durante décadas, la propaganda soviética lo contó como el mayor choque de carros de la historia, con más de mil blindados por bando y una victoria aplastante. "
   "La realidad es más dura para los soviéticos.", I,
   bg='batalla',
   html='<div class="ov center"><div class="h3 dim in" data-cue="la propaganda sovietica">La versión soviética</div>'
        '<div class="h2 in tw" data-cue="el mayor choque" style="margin-top:20px">«El mayor choque de la historia»</div><div class="h3 red in" data-cue="la realidad">La realidad</div></div>')
sc("Los estudios modernos, con los archivos de los dos bandos, muestran que los alemanes eran muchos menos de lo que se dijo, y que los soviéticos perdieron muchos más carros que ellos ese día: "
   "cientos frente a pocas decenas. Tácticamente, Prójorovka fue un desastre soviético.", T,
   bg='restos',
   html='<div class="ov center"><div class="h3 in" data-cue="los archivos de los dos bandos">Archivos de los dos bandos</div>'
        '<div class="h2 red in tw" data-cue="cientos frente a pocas decenas" style="margin-top:20px">Cientos frente a decenas</div><div class="h3 in" data-cue="un desastre sovietico">Un desastre táctico soviético</div></div>', shade=True)
sc("Stalin se enfureció al conocer las pérdidas de aquel día. Ordenó una investigación sobre lo ocurrido en Prójorovka. "
   "El informe se guardó en secreto durante décadas, y la versión oficial siguió hablando de una gran victoria.", I,
   bg='restos',
   html='<div class="ov center"><div class="h3 in" data-cue="stalin se enfurecio">Stalin, furioso</div><div class="h2 in tw" data-cue="una investigacion" style="margin-top:20px">Una investigación</div>'
        '<div class="h3 red in" data-cue="se guardo en secreto">Guardada en secreto</div></div>', shade=True)
sc("Pero cumplió su objetivo. Los alemanes no pasaron de Prójorovka. La ofensiva estaba agotada. "
   "Y lo que pasaba en ese momento lejos de Kursk iba a decidir el resto.", I,
   bg='mapa',
   html='<div class="ov center"><div class="h2 in tw" data-cue="cumplio su objetivo">Pero cumplió su objetivo</div>'
        '<div class="h3 red in" data-cue="no pasaron" style="margin-top:20px">Los alemanes no pasaron</div></div>')

# ======================= SICILIA =======================
sc("El 10 de julio, los aliados habían desembarcado en Sicilia. Italia, el gran aliado de Hitler, se tambaleaba. "
   "El 13 de julio, Hitler llamó a Manstein y a Model a su cuartel general y les anunció que suspendía la operación Ciudadela.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 10 de julio">10 de julio · Sicilia</div><div class="h3 in" data-cue="italia">Italia se tambalea</div>'
        '<div class="date in" data-cue="el 13 de julio" style="margin-top:20px">13 de julio</div><div class="h2 red in tw" data-cue="suspendia la operacion">Ciudadela, suspendida</div></div>')
sc("Manstein protestó. Creía que en el sur estaba a punto de lograrlo. Pero ya no había tiempo. Necesitaban tropas para Italia. "
   "Y, además, en el norte había empezado algo mucho más peligroso para Alemania.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="manstein protesto">Manstein protesta</div>'
        '<div class="h2 red in tw" data-cue="mucho mas peligroso" style="margin-top:30px">Algo más peligroso</div></div>')

# ======================= LA CONTRAOFENSIVA =======================
sc("El mismo 12 de julio, los soviéticos lanzaron su primera contraofensiva, la operación Kutúzov, contra la ciudad de Oriol, al norte del saliente. "
   "Y en agosto llegó la segunda, la operación Rumiántsev, en el sur.", T,
   bg='ofensiva',
   html='<div class="ov left"><div class="date in" data-cue="el mismo 12 de julio">12 de julio</div><div class="h2 in tw" data-cue="operacion kutuzov">Operación Kutúzov</div>'
        '<div class="h3 in" data-cue="oriol">Oriol</div><div class="h2 in tw" data-cue="rumiantsev" style="margin-top:20px">Operación Rumiántsev</div></div>', shade=True)
sc("Esta vez eran los alemanes los que se retiraban. El 5 de agosto los soviéticos liberaron Oriol y Bélgorod. Esa noche, en Moscú, sonaron por primera vez en la guerra "
   "salvas de artillería para celebrar una victoria.", I,
   bg='ofensiva',
   html='<div class="ov left"><div class="date in" data-cue="el 5 de agosto">5 de agosto de 1943</div><div class="h2 in tw" data-cue="oriol y belgorod">Oriol y Bélgorod</div>'
        '<div class="h3 amber in" data-cue="salvas de artilleria" style="margin-top:30px">Primeras salvas de victoria en Moscú</div></div>', shade=True)
sc("El 23 de agosto cayó Járkov, la ciudad que Manstein había recuperado en marzo. Esta vez, para siempre. "
   "Aquí suele darse por terminada la batalla de Kursk.", I,
   bg='ofensiva',
   html='<div class="ov left"><div class="date in" data-cue="el 23 de agosto">23 de agosto de 1943</div><div class="h2 in tw" data-cue="cayo jarkov">Járkov, liberada</div>'
        '<div class="h3 in" data-cue="para siempre" style="margin-top:30px">Para siempre</div></div>', shade=True)

# ======================= EL PRECIO =======================
sc("El precio fue terrible para los dos bandos. Los soviéticos perdieron muchos más hombres y carros que los alemanes, cientos de miles de soldados entre muertos, heridos y desaparecidos, "
   "y miles de blindados.", M,
   bg='restos',
   html='<div class="ov center"><div class="h2 in tw" data-cue="el precio fue terrible">Un precio terrible</div>'
        '<div class="h3 red in" data-cue="cientos de miles" style="margin-top:20px">URSS: cientos de miles de bajas · miles de carros</div></div>', shade=True)
sc("Pero había una diferencia decisiva. La Unión Soviética podía reponer sus pérdidas: sus fábricas, trasladadas más allá de los Urales, producían miles de carros al año. "
   "Alemania no podía. Cada carro destruido, cada tripulación veterana perdida, ya no volvía.", T,
   bg='fabrica',
   html='<div class="ov center"><div class="h3 in" data-cue="podia reponer">La URSS podía reponer</div><div class="h3 in" data-cue="los urales">Fábricas tras los Urales</div>'
        '<div class="h2 red in tw" data-cue="alemania no podia" style="margin-top:30px">Alemania no</div></div>', shade=True)
sc("En 1943, las fábricas soviéticas produjeron más del doble de carros y cañones autopropulsados que las alemanas. "
   "Y Estados Unidos y Gran Bretaña enviaban además camiones, comida y materias primas a la Unión Soviética.", I,
   bg='fabrica',
   html='<div class="ov center"><div class="h2 in tw" data-cue="mas del doble">URSS: más del doble de carros</div>'
        '<div class="h3 in" data-cue="camiones, comida" style="margin-top:30px">+ ayuda aliada: camiones · comida · materias primas</div></div>', shade=True)
sc("Guderian lo resumió así después de la batalla: Alemania había sufrido una derrota decisiva. Los blindados reunidos con tanto esfuerzo "
   "habían quedado fuera de combate por mucho tiempo.", M,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="guderian">Guderian</div><div class="q red in" data-cue="una derrota decisiva" style="margin-top:30px">«Una derrota decisiva»</div></div>')

# ======================= POR QUÉ IMPORTA =======================
sc("Después de Kursk, Alemania ya nunca volvió a lanzar una gran ofensiva en el frente del este. Desde entonces, solo se retiró. "
   "La iniciativa había pasado para siempre al Ejército Rojo.", T,
   bg='ofensiva',
   html='<div class="ov center"><div class="h3 in" data-cue="nunca volvio">Ninguna gran ofensiva más</div>'
        '<div class="h2 red in tw" data-cue="solo se retiro" style="margin-top:20px">Solo retirada</div><div class="h3 in" data-cue="la iniciativa">La iniciativa, para el Ejército Rojo</div></div>', shade=True)
sc("Si Stalingrado fue el principio del fin, Kursk fue el momento en que el fin se volvió inevitable. "
   "En menos de dos años, los soldados soviéticos estarían en Berlín.", T,
   bg='ofensiva',
   html=timeline([('Feb. 1943', 'Stalingrado', 'si stalingrado'), ('Jul. 1943', 'Kursk', 'kursk fue'), ('May. 1945', 'Berlín', 'en berlin')], title='El camino a Berlín'))
sc("Y en el oeste, Kursk tuvo otra consecuencia. Mientras Hitler gastaba sus mejores fuerzas en Rusia, los aliados avanzaban en Italia y preparaban el gran desembarco en Francia. "
   "Alemania tenía ya demasiados frentes.", I,
   bg='mapa',
   html='<div class="ov center"><div class="h3 in" data-cue="los aliados avanzaban en italia">Italia</div><div class="h3 in" data-cue="el gran desembarco">Francia: el gran desembarco</div>'
        '<div class="h2 red in tw" data-cue="demasiados frentes" style="margin-top:30px">Demasiados frentes</div></div>')

# ======================= LOS HOMBRES =======================
sc("Detrás de las cifras había hombres. Soldados alemanes de veinte años, encerrados en carros que eran hornos bajo el sol de julio. "
   "Soldados soviéticos que esperaban en sus trincheras, sabiendo que los carros iban a pasarles por encima.", M,
   bg='soldados',
   html='<div class="ov center"><div class="h3 in" data-cue="soldados alemanes de veinte anos">Carros como hornos</div>'
        '<div class="h3 in" data-cue="soldados sovieticos" style="margin-top:20px">Trincheras bajo los carros</div></div>', shade=True)
sc("Y también hubo mujeres en primera línea. En el Ejército Rojo combatían cientos de miles de mujeres como francotiradoras, conductoras, enfermeras, pilotos y artilleras antiaéreas. "
   "Algunas estuvieron en Kursk.", I,
   bg='soldados',
   html='<div class="ov left"><div class="h2 in tw" data-cue="mujeres en primera linea">Mujeres en primera línea</div>'
        '<div class="h3 in" data-cue="francotiradoras" style="margin-top:20px">Francotiradoras · conductoras · enfermeras · pilotos</div></div>', shade=True)
sc("Detrás del frente, la guerra seguía siendo de exterminio. En las zonas ocupadas, los alemanes quemaban aldeas enteras en sus campañas contra los partisanos, "
   "y deportaban a la población a trabajos forzados.", M,
   bg='aldea',
   html='<div class="ov center"><div class="h3 in" data-cue="guerra seguia siendo de exterminio">Una guerra de exterminio</div>'
        '<div class="h3 red in" data-cue="quemaban aldeas enteras" style="margin-top:20px">Aldeas quemadas</div><div class="h3 in" data-cue="trabajos forzados">Trabajos forzados</div></div>', shade=True)
sc("Y al retirarse después de Kursk, siguieron la política de tierra quemada: destruyeron puentes, fábricas, cosechas y pueblos, para que el enemigo no encontrara nada. "
   "Millones de civiles se quedaron sin casa.", M,
   bg='aldea',
   html='<div class="ov center"><div class="h2 red in tw" data-cue="tierra quemada">Tierra quemada</div>'
        '<div class="h3 in" data-cue="puentes, fabricas" style="margin-top:20px">Puentes · fábricas · cosechas</div><div class="h3 in" data-cue="millones de civiles">Millones de civiles sin casa</div></div>', shade=True)

# ======================= QUÉ FUE DE ELLOS =======================
sc("¿Y los generales? Manstein fue destituido por Hitler en 1944. Después de la guerra fue condenado por crímenes de guerra, salió pronto de prisión "
   "y escribió unas memorias muy leídas, en las que se presentaba como un militar ajeno a los crímenes del régimen.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="destituido">Destituido en 1944</div><div class="h3 in" data-cue="condenado">Condenado por crímenes de guerra</div>'
        '<div class="h3 red in" data-cue="ajeno a los crimenes" style="margin-top:30px">El mito del militar «limpio»</div></div>')
sc("Model se suicidó en abril de 1945, cercado en el Ruhr. Vatutin murió en 1944, herido en una emboscada de nacionalistas ucranianos. "
   "Y Zhúkov y Rokossovski llegaron a Berlín: los dos participaron en el desfile de la victoria en Moscú en junio de 1945.", I,
   bg='desfile',
   html='<div class="ov left"><div class="h3 in" data-cue="model se suicido">Model · suicidio, 1945</div><div class="h3 in" data-cue="vatutin murio">Vatutin · muere en 1944</div>'
        '<div class="h3 amber in" data-cue="el desfile de la victoria" style="margin-top:30px">Zhúkov y Rokossovski · desfile de la victoria</div></div>', shade=True)

# ======================= HOY =======================
sc("Hoy, en el campo de Prójorovka, hay un gran monumento, una iglesia y un museo con carros de la época. Cada julio se recuerda allí la batalla. "
   "En las colinas de alrededor, los agricultores todavía encuentran restos de metralla al arar.", M,
   bg='monumento',
   html='<div class="ov left"><div class="h2 in tw" data-cue="campo de projorovka">El campo de Prójorovka</div><div class="h3 in" data-cue="un museo">Monumento · iglesia · museo</div>'
        '<div class="h3 dim in" data-cue="restos de metralla" style="margin-top:30px">Aún aparece metralla</div></div>', shade=True)

# ======================= CIERRE =======================
sc("Kursk demostró que en la guerra moderna no basta con tener las armas más avanzadas. Ganó quien supo esperar, quien conocía los planes del enemigo "
   "y quien podía fabricar más que el otro, aunque perdiera muchos más hombres por el camino.", M,
   bg='tanques',
   html='<div class="ov center"><div class="h3 in" data-cue="las armas mas avanzadas">No bastan las mejores armas</div>'
        '<div class="h3 in" data-cue="supo esperar" style="margin-top:20px">Esperar · saber · fabricar</div></div>')
sc("Porque las guerras no las gana siempre el que golpea más fuerte, sino el que aguanta el golpe y puede devolverlo una y otra vez.", M,
   bg='batalla',
   html='<div class="ov center"><div class="q in" data-cue="no las gana siempre">Las guerras no las gana siempre el que golpea más fuerte,<br>sino el que aguanta el golpe y puede devolverlo.</div></div>')
sc("En el próximo capítulo volvemos a Auschwitz, a uno de sus personajes más siniestros: Josef Mengele, el médico que nunca fue juzgado. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿conocías el mito de Prójorovka?", M,
   bg='monumento',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Mengele</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: David Glantz y Jonathan House («La batalla de Kursk»), Karl-Heinz Frieser (Oficina de Historia Militar alemana), Valeri Zamulin, Britannica, National WWII Museum. '
        'Imágenes: Bundesarchiv, archivos soviéticos y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Kursk', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/tiger.jpg', 'fy': 0.5, 'l1': '6.000 carros', 'l2': '1 verano'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
