# Genera spec.json del episodio 22 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada explícito (ni cadáveres ni piras). Equilibrio: se cuentan los argumentos de los dos lados y se desmontan las cifras falsas.
# Fuentes: Comisión de Historiadores de Dresde (informe final 2010), RAF Museum, USAF History, Frederick Taylor («Dresde»), IWM, Churchill Society.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'ruinas'

S = []
def sc(say, mood='inquietud', **kw):
    b = kw.pop('bg', FB)
    kw['bg'] = f"img/{b if has(b) else FB}.jpg"
    S.append(dict(say=say, mood=mood, **kw))

def H(pos, *items):
    # items: (clase, cue o segundos, texto[, estilo])
    out = []
    for it in items:
        cls, cue, txt = it[:3]; st = f' style="{it[3]}"' if len(it) > 3 else ''
        at = f'data-t="{cue}"' if isinstance(cue, (int, float)) else f'data-cue="{cue}"'
        out.append(f'<div class="{cls} in" {at}{st}>{txt}</div>')
    return f'<div class="ov {pos}">' + ''.join(out) + '</div>'

def timeline(items, title=None):
    ev = ''.join(f'<div class="e in" data-cue="{c}"><div class="d">{d}</div><div class="t">{t}</div></div>' for d, t, c in items)
    head = f'<div class="h3 dim in" data-t="0" style="margin-bottom:80px">{title}</div>' if title else ''
    return f'<div class="ov center">{head}<div class="tl">{ev}</div></div>'

T, I, M = 'tension', 'inquietud', 'melancolia'
G = 'margin-top:30px'

# ======================= GANCHO =======================
sc("13 de febrero de 1945, martes de carnaval. Pasadas las diez de la noche, las sirenas suenan en Dresde, una de las ciudades más bellas de Europa. "
   "En las horas siguientes, cientos de bombarderos convertirán su centro histórico en un mar de fuego.", T,
   bg='frauenkirche_antes', shade=True,
   html=H('center', ('date', 0, '13 de febrero de 1945 · 22:00'), ('big', 0.3, 'Dresde'),
          ('h2 red tw', 'un mar de fuego', 'Un mar de fuego', 'margin-top:20px')))
sc("Esta es la historia del bombardeo de Dresde: lo que pasó, por qué pasó, cuántos murieron de verdad, y por qué, ochenta años después, todavía divide a los historiadores.", M,
   bg='ruinas', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 22'), ('h1', 'el bombardeo de dresde', 'Dresde'),
          ('date', 'todavia divide', 'El bombardeo que todavía divide', G)))

# ======================= LA FLORENCIA DEL ELBA =======================
sc("Dresde era la capital de Sajonia. La llamaban la «Florencia del Elba» por sus iglesias y palacios barrocos, sus museos y su ópera. "
   "Su gran símbolo era la Frauenkirche, una iglesia con una enorme cúpula de piedra que dominaba el horizonte desde el siglo XVIII.", I,
   bg='frauenkirche_antes',
   html=H('left', ('h2 tw', 'florencia del elba', '«La Florencia del Elba»'), ('h3', 'iglesias y palacios barrocos', 'Barroco · museos · ópera'),
          ('h3 amber', 'la frauenkirche', 'La Frauenkirche', G)))
sc("Hasta 1945, Dresde casi no había sufrido bombardeos. Muchos de sus habitantes creían que nunca la atacarían. Corría incluso el rumor de que los aliados la respetaban porque querían quedársela después de la guerra.", I,
   bg='dresde_antes',
   html=H('left', ('h3', 'casi no habia sufrido', 'Casi intacta hasta 1945'), ('h2 tw', 'nunca la atacarian', '«A nosotros no nos tocará»', G)))
