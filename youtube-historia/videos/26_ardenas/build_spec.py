# Genera spec.json del episodio 26 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada de cadáveres (tampoco Malmedy); los crímenes se cuentan con palabras y fotos sin víctimas.
# Fuentes: US Army Center of Military History, National WWII Museum, USHMM, NARA (Prologue), Britannica.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'nieve'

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
sc("22 de diciembre de 1944. En una ciudad belga rodeada por la nieve y por el ejército alemán, un general estadounidense recibe una carta que le exige rendirse. "
   "Su respuesta cabe en una sola palabra. Y pasará a la historia.", T,
   bg='bastogne', shade=True,
   html=H('center', ('date', 0, '22 de diciembre de 1944'), ('big', 0.3, 'Bastogne'),
          ('h2 red tw', 'una sola palabra', 'Una sola palabra', 'margin-top:20px')))
sc("Esta es la historia de la batalla de las Ardenas: la última gran ofensiva de Hitler en el oeste, la mayor batalla del ejército estadounidense en la Segunda Guerra Mundial, y el invierno en que casi todo salió mal.", M,
   bg='nieve', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 26'), ('h1', 'la batalla de las ardenas', 'Las Ardenas'),
          ('date', 'el invierno', 'La última apuesta de Hitler', G)))

# ======================= LA APUESTA =======================
sc("En otoño de 1944, Alemania estaba perdiendo la guerra en todos los frentes. Los aliados habían liberado Francia y Bélgica, y los soviéticos avanzaban por el este. "
   "Muchos generales alemanes pensaban que solo quedaba resistir.", I,
   bg='mapa',
   html=H('left', ('date', 'en otono de 1944', 'Otoño de 1944'), ('h3', 'perdiendo la guerra', 'Perdiendo en todos los frentes'),
          ('h2 tw', 'solo quedaba resistir', '«Solo queda resistir»', G)))
sc("Hitler pensaba otra cosa. Quería lanzar un ataque por sorpresa a través de las Ardenas, una zona de bosques y colinas entre Bélgica y Luxemburgo, llegar hasta el puerto de Amberes "
   "y partir en dos a los ejércitos británico y estadounidense.", T,
   bg='mapa',
   html=H('left', ('h3', 'un ataque por sorpresa', 'Un ataque por sorpresa'), ('h2 tw', 'las ardenas', 'Las Ardenas'),
          ('h3 amber', 'el puerto de amberes', 'Objetivo: Amberes', G)))
sc("Era el mismo camino por el que los tanques alemanes habían sorprendido a Francia en 1940. Hitler soñaba con repetirlo: si los aliados se dividían, quizá aceptarían una paz por separado "
   "y él podría volcarse contra los soviéticos.", I,
   bg='mapa',
   html=H('left', ('date', 'en 1940', 'Como en 1940'), ('h2 red tw', 'una paz por separado', '¿Una paz por separado?', G)))
sc("Sus generales sabían que no tenían fuerzas para llegar tan lejos. El mariscal Gerd von Rundstedt diría después que el plan no tenía ninguna posibilidad. "
   "Pero nadie se atrevió a decirle que no a Hitler, menos aún después del atentado de julio.", I,
   bg='rundstedt',
   html=H('left', ('h2 tw', 'gerd von rundstedt', 'Gerd von Rundstedt'), ('h3 red', 'ninguna posibilidad', '«Ninguna posibilidad»'),
          ('h3 dim', 'despues del atentado', 'Nadie se atrevía a decir que no', G)))
sc("Hitler dirigió la ofensiva desde un cuartel general escondido en Alemania, cerca de la frontera, el Nido del Águila. Muchas de las tropas que reunió eran divisiones nuevas de granaderos del pueblo, "
   "con chicos muy jóvenes y hombres mayores, mezclados con veteranos y con unidades de élite de las SS.", I,
   bg='soldados_alemanes',
   html=H('left', ('h3', 'el nido del aguila', 'Cuartel general: el Nido del Águila'), ('h3', 'granaderos del pueblo', 'Granaderos del pueblo'),
          ('h2 red tw', 'chicos muy jovenes', 'Chicos jóvenes y hombres mayores', G)))
