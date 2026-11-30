# Genera spec.json del episodio 24 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada de cadáveres ni heridos en primer plano. Las cifras con «unos», «casi».
# Fuentes: NPS / USMC History Division (Closing In, J. Alexander), Marine Corps University, National WWII Museum, Britannica, AP (Rosenthal), USMC (paneles 2016 y 2019).
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'playa'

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
sc("23 de febrero de 1945. En lo alto de un volcán, seis hombres levantan un mástil con una bandera. Un fotógrafo dispara casi sin mirar. "
   "Esa foto se convertirá en la imagen más reproducida de la guerra. Tres de esos seis hombres morirían en los días siguientes.", T,
   bg='bandera', shade=True,
   html=H('center', ('date', 0, '23 de febrero de 1945'), ('big', 0.3, 'Iwo Jima'),
          ('h2 red tw', 'tres de esos seis', '3 de los 6 no volvieron', 'margin-top:20px')))
sc("Esta es la historia de Iwo Jima: una isla diminuta donde murieron decenas de miles de hombres en cinco semanas, y de la foto que se convirtió en símbolo, con todo lo que esa imagen no cuenta.", M,
   bg='playa', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 24'), ('h1', 'la historia de iwo jima', 'Iwo Jima'),
          ('date', 'lo que esa imagen no cuenta', 'La isla y la foto', G)))

# ======================= LA ISLA =======================
sc("Iwo Jima significa «isla del azufre». Es un pedazo de roca volcánica de apenas 21 kilómetros cuadrados, a unos 1.200 kilómetros al sur de Tokio. Huele a huevos podridos, no hay agua dulce "
   "y sus playas son de una arena negra y suelta donde los pies se hunden hasta los tobillos.", I,
   bg='mapa',
   html=H('left', ('h3', 'isla del azufre', '«Isla del azufre»'), ('h2 tw', '21 kilometros cuadrados', '21 km²'),
          ('h3 dim', 'arena negra', 'Arena negra y volcánica', G)))
sc("¿Por qué querían esa roca? Por su situación. Estaba a medio camino entre las islas Marianas, de donde despegaban los bombarderos B-29 estadounidenses, y Japón. "
   "Desde Iwo Jima, los japoneses avisaban de los ataques y lanzaban cazas contra los bombarderos.", I,
   bg='b29',
   html=H('left', ('h3', 'a medio camino', 'A medio camino'), ('h3', 'los bombarderos b-29', 'Marianas → Japón'),
          ('h2 tw', 'avisaban de los ataques', 'Un puesto de alerta japonés', G)))
sc("Para los estadounidenses, sus aeródromos serían además un refugio: un lugar donde los B-29 dañados o sin combustible pudieran aterrizar a la vuelta, en lugar de caer al mar. "
   "Y había algo más: Iwo Jima era territorio de Japón. La primera vez que pisarían suelo japonés.", I,
   bg='b29',
   html=H('left', ('h3', 'un refugio', 'Un refugio para los B-29'), ('h2 amber tw', 'territorio de japon', 'Suelo japonés', G)))

# ======================= KURIBAYASHI =======================
sc("Para defender la isla, Tokio envió al general Tadamichi Kuribayashi. Era un oficial poco común: había vivido en Estados Unidos a finales de los años veinte, había viajado por el país "
   "y sabía bien de su enorme capacidad industrial. Sabía que no podía ganar.", I,
   side='right',
   html=H('left', ('h2 tw', 'tadamichi kuribayashi', 'Tadamichi Kuribayashi'), ('h3', 'en estados unidos', 'Vivió en Estados Unidos'),
          ('h3 red', 'no podia ganar', 'Sabía que no podía ganar', G)))
sc("Así que su plan no era ganar, sino hacer que la victoria costara tanta sangre que Estados Unidos se lo pensara antes de invadir Japón. "
   "Para eso rompió con la costumbre japonesa: nada de defender las playas, y nada de cargas suicidas a la desesperada.", T,
   bg='kuribayashi',
   html=H('left', ('h2 red tw', 'tanta sangre', 'Que costara tanta sangre…'), ('h3', 'nada de defender las playas', 'No defender las playas'),
          ('h3', 'nada de cargas suicidas', 'Ni cargas suicidas', G)))