sc("Pero Dresde no era solo una ciudad de arte. Era un nudo de ferrocarriles y carreteras hacia el frente del este, y tenía decenas de fábricas que trabajaban para la guerra: "
   "piezas ópticas, aparatos eléctricos, munición.", T,
   bg='mapa',
   html=H('left', ('h3', 'nudo de ferrocarriles', 'Nudo ferroviario hacia el este'), ('h3', 'decenas de fabricas', 'Decenas de fábricas de guerra'),
          ('h2 red tw', 'municion', 'Óptica · electricidad · munición', G)))
sc("Y en febrero de 1945 estaba llena de refugiados. Cientos de miles de alemanes huían hacia el oeste delante del Ejército Rojo, que ya estaba a poco más de cien kilómetros. "
   "Muchos dormían en estaciones, parques y escuelas.", M,
   bg='refugiados',
   html=H('left', ('h3', 'llena de refugiados', 'Llena de refugiados'), ('h3', 'poco mas de cien kilometros', 'Los soviéticos, a ≈ 100 km'),
          ('h2 red tw', 'dormian en estaciones', 'Dormían en estaciones y parques', G)))

sc("También quedaban en la ciudad unos pocos judíos. Antes de la guerra vivían en Dresde varios miles. En febrero de 1945 apenas quedaban unos 200, casi todos casados con personas no judías. "
   "El régimen había decidido deportarlos también a ellos.", M,
   bg='dresde_antes',
   html=H('left', ('h3', 'varios miles', 'Antes: varios miles de judíos'), ('h2 red', 'apenas quedaban unos 200', '1945: apenas 200'),
          ('h3 dim', 'deportarlos tambien', 'Iban a ser deportados', G)))
# ======================= LA GUERRA AÉREA =======================
sc("Para entender Dresde hay que recordar cómo había cambiado la guerra en el aire. En 1937, la aviación alemana de la Legión Cóndor había arrasado Guernica, en España. "
   "En 1940, la Luftwaffe bombardeó Londres y Coventry durante meses.", T,
   bg='guernica',
   html=timeline([('1937', 'Guernica', 'guernica'), ('1940', 'Londres · Coventry', 'londres y coventry')], title='La guerra contra las ciudades'))
sc("Guernica fue un ensayo: el 26 de abril de 1937, aviones alemanes e italianos bombardearon durante horas una villa vasca en día de mercado. Picasso la convirtió en un símbolo universal. "
   "Ocho años después, la misma lógica de destruir ciudades enteras volvía a Alemania multiplicada.", M,
   bg='guernica',
   html=H('left', ('date', 'el 26 de abril de 1937', '26 de abril de 1937'), ('h2 tw', 'picasso', 'Guernica, de Picasso'),
          ('h3 red', 'multiplicada', 'La misma lógica, multiplicada', G)))
sc("Los británicos respondieron. Desde 1942, el Mando de Bombarderos de la RAF, dirigido por el mariscal Arthur Harris, adoptó una estrategia de bombardeo de zona: "
   "atacar de noche los centros de las ciudades alemanas para destruir la industria y quebrar la moral de la población.", T,
   side='right',
   html=H('left', ('h2 tw', 'arthur harris', 'Arthur «Bombardero» Harris'), ('h3', 'bombardeo de zona', 'Bombardeo de zona'),
          ('h3 red', 'quebrar la moral', 'Quebrar la moral de la población', G)))
sc("En julio de 1943, en Hamburgo, una tormenta de fuego mató a unas 35.000 personas en pocos días. Colonia, Berlín, Kassel o Darmstadt sufrieron ataques parecidos. "
   "Cuando llegó el turno de Dresde, la técnica ya estaba perfeccionada.", M,
   bg='hamburgo',
   html=H('left', ('date', 'en julio de 1943', 'Hamburgo, julio de 1943'), ('h2 red', 'unas 35.000', '≈ 35.000 muertos'),
          ('h3 dim', 'colonia, berlin', 'Colonia · Berlín · Kassel · Darmstadt', G)))