sc("El plan se preparó en el máximo secreto. Su nombre en clave era Guardia en el Rin, para que pareciera un plan defensivo. "
   "Durante semanas, los alemanes reunieron en silencio más de 200.000 soldados y cientos de carros de combate en los bosques.", T,
   bg='nieve',
   html=H('left', ('h3', 'guardia en el rin', '«Guardia en el Rin»'), ('h3', 'en silencio', 'Preparado en silencio'),
          ('h2 red tw', 'mas de 200.000', 'Más de 200.000 soldados', G)))

# ======================= EL FRENTE TRANQUILO =======================
sc("Al otro lado, el frente de las Ardenas era el sector más tranquilo de todo el oeste. Los estadounidenses lo usaban para descansar a divisiones agotadas y para foguear a soldados recién llegados. "
   "Había muy pocos hombres para un frente muy largo.", I,
   bg='frente',
   html=H('left', ('h3', 'el sector mas tranquilo', 'El sector más tranquilo'), ('h3', 'recien llegados', 'Divisiones agotadas o novatas'),
          ('h2 red tw', 'muy pocos hombres', 'Pocos hombres, mucho frente', G)))
sc("Los mandos aliados no creían que Alemania pudiera atacar. Algunos informes advertían de movimientos de tropas, pero se ignoraron. "
   "Y el tiempo jugaba a favor de Hitler: niebla, nubes bajas y nieve. Los aviones aliados, su gran ventaja, no podían despegar.", T,
   bg='frente',
   html=H('left', ('h3', 'no creian', 'Nadie esperaba un ataque'), ('h3', 'se ignoraron', 'Avisos ignorados'),
          ('h2 tw', 'niebla, nubes bajas', 'Niebla · nubes · nieve', G)))

# ======================= EL ATAQUE =======================
sc("El 16 de diciembre de 1944, a las cinco y media de la mañana, miles de cañones alemanes abrieron fuego a lo largo de unos 130 kilómetros de frente. "
   "Después, entre la niebla, avanzaron los carros de combate y la infantería.", T,
   bg='ataque',
   html=H('left', ('date', 'el 16 de diciembre de 1944', '16 de diciembre · 5:30'), ('h3', 'miles de canones', 'Miles de cañones'),
          ('h2 red tw', 'entre la niebla', 'Ataque entre la niebla', G)))
sc("La sorpresa fue total. Unidades estadounidenses enteras quedaron rodeadas. En el Schnee Eifel, dos regimientos de una división recién llegada, la 106, quedaron cercados. "
   "Unos 7.000 hombres se rindieron: fue una de las peores derrotas del ejército de Estados Unidos en Europa.", T,
   bg='prisioneros',
   html=H('left', ('h2 red tw', 'la sorpresa fue total', 'Sorpresa total'), ('h3', 'la 106', 'La 106.ª División'),
          ('big', 'unos 7.000', '7.000'), ('h3 dim', 'se rindieron', 'prisioneros', G)))
sc("Pero en muchos sitios, pequeños grupos de soldados aguantaron. Cocineros, conductores y oficinistas cogieron un fusil. En cruces de carreteras y pueblos, "
   "retrasaron a los alemanes horas o días. Y en esa ofensiva, cada hora contaba.", I,
   bg='frente',
   html=H('left', ('h3', 'pequenos grupos', 'Pequeños grupos aguantan'), ('h3', 'cocineros, conductores', 'Cocineros · conductores · oficinistas'),
          ('h2 amber tw', 'cada hora contaba', 'Cada hora contaba', G)))

# ======================= LOS FALSOS SOLDADOS =======================
sc("Esa misma noche, Eisenhower comprendió que no era un ataque local y envió sus únicas reservas: dos divisiones de paracaidistas, la 82 y la 101, que descansaban en Francia. "
   "Salieron en camiones abiertos, de noche, bajo el frío.", I,
   bg='eisenhower',
   html=H('left', ('h2 tw', 'eisenhower', 'Eisenhower reacciona'), ('h3', 'sus unicas reservas', 'Sus únicas reservas'),
          ('h3 amber', 'la 82 y la 101', '82.ª y 101.ª Aerotransportadas', G)))