sc("Antes de la guerra, en la isla vivían unos mil civiles japoneses que cultivaban caña de azúcar y extraían azufre. En 1944, el ejército los evacuó a todos. "
   "Iwo Jima quedó solo para los soldados. Muchos de aquellos habitantes nunca pudieron volver a sus casas.", M,
   bg='mapa',
   html=H('left', ('h3', 'unos mil civiles', 'Unos 1.000 civiles'), ('date', 'en 1944', '1944: evacuados'),
          ('h2 tw', 'nunca pudieron volver', 'Nunca volvieron', G)))
sc("Sus unos 21.000 soldados se metieron bajo tierra. Durante meses excavaron, con un calor asfixiante y entre gases de azufre, kilómetros de túneles que unían cientos de búnkeres, cuevas y puestos de tiro. "
   "La isla se convirtió en una fortaleza invisible.", T,
   bg='tunel',
   html=H('left', ('big', 'unos 21.000', '21.000'), ('h3 dim', 'se metieron bajo tierra', 'soldados, bajo tierra'), ('h3', 'kilometros de tuneles', 'Kilómetros de túneles', G),
          ('h2 tw', 'una fortaleza invisible', 'Una fortaleza invisible', G)))
sc("Cada soldado japonés recibió una orden escrita: no morir hasta haber matado a diez enemigos. Kuribayashi escribía cartas a su mujer y a sus hijos. "
   "En ellas les decía que no esperaran volver a verlo.", M,
   bg='tunel',
   html=H('left', ('h2 red tw', 'diez enemigos', '«Mata a diez antes de morir»'), ('h3', 'cartas a su mujer', 'Cartas a su familia'),
          ('h3 dim', 'no esperaran volver', '«No esperéis volver a verme»', G)))

# ======================= EL BOMBARDEO =======================
sc("Los estadounidenses bombardearon Iwo Jima desde el aire durante más de dos meses. Después, durante tres días, los cañones de la flota dispararon contra la isla. "
   "Muchos marines creían que, después de aquello, no quedaría nadie vivo. Algunos mandos calculaban que bastarían unos pocos días para tomar la isla.", I,
   bg='bombardeo',
   html=H('left', ('h3', 'mas de dos meses', 'Más de dos meses de bombas'), ('h3', 'durante tres dias', 'Tres días de cañones'),
          ('h2 tw', 'no quedaria nadie vivo', '«No quedará nadie vivo»', G)))
sc("Se equivocaban. Bajo tierra, los japoneses apenas habían sufrido. La mayoría de sus búnkeres seguían intactos, con los cañones apuntando a las playas. Esperaban.", T,
   bg='tunel',
   html=H('center', ('h2 red tw', 'se equivocaban', 'Se equivocaban'), ('h3', 'seguian intactos', 'Búnkeres intactos'), ('h3 dim', 'esperaban', 'Esperando', G)))

# ======================= EL DESEMBARCO =======================
sc("El 19 de febrero de 1945, a las nueve de la mañana, las primeras oleadas de marines llegaron a la playa. Durante unos minutos, casi no hubo disparos. "
   "Los soldados avanzaban con dificultad por la arena negra, cargados de equipo.", I,
   bg='desembarco',
   html=H('left', ('date', 'el 19 de febrero de 1945', '19 de febrero de 1945 · 9:00'), ('h3', 'casi no hubo disparos', 'Al principio, silencio'),
          ('h3 dim', 'arena negra', 'La arena negra', G)))
sc("Kuribayashi había ordenado esperar a que la playa se llenara de hombres y vehículos. Entonces, la isla entera abrió fuego. "
   "Artillería, morteros y ametralladoras disparaban desde agujeros que los marines no podían ver.", T,
   bg='desembarco',
   html=H('left', ('h3', 'la playa se llenara', 'Esperar a que se llene la playa'), ('h2 red tw', 'la isla entera abrio fuego', 'La isla abre fuego'),
          ('h3', 'no podian ver', 'Enemigos invisibles', G)))
sc("Los vehículos se atascaban en la arena. Los hombres no podían cavar trincheras: la ceniza volcánica se derrumbaba. "
   "Ese primer día desembarcaron unos 30.000 marines. Al anochecer, más de 2.000 eran bajas.", T,
   bg='playa',
   html=H('left', ('h3', 'se atascaban', 'Vehículos atascados'), ('h3', 'unos 30.000 marines', '30.000 marines en tierra'),
          ('h2 red tw', 'mas de 2.000', 'Más de 2.000 bajas el primer día', G)))