sc("En toda la guerra, los bombardeos aliados mataron a entre 400.000 y 600.000 civiles en Alemania, según las distintas estimaciones. "
   "Las bombas alemanas habían matado a unos 60.000 civiles británicos.", M,
   bg='ruinas',
   html=H('center', ('h2 red', 'entre 400.000 y 600.000', 'Alemania: 400.000-600.000 civiles'), ('h3', 'unos 60.000', 'Reino Unido: ≈ 60.000 civiles', G)))
# ======================= POR QUÉ DRESDE =======================
sc("¿Por qué Dresde? A principios de febrero de 1945, en la conferencia de Yalta, los soviéticos pidieron a sus aliados que atacaran las comunicaciones alemanas detrás del frente del este, "
   "para impedir que llegaran refuerzos. Dresde estaba en la lista de objetivos.", I,
   bg='yalta',
   html=H('left', ('h3', 'conferencia de yalta', 'Yalta, febrero de 1945'), ('h3', 'atacaran las comunicaciones', 'Atacar las comunicaciones alemanas'),
          ('h2 tw', 'en la lista', 'Dresde, en la lista', G)))
sc("Una nota interna de la RAF, leída a las tripulaciones antes del ataque, decía que el objetivo era golpear donde más se notaría, detrás de un frente que se derrumbaba, "
   "y mostrar a los soviéticos lo que podía hacer el Mando de Bombarderos.", T,
   bg='documentos',
   html=H('left', ('h3', 'una nota interna', 'Nota interna de la RAF'), ('h3', 'donde mas se notaria', '«Golpear donde más se note»'),
          ('h2 red tw', 'mostrar a los sovieticos', 'Y mostrar a los soviéticos', G)))

# ======================= LA NOCHE =======================
sc("Hacia las diez y diez de la noche del 13 de febrero, aviones guía lanzaron bengalas que iluminaron el centro de la ciudad. Detrás llegó la primera oleada: "
   "unos 250 bombarderos Lancaster británicos.", T,
   bg='lancaster',
   html=H('left', ('date', 'diez y diez', '13 de febrero · 22:10'), ('h3', 'bengalas', 'Bengalas sobre el centro'),
          ('h2 tw', 'unos 250 bombarderos', '≈ 250 Lancaster', G)))
sc("Primero cayeron bombas explosivas de gran tamaño, que arrancaban tejados y ventanas. Después, cientos de miles de bombas incendiarias, que prendían fuego al interior de los edificios. "
   "Era una técnica estudiada para provocar el mayor incendio posible.", T,
   bg='bombas',
   html=H('left', ('h3', 'bombas explosivas', 'Primero: bombas explosivas'), ('h3', 'bombas incendiarias', 'Después: incendiarias'),
          ('h2 red tw', 'el mayor incendio posible', 'El mayor incendio posible', G)))
sc("La ciudad apenas tenía defensas antiaéreas: muchos cañones se habían enviado al frente. Los refugios eran sótanos de casas antiguas, no búnkeres de verdad. "
   "Y no había un gran refugio para los refugiados que dormían en la calle. Apenas despegaron cazas alemanes para defender la ciudad.", M,
   bg='sotano',
   html=H('left', ('h3', 'apenas tenia defensas', 'Casi sin defensas antiaéreas'), ('h3', 'sotanos de casas antiguas', 'Refugios: sótanos'),
          ('h2 red tw', 'dormian en la calle', 'Los refugiados, en la calle', G)))
sc("Tres horas después, a la una y media de la madrugada, llegó la segunda oleada: más de 500 Lancaster. Esta vez las tripulaciones vieron la ciudad ardiendo desde decenas de kilómetros. "
   "Y la segunda oleada alcanzó a los equipos de rescate y a los que habían salido de los sótanos.", T,
   bg='lancaster',
   html=H('left', ('date', 'tres horas despues', '14 de febrero · 01:30'), ('h2 tw', 'mas de 500 lancaster', '+500 Lancaster'),
          ('h3 red', 'los equipos de rescate', 'Alcanza a los equipos de rescate', G)))