sc("En el norte, el pueblo de Saint-Vith resistió casi una semana gracias a una mezcla de unidades, entre ellas la 7.ª División Acorazada. Aquellos días perdidos destrozaron el calendario alemán, "
   "que contaba con cruzar el río Mosa en solo cuatro días.", I,
   bg='frente',
   html=H('left', ('h2 tw', 'saint-vith', 'Saint-Vith'), ('h3', 'casi una semana', 'Casi una semana de resistencia'),
          ('h3 red', 'en solo cuatro dias', 'Plan alemán: el Mosa en 4 días', G)))
sc("Hitler tenía otra sorpresa preparada. El oficial de las SS Otto Skorzeny había formado una unidad de soldados alemanes que hablaban inglés, con uniformes y vehículos estadounidenses. "
   "Debían infiltrarse tras las líneas, cambiar señales y sembrar el caos.", T,
   bg='skorzeny',
   html=H('left', ('h2 tw', 'otto skorzeny', 'Otto Skorzeny'), ('h3', 'hablaban ingles', 'Alemanes que hablaban inglés'),
          ('h3 red', 'uniformes', 'Con uniformes estadounidenses', G)))
sc("Fueron pocos, pero el miedo que provocaron fue enorme. En los controles, los soldados estadounidenses hacían preguntas que solo un americano sabría contestar: sobre béisbol, estrellas de cine o la capital de cada estado. "
   "Hasta generales fueron retenidos por equivocarse.", I,
   bg='control',
   html=H('left', ('h3', 'el miedo', 'El miedo se extiende'), ('h2 amber tw', 'sobre beisbol', 'Preguntas sobre béisbol'),
          ('h3 dim', 'hasta generales', 'Hasta generales retenidos', G)))

# ======================= MALMEDY =======================
sc("El 17 de diciembre, cerca de la ciudad belga de Malmedy, una columna de las SS mandada por Joachim Peiper capturó a un grupo de soldados estadounidenses. "
   "Los reunieron en un campo junto a un cruce de carreteras. Y abrieron fuego contra ellos.", T,
   bg='peiper',
   html=H('left', ('date', 'el 17 de diciembre', '17 de diciembre'), ('h2 tw', 'joachim peiper', 'Joachim Peiper'),
          ('h3 red', 'abrieron fuego', 'Disparan contra los prisioneros', G)))
sc("Murieron más de ochenta prisioneros. Algunos sobrevivieron haciéndose los muertos en la nieve y escaparon. La noticia corrió por todo el frente, "
   "y muchos soldados juraron no rendirse jamás ante las SS. En los días siguientes, la misma unidad mató también a civiles belgas en varios pueblos.", M,
   bg='nieve',
   html=H('left', ('h2 red tw', 'mas de ochenta', 'Más de 80 prisioneros asesinados'), ('h3', 'haciendose los muertos', 'Algunos se salvaron fingiendo estar muertos'),
          ('h3 dim', 'civiles belgas', 'También civiles belgas', G)))
sc("Ese mismo día, en el pueblo belga de Wereth, once soldados estadounidenses negros de una unidad de artillería se refugiaron en la casa de una familia. Fueron capturados por las SS y asesinados. "
   "Durante décadas casi nadie los recordó. Hoy tienen allí un monumento.", M,
   bg='nieve',
   html=H('left', ('h2 tw', 'wereth', 'Wereth'), ('h3 red', 'once soldados', 'Once soldados negros asesinados'),
          ('h3 dim', 'un monumento', 'Hoy, un monumento', G)))
sc("Peiper fue juzgado después de la guerra y condenado a muerte, pero la pena se conmutó y salió de prisión en 1956. Murió en 1976 en Francia, en el incendio de su casa. "
   "Nunca se aclaró quién lo provocó.", I,
   bg='peiper',
   html=H('left', ('h3', 'condenado a muerte', 'Condenado a muerte…'), ('h3', 'salio de prision en 1956', '…libre en 1956'),
          ('h2 tw', 'murio en 1976', '1976: muere en un incendio', G)))