# ======================= SURIBACHI =======================
sc("En el extremo sur de la isla se alza el monte Suribachi, un volcán de 169 metros. Desde su cima, los japoneses veían cada movimiento en las playas y dirigían el fuego de su artillería. "
   "Había que tomarlo.", I,
   bg='suribachi',
   html=H('left', ('h2 tw', 'el monte suribachi', 'Monte Suribachi'), ('h3', '169 metros', '169 metros'),
          ('h3 red', 'habia que tomarlo', 'Había que tomarlo', G)))
sc("El 28.º Regimiento de marines tardó cuatro días en rodearlo, cueva a cueva, búnker a búnker, con lanzallamas y granadas. "
   "En la mañana del 23 de febrero, una patrulla de unos cuarenta hombres subió hasta el cráter.", T,
   bg='suribachi',
   html=H('left', ('h3', 'cuatro dias', '4 días de combate'), ('h3', 'cueva a cueva', 'Cueva a cueva'),
          ('h2 tw', 'el 23 de febrero', '23 de febrero: hacia la cima', G)))

# ======================= LAS DOS BANDERAS =======================
sc("Hacia las diez y media, aquellos marines ataron una pequeña bandera a un tubo de hierro y la levantaron en la cima. Desde las playas y los barcos estalló un griterío: los soldados lanzaban vítores y las sirenas de los barcos sonaron.", I,
   bg='bandera1',
   html=H('left', ('date', 'hacia las diez y media', '10:30'), ('h2 tw', 'una pequena bandera', 'La primera bandera'),
          ('h3 amber', 'las sirenas de los barcos', 'Las sirenas de los barcos', G)))
sc("Pero esa no es la bandera de la foto famosa. La primera era pequeña, y casi no se veía desde abajo. Ese momento lo fotografió un fotógrafo de los marines, Louis Lowery. "
   "Su foto existe, pero casi nadie la conoce.", I,
   bg='bandera1',
   html=H('left', ('h2 red tw', 'esa no es la bandera', 'No es la bandera de la foto'), ('h3', 'louis lowery', 'Fotografía de Louis Lowery'),
          ('h3 dim', 'casi nadie la conoce', 'Casi nadie la conoce', G)))
sc("Unas horas después, el mando decidió cambiarla por una más grande, que se viera desde toda la isla. Según varias versiones, el secretario de Marina, James Forrestal, que acababa de desembarcar, "
   "quería la primera bandera como recuerdo, y el batallón prefirió quedársela.", I,
   bg='bandera1',
   html=H('left', ('h3', 'una mas grande', 'Una bandera más grande'), ('h2 tw', 'james forrestal', 'James Forrestal'),
          ('h3 dim', 'como recuerdo', '¿Un recuerdo?', G)))
sc("Seis hombres subieron con la segunda bandera y un tubo más largo. Con ellos iba un fotógrafo civil de la agencia Associated Press, Joe Rosenthal, de 33 años, que había llegado tarde a la primera.", I,
   bg='bandera',
   html=H('left', ('h3', 'seis hombres', 'Seis hombres'), ('h2 tw', 'joe rosenthal', 'Joe Rosenthal · Associated Press'),
          ('h3 dim', 'llegado tarde', 'Llegó tarde a la primera', G)))
sc("Rosenthal estaba amontonando piedras para subirse encima y ganar altura cuando los hombres empezaron a levantar el mástil. Se giró y disparó casi sin mirar por el visor. "
   "Una sola foto, en una fracción de segundo, con una cámara Speed Graphic, la de casi todos los reporteros de su época.", T,
   bg='bandera',
   html=H('left', ('h3', 'amontonando piedras', 'Subido a unas piedras'), ('h3', 'casi sin mirar', 'Casi sin mirar'),
          ('h2 amber tw', 'una sola foto', 'Una sola foto', G)))
sc("A su lado, un cámara de los marines, Bill Genaust, filmaba en color el mismo instante. Su película demuestra que la escena no fue preparada. "
   "Genaust murió en la isla días después, dentro de una cueva. Su cuerpo nunca se recuperó.", M,
   bg='bandera',
   html=H('left', ('h2 tw', 'bill genaust', 'Bill Genaust'), ('h3', 'filmaba en color', 'Lo filmó en color'),
          ('h3 red', 'nunca se recupero', 'Su cuerpo nunca apareció', G)))