sc("Entre una oleada y otra, miles de personas habían huido del fuego hacia el Gran Jardín, el enorme parque del centro, y hacia las orillas del Elba. "
   "Creían que allí estarían a salvo. La segunda oleada también alcanzó el parque.", M,
   bg='elba',
   html=H('left', ('h3', 'el gran jardin', 'Huida al Gran Jardín'), ('h3', 'las orillas del elba', 'Y a las orillas del Elba'), ('h2 red tw', 'tambien alcanzo el parque', 'Las bombas llegaron también allí', G)))
# ======================= LA TORMENTA DE FUEGO =======================
sc("Los miles de incendios se unieron en uno solo. El aire caliente subía con tanta fuerza que creaba vientos huracanados hacia el centro del fuego: una tormenta de fuego. "
   "Arrastraba a las personas, arrancaba árboles y hacía que el asfalto se derritiera.", M,
   bg='fuego',
   html=H('center', ('h3', 'se unieron en uno solo', 'Miles de incendios, uno solo'), ('h1 red', 'una tormenta de fuego', 'Tormenta de fuego'),
          ('h3 dim', 'el asfalto se derritiera', 'Vientos huracanados · asfalto derretido', G)))
sc("En los sótanos, muchas personas murieron sin una sola herida: el fuego consumía el oxígeno y el monóxido de carbono las asfixiaba mientras dormían o esperaban. "
   "Otras murieron al intentar huir por las calles en llamas.", M,
   bg='sotano',
   html=H('center', ('h3', 'sin una sola herida', 'Murieron sin una herida'), ('h2 red tw', 'monoxido de carbono', 'Asfixiados por el humo', G)))
sc("Muchos tripulantes británicos recordarían toda su vida aquella noche. Algunos contaron que, desde el aire, la ciudad parecía una alfombra de fuego. "
   "Para ellos era una misión más, en una guerra en la que habían visto morir a cientos de compañeros.", I,
   bg='lancaster',
   html=H('left', ('h3', 'toda su vida', 'Los recuerdos de las tripulaciones'), ('h2 red tw', 'una alfombra de fuego', '«Una alfombra de fuego»'), ('h3 dim', 'una mision mas', 'Para ellos, una misión más', G)))
sc("Al mediodía del 14 de febrero llegaron los estadounidenses: más de 300 bombarderos B-17 atacaron sobre todo la zona de las estaciones. Al día siguiente volvieron. "
   "En total, más de mil bombarderos participaron en el ataque.", T,
   bg='b17',
   html=H('left', ('date', 'al mediodia del 14', '14 de febrero · mediodía'), ('h3', 'mas de 300 bombarderos', '+300 B-17 estadounidenses'),
          ('h2 tw', 'mas de mil bombarderos', '+1.000 bombarderos en total', G)))
sc("Algunos supervivientes contaron que vieron aviones de caza disparando a la gente en las orillas del Elba. Los historiadores de la comisión que estudió el bombardeo no encontraron pruebas de esos ametrallamientos. "
   "Pero el recuerdo quedó grabado en muchos testimonios.", I,
   bg='elba',
   html=H('left', ('h3', 'aviones de caza disparando', '¿Ametrallamientos?'), ('h2 tw', 'no encontraron pruebas', 'Sin pruebas documentales'),
          ('h3 dim', 'muchos testimonios', 'Pero sí en muchos recuerdos', G)))

# ======================= LA FRAUENKIRCHE =======================
sc("La Frauenkirche resistió la noche del bombardeo. Pero el calor dentro de la iglesia era tan intenso que las columnas de piedra se debilitaron. "
   "En la mañana del 15 de febrero, la gran cúpula se derrumbó.", M,
   bg='frauenkirche_ruinas',
   html=H('left', ('h3', 'resistio la noche', 'Resistió la noche…'), ('h3', 'las columnas de piedra', 'Pero el calor debilitó la piedra'),
          ('h2 red tw', 'la gran cupula se derrumbo', '15 de febrero: la cúpula se derrumba', G)))