# ======================= BASTOGNE =======================
sc("Mientras tanto, todo el mundo miraba a una pequeña ciudad belga: Bastogne. Allí se cruzaban siete carreteras. Quien la tuviera podía mover sus tropas por toda la región. "
   "Los alemanes la necesitaban para seguir avanzando.", I,
   bg='bastogne',
   html=H('left', ('h2 tw', 'bastogne', 'Bastogne'), ('h3', 'siete carreteras', 'Un cruce de siete carreteras'),
          ('h3 amber', 'la necesitaban', 'Los alemanes la necesitan', G)))
sc("Los estadounidenses enviaron a toda prisa a la 101.ª División Aerotransportada, los paracaidistas. Llegaron en camiones, muchos sin ropa de invierno, con poca munición. "
   "El 20 de diciembre, la ciudad quedó completamente rodeada.", T,
   bg='paracaidistas',
   html=H('left', ('h2 tw', 'division aerotransportada', '101.ª Aerotransportada'), ('h3', 'sin ropa de invierno', 'Sin ropa de invierno, poca munición'),
          ('h3 red', 'completamente rodeada', '20 de diciembre: rodeados', G)))
sc("Hacía uno de los inviernos más fríos que se recordaban. Los soldados dormían en agujeros cavados en la tierra helada. Muchos sufrieron congelaciones en los pies. "
   "Los heridos se amontonaban en sótanos y en una iglesia, con pocos médicos y casi sin medicinas.", M,
   bg='trinchera',
   html=H('left', ('h3', 'los inviernos mas frios', 'Un invierno helador'), ('h3', 'agujeros cavados', 'Dormir en agujeros'),
          ('h2 red tw', 'congelaciones', 'Pies congelados', G)))
sc("Los estadounidenses improvisaban como podían. Faltaba ropa blanca para camuflarse en la nieve, así que muchos usaron sábanas y manteles de las casas belgas. "
   "Los vecinos de Bastogne compartieron sus sótanos, su comida y su miedo con los soldados.", I,
   bg='trinchera',
   html=H('left', ('h3', 'improvisaban', 'Improvisar'), ('h3', 'sabanas y manteles', 'Camuflaje con sábanas y manteles'),
          ('h2 amber tw', 'compartieron sus sotanos', 'Los vecinos compartieron sus sótanos', G)))
sc("El 22 de diciembre, cuatro alemanes con una bandera blanca se acercaron a las líneas estadounidenses. Llevaban un ultimátum: si la ciudad no se rendía en dos horas, la artillería la arrasaría.", T,
   bg='bastogne',
   html=H('left', ('date', 'el 22 de diciembre', '22 de diciembre'), ('h3', 'una bandera blanca', 'Bajo bandera blanca'),
          ('h2 red tw', 'en dos horas', '«Rendíos en dos horas»', G)))
sc("El general Anthony McAuliffe, que mandaba la defensa, leyó el papel y dijo: «Nuts», algo así como «¡Narices!». Sus oficiales le sugirieron que esa fuera la respuesta oficial. "
   "Y así se envió, por escrito: «Al comandante alemán: ¡Narices!».", T,
   bg='mcauliffe',
   html=H('left', ('h2 tw', 'anthony mcauliffe', 'Anthony McAuliffe'), ('big', 'nuts', '«NUTS!»'),
          ('h3 amber', 'al comandante aleman', '«Al comandante alemán…»', G)))
sc("Los alemanes no entendieron la palabra, que era una expresión de argot. Un oficial estadounidense se la tradujo a su manera: «Significa que os vayáis al infierno». "
   "Desde entonces, «Nuts» es una de las respuestas más famosas de la historia militar.", I,
   bg='mcauliffe',
   html=H('left', ('h3', 'no entendieron', 'Los alemanes no lo entendieron'), ('q', 'al infierno', '«Que os vayáis al infierno»', G)))

# ======================= EL GIRO =======================
sc("En Bastogne, dos enfermeras belgas trabajaron día y noche con los heridos: Renée Lemaire y Augusta Chiwy, hija de un belga y de una mujer congoleña, nacida en África. "
   "En Nochebuena, una bomba alemana cayó sobre el puesto de socorro. Renée Lemaire murió bajo los escombros.", M,
   bg='bastogne',
   html=H('left', ('h3', 'renee lemaire', 'Renée Lemaire'), ('h3', 'augusta chiwy', 'Augusta Chiwy'),
          ('h2 red tw', 'en nochebuena', 'Nochebuena: una bomba sobre los heridos', G)))