# ======================= LA FOTO =======================
sc("Rosenthal no vio su foto hasta días más tarde. La envió a Guam con otros carretes. Allí la revelaron, la vieron perfecta, y en menos de dos días estaba en las portadas de los periódicos de Estados Unidos.", I,
   bg='portada',
   html=H('left', ('h3', 'no vio su foto', 'Él no la había visto'), ('h3', 'a guam', 'Revelada en Guam'),
          ('h2 tw', 'en las portadas', 'En todas las portadas', G)))
sc("Cuando alguien le preguntó si la foto era preparada, Rosenthal dijo que sí. Pensaba en otra foto que había hecho después, con los marines posando alegres bajo la bandera. "
   "Aquel malentendido le persiguió toda la vida.", I,
   bg='portada',
   html=H('left', ('h3', 'si la foto era preparada', '«¿Era preparada?»'), ('h3', 'posando alegres', 'Confundió las fotos'),
          ('h2 red tw', 'toda la vida', 'Un malentendido de por vida', G)))
sc("La foto ganó el premio Pulitzer ese mismo año. El presidente Roosevelt ordenó buscar a los hombres que aparecían en ella y traerlos a casa para una gira de venta de bonos de guerra.", I,
   bg='portada',
   html=H('left', ('h2 amber tw', 'el premio pulitzer', 'Premio Pulitzer 1945'), ('h3', 'roosevelt', 'Roosevelt pide encontrarlos'),
          ('h3', 'bonos de guerra', 'Gira de bonos de guerra', G)))

# ======================= LA BATALLA SIGUE =======================
sc("Pero en Iwo Jima nadie tenía tiempo para fotos. Tomar el Suribachi solo era el principio. La mayor parte de la isla, al norte, seguía en manos japonesas. "
   "Y allí estaban las defensas más fuertes.", T,
   bg='combate',
   html=H('left', ('h3', 'solo era el principio', 'Solo era el principio'), ('h2 red tw', 'las defensas mas fuertes', 'Lo peor estaba al norte', G)))
sc("Los marines pusieron nombre a los lugares donde más murieron: «la picadora de carne», «el anfiteatro», «la colina 382», «la garganta de la muerte». "
   "Avanzaban unos pocos metros al día.", T,
   bg='combate',
   html=H('left', ('h3', 'la picadora de carne', '«La picadora de carne»'), ('h3', 'la garganta de la muerte', '«La garganta de la muerte»'),
          ('h2 red tw', 'unos pocos metros', 'Unos metros al día', G)))
sc("La forma de combatir era siempre la misma: localizar la entrada de una cueva, acercarse bajo el fuego, y atacarla con lanzallamas, granadas o explosivos. "
   "Muchas veces, los japoneses salían por otra entrada a sus espaldas.", T,
   bg='lanzallamas',
   html=H('left', ('h3', 'la entrada de una cueva', 'Encontrar la cueva'), ('h3', 'lanzallamas', 'Lanzallamas y explosivos'),
          ('h2 red tw', 'a sus espaldas', 'Y aparecían a su espalda', G)))
sc("En aquel infierno, los estadounidenses tenían un arma secreta: los navajos. Seis de sus operadores de radio, los «code talkers», transmitieron más de 800 mensajes en los dos primeros días sin un solo error. "
   "Hablaban en su lengua, y los japoneses nunca consiguieron descifrarla.", I,
   bg='radio',
   html=H('left', ('h2 tw', 'los navajos', 'Los navajos'), ('h3', 'mas de 800 mensajes', 'Más de 800 mensajes en 2 días'),
          ('h3 amber', 'nunca consiguieron descifrarla', 'Un código imposible de romper', G)))
sc("Uno de sus oficiales, el comandante Howard Connor, lo diría después sin rodeos: «Si no hubiera sido por los navajos, los marines nunca habrían tomado Iwo Jima».", I,
   bg='radio',
   html=H('left', ('h3', 'howard connor', 'Comandante Howard Connor'), ('q', 'si no hubiera sido por los navajos', '«Sin los navajos, nunca habríamos<br>tomado Iwo Jima»', G)))