sc("El centro histórico de Dresde quedó arrasado: unos 15 kilómetros cuadrados destruidos. Desaparecieron la ópera Semper, gran parte del palacio del Zwinger, iglesias, museos y miles de viviendas.", M,
   bg='ruinas',
   html=H('center', ('big', 'unos 15 kilometros cuadrados', '15 km²'), ('h3', 'destruidos', 'destruidos'), ('h3 dim', 'la opera semper', 'Ópera · Zwinger · iglesias · museos', G)))

sc("Durante días, equipos de rescate, soldados y prisioneros buscaron supervivientes entre las ruinas. Ante el miedo a las epidemias, las autoridades ordenaron incinerar miles de cuerpos en la plaza del Mercado Viejo. "
   "Muchas víctimas nunca pudieron ser identificadas.", M,
   bg='ruinas',
   html=H('center', ('h3', 'buscaron supervivientes', 'Días buscando supervivientes'), ('h2 red tw', 'nunca pudieron ser identificadas', 'Muchas víctimas, sin nombre', G)))
sc("En mayo de 1945 llegó el Ejército Rojo. Los soviéticos se llevaron a Moscú los grandes cuadros de los museos de Dresde, que se habían salvado escondidos en minas y túneles, "
   "entre ellos la Madonna Sixtina de Rafael. La Unión Soviética los devolvió en 1955.", I,
   bg='museo',
   html=H('left', ('date', 'en mayo de 1945', 'Mayo de 1945'), ('h2 tw', 'madonna sixtina', 'La Madonna Sixtina, a Moscú'),
          ('h3 amber', 'los devolvio en 1955', 'Devuelta en 1955', G)))
# ======================= LOS TESTIGOS =======================
sc("Entre los que sobrevivieron había un prisionero de guerra estadounidense de 22 años, Kurt Vonnegut. Estaba encerrado con otros prisioneros en un antiguo matadero, "
   "y se salvó porque los guardias los bajaron a una cámara frigorífica subterránea. Pasaron allí toda la noche, oyendo las explosiones sobre sus cabezas.", I,
   side='right',
   html=H('left', ('h2 tw', 'kurt vonnegut', 'Kurt Vonnegut'), ('h3', 'un antiguo matadero', 'Prisionero en un matadero'),
          ('h3 amber', 'una camara frigorifica', 'Se salvó en una cámara frigorífica', G)))
sc("Al día siguiente, los alemanes obligaron a los prisioneros a sacar cuerpos de los sótanos. Vonnegut tardó más de veinte años en poder escribir sobre ello. "
   "En 1969 publicó «Matadero cinco», una de las novelas antibelicistas más famosas del siglo XX.", M,
   bg='libro',
   html=H('left', ('h3', 'sacar cuerpos de los sotanos', 'Obligado a sacar cuerpos'), ('h2 tw', 'matadero cinco', '«Matadero cinco» (1969)'),
          ('h3 dim', 'mas de veinte anos', '24 años para poder contarlo', G)))
sc("Hubo otro testigo con una historia extraordinaria: Victor Klemperer, un profesor judío que había sobrevivido en Dresde porque estaba casado con una mujer no judía. Tenía 63 años. "
   "El 13 de febrero recibió la orden de presentarse para ser deportado tres días después.", T,
   side='right',
   html=H('left', ('h2 tw', 'victor klemperer', 'Victor Klemperer'), ('h3', 'un profesor judio', 'Profesor judío en Dresde'),
          ('h3 red', 'para ser deportado', 'Citado para la deportación', G)))