sc("Esa misma Navidad, McAuliffe envió a sus soldados un mensaje. «¿Qué tiene de feliz todo esto?, os preguntaréis», escribía. Hacía frío, estaban lejos de casa. Pero les recordaba lo que habían conseguido: resistir rodeados y decirle al enemigo lo que pensaban de él.", M,
   bg='mcauliffe',
   html=H('left', ('date', 'esa misma navidad', 'Navidad de 1944'), ('q', 'que tiene de feliz', '«¿Qué tiene de feliz todo esto?»', G)))
sc("El 19 de diciembre, en una reunión de urgencia, Eisenhower preguntó a sus generales quién podía ayudar a Bastogne. El general George Patton dijo que podía atacar con tres divisiones en cuarenta y ocho horas. "
   "Los demás pensaron que exageraba.", I,
   bg='patton',
   html=H('left', ('date', 'el 19 de diciembre', '19 de diciembre'), ('h2 tw', 'george patton', 'George Patton'),
          ('h3 amber', 'cuarenta y ocho horas', '«En 48 horas»', G)))
sc("No exageraba. Su estado mayor ya había preparado el plan. El Tercer Ejército dio un giro de noventa grados en plena nieve y avanzó hacia el norte: "
   "decenas de miles de hombres y vehículos por carreteras heladas en pocos días.", T,
   bg='patton',
   html=H('left', ('h3', 'no exageraba', 'No exageraba'), ('h2 tw', 'noventa grados', 'Un giro de 90 grados'),
          ('h3', 'carreteras heladas', 'Por carreteras heladas', G)))
sc("Y el 23 de diciembre ocurrió algo que los soldados de Bastogne nunca olvidaron: el cielo se despejó. Cientos de aviones aliados volvieron a volar. "
   "Unos lanzaron paracaídas con munición, comida y medicinas sobre la ciudad. Otros atacaron las columnas alemanas.", T,
   bg='aviones',
   html=H('left', ('date', 'el 23 de diciembre', '23 de diciembre'), ('h2 amber tw', 'el cielo se despejo', 'El cielo se despeja'),
          ('h3', 'paracaidas con municion', 'Munición y medicinas en paracaídas', G)))
sc("El 26 de diciembre, los primeros carros de combate de Patton rompieron el cerco y llegaron a Bastogne. La ciudad había resistido. "
   "Aquellos paracaidistas se pusieron a sí mismos un apodo que se hizo famoso: «los maltrechos bastardos de Bastogne».", T,
   bg='bastogne',
   html=H('left', ('date', 'el 26 de diciembre', '26 de diciembre'), ('h2 tw', 'rompieron el cerco', 'Se rompe el cerco'),
          ('h3 amber', 'los maltrechos bastardos', '«Los maltrechos bastardos de Bastogne»', G)))

# ======================= SIN GASOLINA =======================
sc("Mientras tanto, la punta del ataque alemán se había quedado sin fuerzas a pocos kilómetros del río Mosa. Nunca llegó a cruzarlo. "
   "Uno de sus grandes problemas era la gasolina: los alemanes contaban con capturar los depósitos de combustible aliados, y no lo consiguieron.", I,
   bg='carros',
   html=H('left', ('h3', 'el rio mosa', 'A las puertas del Mosa'), ('h2 red tw', 'la gasolina', 'Sin gasolina'),
          ('h3 dim', 'capturar los depositos', 'No capturaron los depósitos', G)))
sc("Entre los capturados de los primeros días había un joven soldado de la 106.ª División: Kurt Vonnegut. Los prisioneros estadounidenses, más de 20.000 en toda la batalla, caminaron durante días por la nieve hacia campos en Alemania. "
   "A Vonnegut lo llevaron a Dresde, donde sobrevivió al bombardeo que contamos en el capítulo 22.", I,
   bg='prisioneros',
   html=H('left', ('h3', 'kurt vonnegut', 'Kurt Vonnegut, prisionero'), ('h3', 'mas de 20.000', 'Más de 20.000 prisioneros'),
          ('h2 tw', 'a dresde', 'Destino: Dresde', G)))