sc("Bajo tierra, la vida de los japoneses era un tormento. En los túneles se pasaba de 40 grados, el aire olía a azufre y el agua se racionaba a gotas. "
   "Muchos soldados bebían la que se acumulaba en el suelo. Y aun así, siguieron luchando.", M,
   bg='tunel',
   html=H('left', ('h3', 'de 40 grados', 'Más de 40 grados'), ('h3', 'a gotas', 'El agua, a gotas'),
          ('h2 red tw', 'siguieron luchando', 'Y siguieron luchando', G)))
sc("El 4 de marzo, en plena batalla, aterrizó en Iwo Jima el primer B-29 dañado, con problemas de combustible. Fue el primero de muchos. "
   "Hasta el final de la guerra, aviones estadounidenses hicieron más de 2.000 aterrizajes de emergencia en la isla.", I,
   bg='b29',
   html=H('left', ('date', 'el 4 de marzo', '4 de marzo de 1945'), ('h3', 'el primer b-29', 'Aterriza el primer B-29'),
          ('h2 amber tw', 'mas de 2.000', 'Más de 2.000 aterrizajes de emergencia', G)))
sc("Mientras tanto, de los seis hombres de la foto, tres murieron en la isla. El sargento Michael Strank y el cabo Harlon Block cayeron el 1 de marzo. "
   "Franklin Sousley, de 19 años, murió el 21 de marzo, poco antes del final.", M,
   bg='bandera',
   html=H('left', ('h3 red', 'michael strank', 'Michael Strank · 1 de marzo'), ('h3 red', 'harlon block', 'Harlon Block · 1 de marzo'),
          ('h3 red', 'franklin sousley', 'Franklin Sousley · 21 de marzo · 19 años', G)))

# ======================= EL FINAL =======================
sc("El 16 de marzo, los estadounidenses declararon la isla asegurada. Pero los combates siguieron. En la madrugada del 26 de marzo, unos 300 japoneses atacaron por sorpresa un campamento de pilotos y zapadores junto a un aeródromo. "
   "Fue el último gran combate.", T,
   bg='combate',
   html=H('left', ('date', 'el 16 de marzo', '16 de marzo: «asegurada»'), ('h3', 'unos 300 japoneses', '26 de marzo: 300 japoneses atacan'),
          ('h2 tw', 'el ultimo gran combate', 'El último gran combate', G)))
sc("Kuribayashi murió en esos últimos días. No se sabe exactamente cómo, y su cuerpo nunca fue identificado. "
   "De sus unos 21.000 hombres, solo unos 216 fueron hechos prisioneros. El resto murió, casi todos.", M,
   bg='kuribayashi',
   html=H('left', ('h3', 'nunca fue identificado', 'Kuribayashi: nunca identificado'), ('big', 'unos 216', '216'),
          ('h3 red', 'el resto murio', 'prisioneros de unos 21.000', G)))
sc("Los estadounidenses sufrieron unas 26.000 bajas, entre ellas casi 7.000 muertos. Fue una de las pocas grandes batallas del Pacífico en que sus bajas totales superaron a las japonesas. "
   "Y el combate más sangriento de la historia del Cuerpo de Marines.", T,
   bg='cementerio',
   html=H('left', ('big', 'unas 26.000 bajas', '26.000'), ('h3 red', 'casi 7.000 muertos', 'Casi 7.000 muertos'),
          ('h2 tw', 'el combate mas sangriento', 'La batalla más sangrienta de los marines', G)))
sc("Se concedieron 27 Medallas de Honor, la máxima condecoración de Estados Unidos, por los combates de Iwo Jima: más que en ninguna otra batalla de la guerra. El almirante Chester Nimitz lo resumió en una frase: "
   "«Entre los que lucharon en Iwo Jima, el valor fuera de lo común fue una virtud común».", M,
   bg='cementerio',
   html=H('left', ('big', '27 medallas', '27'), ('h3', 'medallas de honor', 'Medallas de Honor'),
          ('q', 'una virtud comun', '«El valor fuera de lo común<br>fue una virtud común»', G)))
sc("Los marines enterraron a sus muertos en tres cementerios provisionales al pie del Suribachi, con filas de cruces blancas. Años después, los restos se llevaron a Estados Unidos. "
   "En la isla solo quedó un pequeño monumento en lo alto del volcán.", M,
   bg='cementerio',
   html=H('left', ('h3', 'tres cementerios', 'Tres cementerios provisionales'), ('h3 dim', 'cruces blancas', 'Cruces blancas'),
          ('h2 tw', 'se llevaron a estados unidos', 'Repatriados a Estados Unidos', G)))