sc("Esa noche llegaron las bombas. En el caos, Klemperer se arrancó la estrella amarilla y huyó con su mujer. Sobrevivió a la guerra. "
   "Sus diarios, escritos en secreto durante todo el nazismo, son hoy uno de los testimonios más importantes de aquellos años.", M,
   bg='libro',
   html=H('left', ('h3', 'la estrella amarilla', 'Se arranca la estrella amarilla'), ('h2 amber tw', 'sobrevivio a la guerra', 'Sobrevive'),
          ('h3 dim', 'sus diarios', 'Sus diarios: un testimonio único', G)))

# ======================= LAS CIFRAS =======================
sc("¿Cuántas personas murieron? Esta es la gran batalla de Dresde, la que empezó después de las bombas. Pocos días después del ataque, la propaganda de Goebbels difundió por el mundo cifras de más de 200.000 muertos.", T,
   bg='propaganda',
   html=H('center', ('h3', 'cuantas personas murieron', '¿Cuántos murieron?'), ('big red', 'mas de 200.000', '200.000'), ('h3 dim', 'la propaganda de goebbels', 'según la propaganda de Goebbels', G)))
sc("Era una cifra falsa, inflada a propósito: Goebbels quería presentar a los aliados como criminales y ganar la simpatía de los países neutrales. "
   "Durante la Guerra Fría, la Alemania comunista usó Dresde para acusar a los occidentales, y mantuvo cifras muy altas.", T,
   bg='propaganda',
   html=H('left', ('h2 red tw', 'una cifra falsa', 'Falsa, inflada a propósito'), ('h3', 'paises neutrales', 'Para ganar a los neutrales'),
          ('h3 dim', 'la alemania comunista', 'La RDA mantuvo cifras altas', G)))
sc("En los años sesenta, el escritor británico David Irving difundió cifras de más de 100.000 muertos, y llegó a apoyarse en un documento de la época que resultó ser una falsificación. "
   "Décadas después, un tribunal británico lo declaró negacionista del Holocausto y manipulador de la historia.", T,
   bg='documentos',
   html=H('left', ('h2 tw', 'david irving', 'David Irving'), ('h3 red', 'una falsificacion', 'Cifras infladas · un documento falso'),
          ('h3 dim', 'negacionista del holocausto', 'Declarado negacionista por un tribunal', G)))
sc("Para aclararlo, la ciudad de Dresde creó en 2004 una comisión de historiadores. Durante seis años revisaron registros de cementerios, listas de desaparecidos, archivos de la policía y testimonios. "
   "En 2010 publicaron su conclusión: murieron hasta 25.000 personas.", I,
   bg='documentos',
   html=H('center', ('h3', 'una comision de historiadores', 'Comisión de historiadores (2004-2010)'), ('big red', 'hasta 25.000', '25.000'),
          ('h3', 'murieron', 'muertos como máximo', G)))
sc("Veinticinco mil personas: una tragedia enorme. Pero ocho veces menos que la cifra de la propaganda nazi. Y menos que en Hamburgo. "
   "Aun así, hoy algunos grupos de extrema derecha siguen usando las cifras falsas, y hablan de un «holocausto de bombas» para comparar a los aliados con los nazis.", T,
   bg='ruinas',
   html=H('left', ('h3', 'una tragedia enorme', 'Una tragedia enorme…'), ('h3 dim', 'ocho veces menos', '…ocho veces menos que la propaganda'),
          ('h2 red tw', 'holocausto de bombas', '«Holocausto de bombas»: manipulación', G)))

# ======================= EL DEBATE =======================
sc("Entonces, ¿fue Dresde un crimen de guerra? Los historiadores no se ponen de acuerdo, y el debate sigue abierto. Unos recuerdan que era un objetivo militar legítimo: un nudo de comunicaciones y una ciudad con industria de guerra, "
   "en una guerra que Alemania había empezado.", I,
   bg='mapa',
   html=H('left', ('h2 tw', 'un crimen de guerra', '¿Un crimen de guerra?'), ('h3', 'objetivo militar legitimo', 'Unos: objetivo militar legítimo'),
          ('h3 dim', 'alemania habia empezado', 'En una guerra que empezó Alemania', G)))