sc("La columna de Peiper, la que había cometido la matanza de Malmedy, acabó atrapada en el pueblo de La Gleize, sin gasolina. El 24 de diciembre abandonó sus vehículos "
   "y regresó a pie, de noche, por los bosques. Solo una pequeña parte de sus hombres volvió a las líneas alemanas.", I,
   bg='carros',
   html=H('left', ('h3', 'la gleize', 'La Gleize'), ('h3 red', 'sin gasolina', 'Sin gasolina'),
          ('h2 tw', 'regreso a pie', 'Peiper huye a pie', G)))
sc("Muchos carros de combate alemanes fueron abandonados en las carreteras con los depósitos vacíos. Las tripulaciones los volaban o los dejaban atrás y seguían a pie. "
   "Ya no había forma de llegar a Amberes.", M,
   bg='carros',
   html=H('left', ('h3', 'fueron abandonados', 'Tanques abandonados'), ('h3', 'con los depositos vacios', 'Depósitos vacíos'),
          ('h2 red tw', 'ya no habia forma', 'Amberes, imposible', G)))
sc("El 1 de enero de 1945, la Luftwaffe lanzó su último gran ataque: cientos de aviones contra los aeródromos aliados en Bélgica y Holanda. Destruyó muchos aparatos en tierra, "
   "pero perdió unos 300 aviones y muchos pilotos que ya no podía sustituir. Algunos fueron derribados por error por sus propios cañones antiaéreos.", I,
   bg='aviones',
   html=H('left', ('date', 'el 1 de enero de 1945', '1 de enero de 1945'), ('h3', 'su ultimo gran ataque', 'El último gran ataque de la Luftwaffe'),
          ('h2 red tw', 'unos 300 aviones', 'Unos 300 aviones perdidos', G)))
sc("El nombre de la batalla en inglés, «Battle of the Bulge», la batalla de la protuberancia, viene de la forma que tomó el frente en los mapas: un enorme saliente que se metía en las líneas aliadas. "
   "Durante enero, los aliados lo fueron aplastando por los dos lados.", I,
   bg='mapa',
   html=H('left', ('h2 tw', 'battle of the bulge', '«Battle of the Bulge»'), ('h3', 'un enorme saliente', 'Un saliente en el mapa'),
          ('h3 amber', 'por los dos lados', 'Aplastado por los dos lados', G)))
sc("Hitler aún lanzó otro ataque, más pequeño, la Operación Viento del Norte, en Alsacia, la noche de fin de año. Tampoco consiguió nada decisivo. "
   "El 8 de enero empezó a ordenar la retirada de algunas de sus tropas de las Ardenas.", I,
   bg='mapa',
   html=H('left', ('h3', 'viento del norte', 'Operación Viento del Norte'), ('h3 dim', 'nada decisivo', 'Nada decisivo'),
          ('h2 tw', 'el 8 de enero', '8 de enero: retirada', G)))
sc("Hubo también tensiones entre los aliados. El 20 de diciembre, Eisenhower había puesto al mariscal británico Montgomery al frente de las tropas del norte, incluidos dos ejércitos estadounidenses. Montgomery dio después una rueda de prensa en la que pareció atribuirse la victoria. "
   "Los generales estadounidenses se indignaron, y Churchill tuvo que reconocer ante el Parlamento que la batalla la habían librado sobre todo los estadounidenses.", I,
   bg='montgomery',
   html=H('left', ('h2 tw', 'montgomery', 'Montgomery'), ('h3 red', 'atribuirse la victoria', '¿Se atribuyó la victoria?'),
          ('h3 amber', 'sobre todo los estadounidenses', 'Churchill: «una batalla americana»', G)))

# ======================= EL PRECIO =======================
sc("La batalla terminó el 25 de enero de 1945, cuando el frente volvió a estar donde estaba en diciembre. Participaron en ella más de medio millón de soldados estadounidenses. "
   "Fue la mayor batalla del ejército de Estados Unidos en toda la guerra.", I,
   bg='frente',
   html=H('left', ('date', 'el 25 de enero de 1945', '25 de enero de 1945'), ('h3', 'mas de medio millon', 'Más de medio millón de soldados'),
          ('h2 tw', 'la mayor batalla', 'La mayor batalla del ejército de EE. UU.', G)))