sc("Y la batalla tuvo una consecuencia terrible. Iwo Jima, y poco después Okinawa, convencieron a los mandos estadounidenses de que invadir Japón costaría muchísimas vidas. "
   "Ese cálculo pesó en la decisión de usar la bomba atómica.", I,
   bg='mapa',
   html=H('left', ('h3', 'y poco despues okinawa', 'Iwo Jima · Okinawa'), ('h3', 'muchisimas vidas', 'Invadir Japón, a qué precio'),
          ('h2 red tw', 'la bomba atomica', 'Hacia la bomba atómica', G)))

# ======================= LOS HOMBRES DE LA FOTO =======================
sc("Los tres supervivientes de la foto viajaron por todo el país con la gira de bonos. Se llamaban, según se dijo entonces, Rene Gagnon, John Bradley e Ira Hayes. "
   "Los aclamaban como héroes. La gira recaudó miles de millones de dólares para la guerra.", I,
   bg='gira',
   html=H('left', ('h3', 'la gira de bonos', 'La gira de bonos'), ('h3', 'gagnon, john bradley e ira hayes', 'Gagnon · Bradley · Hayes'),
          ('h2 amber tw', 'miles de millones', 'Miles de millones de dólares', G)))
sc("Ira Hayes era un indio pima de Arizona. No soportaba que le llamaran héroe mientras sus compañeros estaban enterrados en la isla. "
   "Cayó en el alcohol. Murió en 1955, con 32 años, en una noche helada, cerca de su casa en la reserva.", M,
   bg='gira',
   html=H('left', ('h2 tw', 'ira hayes', 'Ira Hayes'), ('h3', 'un indio pima', 'Indio pima de Arizona'),
          ('h3 red', 'murio en 1955', 'Muere en 1955, con 32 años', G)))
sc("Y aquí viene lo más sorprendente. Los nombres no eran del todo correctos. Ya en 1947 se corrigió el primero: uno de los muertos no era Hank Hansen, sino Harlon Block. "
   "La madre de Block lo había dicho desde el principio, mirando la foto.", I,
   bg='bandera',
   html=H('left', ('h2 red tw', 'no eran del todo correctos', 'Los nombres estaban mal'), ('h3', 'harlon block', '1947: Harlon Block, no Hansen'),
          ('h3 dim', 'la madre de block', 'Su madre lo supo al verla', G)))
sc("En 2016, tras una investigación de aficionados e historiadores, el Cuerpo de Marines reconoció que John Bradley no estaba en la foto. Era otro marine, Harold Schultz, que nunca había dicho nada. "
   "Y en 2019 se corrigió otro nombre: el de Rene Gagnon, sustituido por Harold Keller.", I,
   bg='bandera',
   html=timeline([('1947', 'Block, no Hansen', 'tras una investigacion'), ('2016', 'Schultz, no Bradley', 'en 2016'), ('2019', 'Keller, no Gagnon', 'en 2019')], title='Los nombres de la foto'))
sc("Es decir: de los tres hombres que hicieron la gira como héroes de la foto, solo Ira Hayes estaba realmente en ella. Los otros dos estuvieron en el Suribachi aquel día, pero no eran los de la imagen.", T,
   bg='gira',
   html=H('center', ('h3', 'de los tres hombres', 'De los tres de la gira…'), ('h2 red tw', 'solo ira hayes', '…solo Ira Hayes estaba en la foto', G)))

# ======================= EL SÍMBOLO =======================
sc("La foto se convirtió en sello de correos en 1945, en carteles, en películas. En 1954 se inauguró junto al cementerio de Arlington, cerca de Washington, una enorme estatua de bronce basada en ella: "
   "el monumento al Cuerpo de Marines.", I,
   bg='monumento',
   html=H('left', ('h3', 'sello de correos', 'Sello · carteles · cine'), ('date', 'en 1954', '1954'),
          ('h2 tw', 'el monumento al cuerpo de marines', 'Monumento a los Marines', G)))