sc("Otros señalan que, en febrero de 1945, la guerra estaba casi ganada, que el ataque se dirigió al centro histórico y no a las fábricas, y que la ciudad estaba llena de civiles y refugiados. "
   "Para ellos, fue un castigo desproporcionado.", T,
   bg='ruinas',
   html=H('left', ('h3', 'casi ganada', 'Otros: la guerra estaba casi ganada'), ('h3', 'al centro historico', 'Atacaron el centro, no las fábricas'),
          ('h2 red tw', 'desproporcionado', 'Un castigo desproporcionado', G)))
sc("Hasta Churchill tomó distancia. El 28 de marzo de 1945 escribió a sus jefes militares que había llegado el momento de revisar si se bombardeaban ciudades alemanas «simplemente para aumentar el terror». "
   "Le pidieron que retirara la nota, y la reescribió con palabras más suaves.", T,
   side='right',
   html=H('left', ('date', 'el 28 de marzo de 1945', '28 de marzo de 1945'), ('h2 tw', 'churchill', 'Churchill duda'),
          ('q', 'para aumentar el terror', '«Simplemente para aumentar el terror»', G)))
sc("Arthur Harris nunca se arrepintió. Defendió hasta su muerte que los bombardeos acortaron la guerra. En 1992, la inauguración de una estatua suya en Londres provocó protestas en Alemania e Inglaterra, "
   "y la estatua tuvo que estar vigilada durante meses.", I,
   side='right',
   html=H('left', ('h2 tw', 'arthur harris', 'Arthur Harris'), ('h3', 'nunca se arrepintio', 'Nunca se arrepintió'), ('h3 red', 'en 1992', '1992: su estatua, entre protestas', G)))
sc("Las tripulaciones también pagaron un precio. El Mando de Bombarderos perdió a unos 55.000 aviadores durante la guerra, casi la mitad de los que volaron. "
   "Durante décadas, muchos se sintieron olvidados por su propio país por culpa de Dresde.", M,
   bg='lancaster',
   html=H('center', ('big', 'unos 55.000', '55.000'), ('h3', 'aviadores', 'aviadores británicos muertos'), ('h3 dim', 'se sintieron olvidados', 'Olvidados por su propio país', G)))

# ======================= RECONSTRUCCIÓN =======================
sc("Después de la guerra, Dresde quedó en la Alemania comunista. Las ruinas de la Frauenkirche se dejaron tal como estaban, en medio de la ciudad, como un monumento contra la guerra. "
   "Allí se reunían en silencio, cada 13 de febrero, los que no querían olvidar.", M,
   bg='frauenkirche_ruinas',
   html=H('left', ('h3', 'la alemania comunista', 'En la RDA'), ('h2 tw', 'tal como estaban', 'Las ruinas, tal como estaban'), ('h3 amber', 'cada 13 de febrero', 'Cada 13 de febrero, velas', G)))
sc("En 1959, Dresde se hermanó con Coventry, la ciudad inglesa destruida por la Luftwaffe en 1940. Dos ciudades bombardeadas por los dos bandos decidieron convertir sus ruinas en un mensaje de reconciliación. "
   "La Alemania comunista reconstruyó también el Zwinger y la ópera Semper, que reabrió en 1985.", I,
   bg='frauenkirche_hoy',
   html=H('left', ('date', 'en 1959', '1959'), ('h2 amber tw', 'coventry', 'Dresde y Coventry, hermanadas'),
          ('h3 dim', 'la opera semper', 'La ópera Semper reabre en 1985', G)))