sc("Según el ejército de Estados Unidos, sus fuerzas sufrieron unas 75.000 bajas, entre ellas unos 19.000 muertos. Los alemanes perdieron todavía más hombres, y cientos de carros de combate y aviones que ya no podían reponer. "
   "Miles de civiles belgas y luxemburgueses murieron también.", M,
   bg='cementerio',
   html=H('left', ('big', 'unos 19.000', '19.000'), ('h3', 'unas 75.000 bajas', 'muertos · 75.000 bajas'),
          ('h3 red', 'miles de civiles', 'Miles de civiles', G)))
sc("Y hubo una consecuencia que Hitler no había calculado. Para la ofensiva había usado sus últimas reservas. Cuando los soviéticos lanzaron su gran ataque en el este, en enero de 1945, "
   "Alemania ya no tenía con qué frenarlos. En pocas semanas llegaron al río Óder, a unos 70 kilómetros de Berlín.", T,
   bg='mapa',
   html=H('left', ('h3', 'sus ultimas reservas', 'Sus últimas reservas'), ('h3', 'en enero de 1945', 'Ofensiva soviética, enero de 1945'),
          ('h2 red tw', 'a unos 70 kilometros de berlin', 'A 70 km de Berlín', G)))

# ======================= MEMORIA =======================
sc("Hoy, en Bastogne hay un gran monumento en forma de estrella, el Mardasson, con los nombres de los estados de Estados Unidos. Cada diciembre, la ciudad celebra el aniversario "
   "con una fiesta que lleva el nombre de la respuesta de McAuliffe: el «Nuts Weekend».", I,
   bg='mardasson',
   html=H('left', ('h2 tw', 'el mardasson', 'El Mardasson'), ('h3', 'cada diciembre', 'Cada diciembre, aniversario'),
          ('h3 amber', 'nuts weekend', '«Nuts Weekend»', G)))
sc("En el cementerio estadounidense de Luxemburgo descansan miles de soldados que murieron en la batalla. Entre ellos está el propio Patton, "
   "que murió tras un accidente de coche en diciembre de 1945 y, como era su deseo, fue enterrado junto a sus hombres.", M,
   bg='cementerio',
   html=H('left', ('h3', 'cementerio estadounidense de luxemburgo', 'Cementerio estadounidense de Luxemburgo'), ('h2 tw', 'el propio patton', 'Patton, entre sus hombres', G)))

# ======================= CIERRE =======================
sc("La batalla de las Ardenas fue la última apuesta de un dictador que ya había perdido. Le costó a Alemania sus últimas reservas, y a miles de familias de los dos bandos, a sus hijos.", M,
   bg='nieve',
   html=H('center', ('h3', 'la ultima apuesta', 'La última apuesta…'), ('h2 red tw', 'a sus hijos', '…pagada por miles de familias', G)))
sc("Porque a veces una batalla no se gana con más tanques, sino con un grupo de hombres helados que se niegan a rendirse, y una sola palabra escrita en un papel.", M,
   bg='bastogne',
   html=H('center', ('q', 'porque a veces', 'A veces una batalla no se gana con más tanques,<br>sino con hombres que se niegan a rendirse.')))
sc("En el próximo capítulo viajamos al desierto: El Alamein, la batalla en la que Rommel empezó a perder. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿qué habrías respondido tú al ultimátum de Bastogne?", M,
   bg='nieve',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">El Alamein</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: US Army Center of Military History, National WWII Museum, NARA (Prologue Magazine), '
        'United States Holocaust Memorial Museum, Encyclopaedia Britannica. Imágenes y película: US Army Signal Corps, NARA, Bundesarchiv e IWM (créditos en la descripción). '
        'Cifras de bajas aproximadas.</div></div>')

spec = dict(title='Batalla de las Ardenas', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/mcauliffe.jpg', 'fy': 0.08, 'l1': 'Su respuesta:', 'l2': '«NUTS!»'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