sc("Para los estadounidenses, aquellas seis figuras empujando un mástil representan el esfuerzo común y el sacrificio. Pero la imagen no muestra a ningún enemigo, ni a ningún muerto. "
   "Muestra un instante de esperanza en mitad de una carnicería.", M,
   bg='monumento',
   html=H('left', ('h3', 'el esfuerzo comun', 'Esfuerzo común · sacrificio'), ('h3 dim', 'ningun enemigo', 'Ni enemigos ni muertos'),
          ('h2 amber tw', 'un instante de esperanza', 'Un instante de esperanza', G)))
sc("En Japón, Iwo Jima se recuerda de otra forma. Allí no hubo foto de victoria: hubo miles de soldados muertos en túneles oscuros, y muchos siguen allí. "
   "Hoy se calcula que los restos de más de 10.000 soldados japoneses aún no se han recuperado.", M,
   bg='tunel',
   html=H('left', ('h3', 'de otra forma', 'Japón lo recuerda de otra forma'), ('h3 dim', 'tuneles oscuros', 'Túneles oscuros'),
          ('h2 red tw', 'mas de 10.000', 'Más de 10.000 sin recuperar', G)))
sc("Algunos japoneses no se rindieron nunca. Siguieron escondidos en las cuevas durante años, robando comida a los soldados estadounidenses de la base. "
   "Los dos últimos conocidos se entregaron en enero de 1949, casi cuatro años después del final de la batalla.", I,
   bg='tunel',
   html=H('left', ('h3', 'no se rindieron nunca', 'Escondidos en las cuevas'), ('date', 'en enero de 1949', 'Enero de 1949'),
          ('h2 tw', 'casi cuatro anos', 'Casi cuatro años después', G)))
sc("Estados Unidos devolvió la isla a Japón en 1968. En 2007, Japón le devolvió su nombre antiguo, Iwo To. Hoy es una base militar y apenas se puede visitar. "
   "Desde 1985, veteranos de los dos países se reunieron allí varias veces, en ceremonias de reconciliación.", I,
   bg='hoy',
   html=timeline([('1968', 'Vuelve a Japón', 'en 1968'), ('1985', 'Ceremonias de reconciliación', 'desde 1985'), ('2007', 'Se llama Iwo To', 'en 2007')], title='Después'))
sc("Clint Eastwood contó la batalla en 2006 en dos películas, una desde cada lado: «Banderas de nuestros padres», sobre los hombres de la foto, y «Cartas desde Iwo Jima», "
   "basada en parte en las cartas de Kuribayashi a su familia.", I,
   bg='hoy',
   html=H('left', ('date', 'en 2006', '2006'), ('h3', 'banderas de nuestros padres', '«Banderas de nuestros padres»'),
          ('h3', 'cartas desde iwo jima', '«Cartas desde Iwo Jima»', G)))

# ======================= CIERRE =======================
sc("Una foto puede decir mucho, pero nunca lo dice todo. Detrás de aquella bandera hay tres hombres que no volvieron, nombres equivocados durante setenta años, un fotógrafo acusado de mentir "
   "y miles de soldados de los dos lados que nadie fotografió nunca.", M,
   bg='bandera',
   html=H('center', ('h3', 'nunca lo dice todo', 'Una foto nunca lo dice todo'), ('h3 dim', 'nombres equivocados', 'Nombres equivocados durante décadas'),
          ('h2 amber tw', 'nadie fotografio', 'Y los que nadie fotografió', G)))
sc("Porque los símbolos nos ayudan a recordar. Pero recordar de verdad es saber también lo que el símbolo no enseña.", M,
   bg='monumento',
   html=H('center', ('q', 'porque los simbolos', 'Los símbolos nos ayudan a recordar.<br>Recordar de verdad es saber lo que no enseñan.')))
sc("En el próximo capítulo seguiremos contando las historias que marcaron la Segunda Guerra Mundial. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿sabías que la famosa foto fue en realidad la segunda bandera?", M,
   bg='playa',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Muy pronto</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: NPS y USMC History Division («Closing In: Marines in the Seizure of Iwo Jima»), Marine Corps University, '
        'National WWII Museum, Encyclopaedia Britannica, Associated Press, informes del Cuerpo de Marines (2016 y 2019). '
        'Imágenes y película: US Marine Corps, US Navy y NARA (dominio público). Datos de bajas aproximados.</div></div>')

spec = dict(title='Iwo Jima', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/bandera.jpg', 'fy': 0.4, 'l1': 'La 2.ª', 'l2': 'bandera'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