sc("Tras la caída del Muro, se decidió reconstruir la iglesia con las piedras originales. Los arquitectos numeraron miles de bloques ennegrecidos y los volvieron a colocar en su sitio. "
   "Por eso hoy la fachada parece un tablero de ajedrez: piedras claras nuevas y piedras oscuras de 1945.", I,
   bg='frauenkirche_hoy',
   html=H('left', ('h3', 'las piedras originales', 'Con las piedras originales'), ('h3', 'numeraron miles de bloques', 'Miles de bloques numerados'),
          ('h2 amber tw', 'un tablero de ajedrez', 'Un tablero de ajedrez: piedras nuevas y de 1945', G)))
sc("La cruz dorada que corona la cúpula la regalaron ciudadanos británicos. El orfebre que la hizo era hijo de uno de los pilotos que habían bombardeado Dresde. "
   "La iglesia volvió a abrirse en octubre de 2005.", M,
   bg='frauenkirche_hoy',
   html=H('left', ('h3', 'la cruz dorada', 'La cruz dorada'), ('h2 amber tw', 'hijo de uno de los pilotos', 'Hecha por el hijo de un piloto del bombardeo'),
          ('date', 'en octubre de 2005', 'Reabierta en 2005', G)))
sc("En los años siguientes se reconstruyeron también las casas barrocas de la plaza que rodea la iglesia, el Neumarkt. "
   "Hoy, quien pasea por allí ve una ciudad que parece antigua, pero que en gran parte tiene menos de veinte años.", I,
   bg='frauenkirche_hoy',
   html=H('left', ('h2 tw', 'el neumarkt', 'El Neumarkt'), ('h3 amber', 'menos de veinte anos', 'Parece antigua… pero es casi nueva', G)))
sc("Hoy, cada 13 de febrero, miles de vecinos de Dresde forman una cadena humana alrededor del centro histórico. Es una forma de recordar a las víctimas, "
   "y también de impedir que la extrema derecha se apropie de su memoria.", M,
   bg='frauenkirche_hoy',
   html=H('center', ('h2 tw', 'una cadena humana', 'Una cadena humana'), ('h3 dim', 'la extrema derecha', 'Contra la manipulación de la memoria', G)))

# ======================= CIERRE =======================
sc("Dresde no fue ni el mayor bombardeo de la guerra ni el más mortífero. Pero se convirtió en un símbolo para alemanes, británicos y estadounidenses: de lo que puede hacer la guerra total a una ciudad, "
   "y de cómo las cifras de una tragedia pueden convertirse en un arma.", M,
   bg='ruinas',
   html=H('center', ('h3', 'ni el mas mortifero', 'Ni el mayor, ni el más mortífero'), ('h2 tw', 'un simbolo', 'Pero sí un símbolo', G)))
sc("Porque en la guerra, la primera víctima suele ser la verdad. Y recordar bien a los muertos también significa contarlos bien, sin inflarlos ni esconderlos.", M,
   bg='frauenkirche_ruinas',
   html=H('center', ('q', 'la primera victima', 'En la guerra, la primera víctima suele ser la verdad.<br>Recordar a los muertos también es contarlos bien.')))
sc("En el próximo capítulo viajamos a Núremberg, a los juicios contra los jefes nazis. Y a una pregunta que pocos conocen: qué se hizo con los cuerpos de los ejecutados. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿crees que el bombardeo de Dresde estuvo justificado?", M,
   bg='ruinas',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Núremberg</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Comisión de Historiadores de Dresde (informe final, 2010), RAF Museum, Air Force Historical Support Division (USAF), '
        'Frederick Taylor («Dresde», 2004), Victor Klemperer («Quiero dar testimonio hasta el final»), Kurt Vonnegut («Matadero cinco»), International Churchill Society. '
        'Imágenes: Bundesarchiv, Deutsche Fotothek, IWM, USAF y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Dresde', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/ruinas.jpg', 'fy': 0.5, 'l1': '¿200.000', 'l2': 'o 25.000?'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
