# Genera spec.json del episodio 27 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada de cadáveres ni heridos en primer plano; cifras con «unos».
# Fuentes: Imperial War Museums, National Army Museum, Encyclopaedia Britannica, despacho oficial británico (London Gazette, 1948), CWGC.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'desierto'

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
sc("23 de octubre de 1942, las nueve y cuarenta de la noche, en el desierto de Egipto. De repente, casi novecientos cañones británicos disparan a la vez. "
   "El cielo se ilumina de horizonte a horizonte. Empieza la batalla que cambiará la guerra en África.", T,
   bg='artilleria', shade=True,
   html=H('center', ('date', 0, '23 de octubre de 1942 · 21:40'), ('big', 0.3, 'El Alamein'),
          ('h2 red tw', 'a la vez', 'Casi 900 cañones a la vez', 'margin-top:20px')))
sc("Esta es la historia de El Alamein: el duelo entre Rommel, el Zorro del Desierto, y Montgomery. La batalla de la que Churchill diría: antes de El Alamein nunca tuvimos una victoria; después, nunca tuvimos una derrota.", M,
   bg='desierto', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 27'), ('h1', 'el alamein', 'El Alamein'),
          ('date', 'nunca tuvimos una derrota', 'Rommel contra Montgomery', G)))

# ======================= LA GUERRA DEL DESIERTO =======================
sc("¿Qué hacían alemanes, italianos y británicos combatiendo en el desierto? Todo empezó con Italia. Mussolini quería un imperio en el Mediterráneo, "
   "y en 1940 atacó desde Libia, entonces colonia italiana, a Egipto, que estaba bajo control británico.", I,
   bg='mapa',
   html=H('left', ('h3', 'todo empezo con italia', 'Todo empezó con Italia'), ('h3', 'desde libia', 'Desde Libia…'),
          ('h2 tw', 'a egipto', '…contra Egipto', G)))
sc("Egipto era vital para Gran Bretaña: allí estaba el canal de Suez, el camino más corto hacia la India y hacia el petróleo de Oriente Próximo. "
   "Perder Egipto podía significar perder la guerra en todo el Mediterráneo.", I,
   bg='mapa',
   html=H('left', ('h2 amber tw', 'el canal de suez', 'El canal de Suez'), ('h3', 'el petroleo', 'La India y el petróleo'),
          ('h3 red', 'perder la guerra', 'Todo en juego', G)))
sc("Los británicos derrotaron a los italianos en el invierno de 1940 y capturaron a más de cien mil prisioneros. Hitler tuvo que enviar ayuda a su aliado. "
   "En febrero de 1941 llegó a Libia un general alemán con una pequeña fuerza: Erwin Rommel.", I,
   bg='prisioneros_italianos',
   html=H('left', ('h3', 'mas de cien mil prisioneros', 'Más de 100.000 italianos prisioneros'), ('h3', 'hitler tuvo que enviar', 'Hitler envía ayuda'),
          ('h2 tw', 'erwin rommel', 'Llega Erwin Rommel', G)))

# ======================= EL ZORRO DEL DESIERTO =======================
sc("Rommel era rápido, audaz e imprevisible. Mandaba desde la primera línea, a menudo desde un avión ligero o un vehículo blindado. "
   "Con el Afrika Korps y las divisiones italianas, hizo retroceder a los británicos una y otra vez. Hasta la propaganda británica lo llamaba el Zorro del Desierto.", I,
   side='right',
   html=H('left', ('h2 tw', 'rapido, audaz', 'Rápido · audaz · imprevisible'), ('h3', 'el afrika korps', 'El Afrika Korps'),
          ('h3 amber', 'el zorro del desierto', '«El Zorro del Desierto»', G)))
sc("En 1941, Rommel cercó el puerto libio de Tobruk. Durante ocho meses, una guarnición sobre todo australiana resistió bajo las bombas, viviendo en cuevas y trincheras. "
   "La propaganda alemana los llamó ratas. Ellos adoptaron el insulto con orgullo: «las ratas de Tobruk».", I,
   bg='tobruk',
   html=H('left', ('date', 'en 1941', '1941'), ('h3', 'durante ocho meses', 'Ocho meses de cerco'),
          ('h2 amber tw', 'las ratas de tobruk', '«Las ratas de Tobruk»', G)))
sc("Pero el desierto era un enemigo para todos. De día, el calor superaba los cuarenta grados; de noche hacía frío. Faltaba agua, las moscas lo invadían todo "
   "y las tormentas de arena paraban los motores y la vista. Los soldados vivían semanas sin poder lavarse, y enfermedades como la disentería eran constantes.", M,
   bg='desierto',
   html=H('left', ('h3', 'los cuarenta grados', 'Más de 40 grados de día'), ('h3', 'faltaba agua', 'Sin agua · moscas · arena'),
          ('h2 red tw', 'sin poder lavarse', 'Semanas sin lavarse', G)))
sc("Había algo que compartían los dos bandos: una canción. «Lili Marleen», una melodía alemana sobre un soldado que recuerda a su novia junto a una farola, "
   "sonaba cada noche en una radio militar alemana, en la voz de la cantante Lale Andersen. Los soldados británicos también la escuchaban, y acabaron cantándola en inglés.", M,
   bg='desierto',
   html=H('left', ('h2 tw', 'lili marleen', '«Lili Marleen»'), ('h3', 'cada noche', 'Cada noche en la radio'),
          ('h3 amber', 'cantandola en ingles', 'Cantada por los dos bandos', G)))
sc("Se ha hablado mucho de una «guerra sin odio» en el desierto, porque había pocos civiles y los dos bandos respetaron a menudo a los prisioneros. Pero no fue una guerra limpia para todos: "
   "en Libia, las autoridades italianas encerraron a miles de judíos libios en el campo de Giado, donde murieron cientos por el hambre y el tifus.", T,
   bg='desierto',
   html=H('left', ('h3', 'guerra sin odio', '¿Una «guerra sin odio»?'), ('h2 red tw', 'el campo de giado', 'El campo de Giado'),
          ('h3 dim', 'murieron cientos', 'Cientos de judíos libios muertos', G)))
sc("Y en el desierto, la guerra dependía de los suministros. Cada litro de gasolina, cada proyectil y cada lata de comida tenían que llegar por mar y recorrer cientos de kilómetros de carretera. "
   "Quien tuviera las líneas de suministro más cortas tenía ventaja.", I,
   bg='camiones',
   html=H('left', ('h3', 'los suministros', 'Todo depende de los suministros'), ('h3', 'cientos de kilometros', 'Cientos de kilómetros'),
          ('h2 amber tw', 'mas cortas', 'Ganan las líneas más cortas', G)))
sc("En junio de 1942, Rommel logró su mayor victoria: tomó el puerto de Tobruk y capturó a unos 33.000 soldados aliados. Churchill, que estaba reunido con Roosevelt en Washington, "
   "recibió la noticia como una humillación. Hitler ascendió a Rommel a mariscal de campo.", T,
   bg='tobruk',
   html=H('left', ('date', 'en junio de 1942', 'Junio de 1942'), ('h2 red tw', 'tomo el puerto de tobruk', 'Cae Tobruk'),
          ('h3', 'unos 33.000', '33.000 prisioneros'), ('h3 amber', 'mariscal de campo', 'Rommel, mariscal de campo', G)))

# ======================= EL ALAMEIN =======================
sc("Rommel persiguió a los británicos hasta Egipto. Se detuvo junto a una pequeña estación de tren en la costa, a unos cien kilómetros de Alejandría: El Alamein. "
   "En El Cairo, los británicos empezaron a quemar documentos por si tenían que huir.", T,
   bg='mapa',
   html=H('left', ('h2 tw', 'una pequena estacion de tren', 'Una pequeña estación de tren'), ('h3', 'a unos cien kilometros', 'A 100 km de Alejandría'),
          ('h3 red', 'quemar documentos', 'El Cairo quema documentos', G)))
sc("El Alamein tenía algo especial: era el único punto donde el desierto no se podía rodear. Al norte estaba el mar, y unos sesenta kilómetros al sur, la depresión de Qattara, un mar de arena blanda y salinas imposible de cruzar con tanques. "
   "Había que atacar de frente.", I,
   bg='mapa',
   html=H('left', ('h3', 'no se podia rodear', 'Imposible de rodear'), ('h3', 'la depresion de qattara', 'El mar · la depresión de Qattara'),
          ('h2 red tw', 'de frente', 'Solo de frente', G)))
sc("En julio de 1942, en la primera batalla de El Alamein, el general británico Claude Auchinleck consiguió frenar a Rommel. Pero Churchill quería una victoria clara y un general que atacara pronto, y cambió a los mandos. "
   "El nuevo jefe del Octavo Ejército iba a ser el general William Gott, pero su avión fue derribado antes de tomar posesión.", I,
   bg='desierto',
   html=H('left', ('date', 'en julio de 1942', 'Julio de 1942'), ('h3', 'claude auchinleck', 'Auchinleck frena a Rommel'),
          ('h3 red', 'su avion fue derribado', 'Gott muere derribado', G)))

# ======================= MONTGOMERY =======================
sc("El elegido fue entonces el general Bernard Montgomery. Era delgado, vanidoso, no bebía ni fumaba, y tenía una confianza absoluta en sí mismo. En la Primera Guerra Mundial había estado a punto de morir de un disparo en el pulmón. "
   "Muchos lo consideraban insoportable. Pero sabía algo esencial: cómo devolver la moral a un ejército derrotado.", I,
   side='right',
   html=H('left', ('h2 tw', 'bernard montgomery', 'Bernard Montgomery'), ('h3', 'no bebia ni fumaba', 'Vanidoso · austero · seguro de sí'),
          ('h3 amber', 'devolver la moral', 'Devolver la moral', G)))
sc("Visitó a las tropas en primera línea, con su famosa boina negra llena de insignias. Prohibió hablar de retiradas: «Si no podemos quedarnos aquí vivos, nos quedaremos aquí muertos». "
   "Y se negó a atacar hasta tener todo lo que necesitaba: hombres, tanques, cañones y gasolina.", I,
   bg='montgomery',
   html=H('left', ('h3', 'boina negra', 'La boina negra'), ('q', 'nos quedaremos aqui muertos', '«Si no podemos quedarnos vivos,<br>nos quedaremos muertos»'),
          ('h2 tw', 'todo lo que necesitaba', 'No atacar sin estar listo', G)))
sc("A finales de agosto, Rommel intentó un último ataque en Alam el Halfa. Montgomery lo esperaba: conocía sus planes gracias a los mensajes alemanes descifrados por los británicos. "
   "Rommel tuvo que retirarse. Por primera vez, el Zorro del Desierto había fallado.", T,
   bg='desierto',
   html=H('left', ('h3', 'alam el halfa', 'Alam el Halfa'), ('h3', 'mensajes alemanes descifrados', 'Mensajes alemanes descifrados'),
          ('h2 red tw', 'habia fallado', 'Rommel falla', G)))

# ======================= LOS SUMINISTROS =======================
sc("Mientras tanto, Rommel tenía un problema cada vez más grave y sin solución a la vista. Sus barcos de suministros cruzaban el Mediterráneo desde Italia, y los aviones y submarinos británicos, muchos desde la isla de Malta, "
   "hundían una gran parte. Gracias a los descifrados, a menudo sabían qué barco llevaba la gasolina.", T,
   bg='barco',
   html=H('left', ('h3', 'desde italia', 'Suministros desde Italia'), ('h2 tw', 'malta', 'Malta'),
          ('h3 red', 'que barco llevaba la gasolina', 'Sabían qué barco llevaba gasolina', G)))
sc("Malta pagó un precio enorme por ello. En 1942 fue uno de los lugares más bombardeados del mundo: la aviación del Eje la atacaba casi a diario, y su población pasó hambre. "
   "El rey Jorge VI concedió a toda la isla la Cruz de Jorge, la máxima condecoración civil británica.", M,
   bg='malta',
   html=H('left', ('h2 tw', 'malta pago un precio', 'Malta'), ('h3', 'casi a diario', 'Bombardeada casi a diario'),
          ('h3 amber', 'la cruz de jorge', 'La Cruz de Jorge para toda la isla', G)))
sc("En otoño de 1942, el Octavo Ejército tenía unos 195.000 hombres y más de mil carros de combate, entre ellos centenares de modernos Sherman y Grant llegados de Estados Unidos. "
   "Rommel tenía algo más de 100.000 hombres, la mitad italianos, y unos 500 carros, muchos de ellos anticuados.", I,
   bg='tanques',
   html=H('left', ('big', 'unos 195.000', '195.000'), ('h3', 'mas de mil carros', 'hombres · más de 1.000 carros'),
          ('h3 red', 'algo mas de 100.000', 'Rommel: algo más de 100.000 · unos 500 carros', G)))

# ======================= EL ENGAÑO =======================
sc("Montgomery preparó también un gran engaño, la Operación Bertram. En el sur del frente se construyeron carros de combate falsos, depósitos de cartón y hasta una tubería de agua de mentira, "
   "que avanzaba tan despacio que hacía pensar que el ataque tardaría semanas.", I,
   bg='engano',
   html=H('left', ('h2 tw', 'operacion bertram', 'Operación Bertram'), ('h3', 'carros de combate falsos', 'Tanques y depósitos falsos'),
          ('h3 amber', 'una tuberia de agua de mentira', 'Una tubería de mentira', G)))
sc("En el norte, donde iba a ser el ataque de verdad, los carros de combate auténticos se disfrazaron de camiones con armazones de madera y lona. "
   "Los alemanes no supieron ni dónde ni cuándo iba a llegar el golpe.", I,
   bg='engano',
   html=H('left', ('h3', 'se disfrazaron de camiones', 'Tanques disfrazados de camiones'), ('h2 red tw', 'ni donde ni cuando', 'Ni dónde ni cuándo', G)))
sc("Al otro lado esperaban los «jardines del diablo»: enormes campos de minas, con cientos de miles de minas antitanque y antipersona, con trampas y alambradas. "
   "Rommel los había preparado para obligar a los británicos a atacar por pasillos estrechos.", T,
   bg='minas',
   html=H('left', ('h2 red tw', 'jardines del diablo', '«Los jardines del diablo»'), ('h3', 'cientos de miles de minas', 'Cientos de miles de minas'),
          ('h3 dim', 'pasillos estrechos', 'Pasillos estrechos', G)))
sc("Y Rommel ni siquiera estaba allí. Enfermo, se había ido a descansar a Austria. Le sustituía el general Georg Stumme.", I,
   bg='rommel',
   html=H('left', ('h3', 'ni siquiera estaba alli', 'Rommel no estaba'), ('h2 tw', 'georg stumme', 'Le sustituye Georg Stumme', G)))

# ======================= LA BATALLA =======================
sc("Tras el bombardeo de la noche del 23 de octubre, la infantería avanzó a la luz de la luna llena. Delante iban los zapadores, abriendo pasillos en los campos de minas, "
   "a menudo tanteando la arena con bayonetas. Detrás debían pasar los carros de combate.", T,
   bg='noche',
   html=H('left', ('h3', 'la luz de la luna', 'A la luz de la luna'), ('h2 tw', 'los zapadores', 'Los zapadores abren pasillos'),
          ('h3 red', 'con bayonetas', 'Tanteando con bayonetas', G)))
sc("Al día siguiente, el general Stumme salió a ver el frente, su vehículo fue atacado y murió de un ataque al corazón. Hitler llamó a Rommel, que volvió a toda prisa a África. "
   "Cuando llegó, la batalla ya estaba en marcha.", T,
   bg='rommel',
   html=H('left', ('h3', 'murio de un ataque al corazon', 'Stumme muere'), ('h2 tw', 'volvio a toda prisa', 'Rommel vuelve a toda prisa', G)))
sc("No fue una victoria rápida. Durante días, los dos ejércitos se desgastaron en combates brutales. Los pasillos en las minas se atascaron de vehículos y los carros británicos sufrieron enormes pérdidas. "
   "Montgomery cambió el plan sobre la marcha, retiró unidades agotadas y preparó un nuevo golpe, pero nunca dejó de atacar.", T,
   bg='combate',
   html=H('left', ('h3', 'no fue una victoria rapida', 'No fue rápido'), ('h3 red', 'enormes perdidas', 'Enormes pérdidas'),
          ('h2 tw', 'nunca dejo de atacar', 'Nunca dejó de atacar', G)))
sc("En la noche del 26 al 27 de octubre, un batallón británico de cañones antitanque se quedó aislado en una posición llamada Snipe. Durante un día entero rechazó ataque tras ataque "
   "y dejó fuera de combate decenas de carros alemanes e italianos. Fue uno de los episodios más famosos de la batalla, y su jefe, el teniente coronel Victor Turner, recibió la Cruz Victoria, la máxima condecoración británica.", T,
   bg='artilleria',
   html=H('left', ('date', 'del 26 al 27 de octubre', '26-27 de octubre'), ('h2 tw', 'snipe', 'La posición Snipe'),
          ('h3 amber', 'decenas de carros', 'Decenas de carros detenidos', G)))
sc("Arriba, la aviación aliada dominaba el cielo. Los bombarderos atacaban sin descanso las columnas, los depósitos y los aeródromos del Eje. "
   "Los soldados alemanes e italianos pasaban los días bajo las bombas, sin poder moverse.", I,
   bg='aviones',
   html=H('left', ('h3', 'dominaba el cielo', 'Dominio del cielo'), ('h2 red tw', 'sin descanso', 'Bombardeos sin descanso', G)))
sc("Fue también una batalla de muchos pueblos. Junto a los británicos lucharon australianos, neozelandeses, sudafricanos, indios, franceses libres y griegos. "
   "Los australianos, en el norte, atrajeron sobre sí buena parte de los contraataques alemanes.", I,
   bg='soldados',
   html=H('left', ('h3', 'muchos pueblos', 'Muchos pueblos'), ('h3', 'australianos, neozelandeses', 'Australia · Nueva Zelanda · Sudáfrica · India'),
          ('h2 amber tw', 'franceses libres y griegos', 'Franceses libres · griegos', G)))
sc("Al otro lado, los paracaidistas italianos de la división Folgore resistieron en el sur con muy pocos medios, casi sin carros ni cañones modernos. "
   "Incluso los británicos reconocieron su valor.", I,
   bg='italianos',
   html=H('left', ('h2 tw', 'la division folgore', 'La división Folgore'), ('h3', 'con muy pocos medios', 'Con muy pocos medios'),
          ('h3 amber', 'reconocieron su valor', 'Su valor, reconocido', G)))

# ======================= LA RUPTURA =======================
sc("El 2 de noviembre, Montgomery lanzó la Operación Supercharge, el golpe final. Las defensas del Eje empezaron a romperse. A Rommel apenas le quedaban unas decenas de carros de combate en condiciones "
   "y casi nada de gasolina.", T,
   bg='tanques',
   html=H('left', ('date', 'el 2 de noviembre', '2 de noviembre'), ('h2 tw', 'operacion supercharge', 'Operación Supercharge'),
          ('h3 red', 'casi nada de gasolina', 'Rommel, sin carros ni gasolina', G)))
sc("En la madrugada del 2 de noviembre, la 9.ª Brigada Acorazada británica recibió la orden de abrir paso a toda costa contra una línea de cañones antitanque. "
   "De sus casi cien carros, perdió la gran mayoría. Pero abrió el camino.", T,
   bg='tanques',
   html=H('left', ('h3', 'brigada acorazada', '9.ª Brigada Acorazada'), ('h3 red', 'perdio la gran mayoria', 'Perdió la mayoría de sus carros'),
          ('h2 tw', 'abrio el camino', 'Pero abrió el camino', G)))
sc("Rommel pidió permiso para retirarse. Hitler respondió con una orden: no dar un paso atrás. «A sus tropas no puede mostrarles otro camino que el de la victoria o la muerte». "
   "Rommel obedeció un día. Después empezó la retirada por su cuenta.", T,
   bg='rommel',
   html=H('left', ('h3', 'pidio permiso', 'Rommel pide retirarse'), ('q', 'la victoria o la muerte', '«La victoria o la muerte»'),
          ('h2 red tw', 'por su cuenta', 'Se retira por su cuenta', G)))
sc("En la retirada, la división acorazada italiana Ariete se quedó para cubrir a las demás tropas. Sus carros, mucho más débiles que los británicos, lucharon hasta ser destruidos. "
   "Su último mensaje decía que seguían combatiendo, rodeados.", M,
   bg='italianos',
   html=H('left', ('h2 tw', 'ariete', 'La división Ariete'), ('h3', 'lucharon hasta ser destruidos', 'Hasta ser destruida'),
          ('h3 dim', 'rodeados', '«Seguimos combatiendo, rodeados»', G)))
sc("El 4 de noviembre, la batalla estaba ganada. El Octavo Ejército había sufrido unas 13.500 bajas. Del lado del Eje, unos 30.000 soldados, muchos de ellos italianos que no tenían vehículos para huir, "
   "acabaron prisioneros.", M,
   bg='prisioneros',
   html=H('left', ('date', 'el 4 de noviembre', '4 de noviembre de 1942'), ('h3', 'unas 13.500 bajas', '13.500 bajas británicas y aliadas'),
          ('big', 'unos 30.000', '30.000'), ('h3 red', 'acabaron prisioneros', 'prisioneros del Eje', G)))
sc("Rommel huyó hacia el oeste con lo que quedaba de su ejército, más de dos mil kilómetros hasta Túnez. Montgomery lo siguió con prudencia, sin arriesgarse; "
   "muchos le criticaron que no aprovechara para destruirlo del todo.", I,
   bg='mapa',
   html=H('left', ('h3', 'hacia el oeste', 'Retirada hacia el oeste'), ('h2 tw', 'mas de dos mil kilometros', 'Más de 2.000 km hasta Túnez'),
          ('h3 dim', 'con prudencia', 'Montgomery, prudente', G)))

# ======================= EL PRINCIPIO DEL FIN =======================
sc("Cuatro días después, el 8 de noviembre, tropas estadounidenses y británicas desembarcaron en Marruecos y Argelia: la Operación Antorcha. El Eje quedó atrapado entre dos ejércitos en el norte de África.", I,
   bg='desembarco',
   html=H('left', ('date', 'el 8 de noviembre', '8 de noviembre de 1942'), ('h2 tw', 'la operacion antorcha', 'Operación Antorcha'),
          ('h3 red', 'atrapado entre dos ejercitos', 'El Eje, atrapado', G)))
sc("El 10 de noviembre, Churchill pronunció en Londres una de sus frases más famosas: «Esto no es el final. Ni siquiera es el principio del final. Pero quizá sea el final del principio».", M,
   bg='churchill',
   html=H('left', ('date', 'el 10 de noviembre', '10 de noviembre de 1942'), ('q', 'el final del principio', '«Quizá sea el final del principio»', G)))
sc("Y el domingo 15 de noviembre, por orden del gobierno, las campanas de las iglesias de Gran Bretaña volvieron a sonar. Llevaban más de dos años en silencio: "
   "estaban reservadas para avisar de una invasión alemana.", M,
   bg='iglesia',
   html=H('left', ('date', 'el domingo 15 de noviembre', '15 de noviembre de 1942'), ('h2 amber tw', 'las campanas', 'Vuelven a sonar las campanas'),
          ('h3 dim', 'reservadas para avisar', 'Reservadas para avisar de una invasión', G)))
sc("En mayo de 1943, las últimas tropas del Eje se rindieron en Túnez. Unos 250.000 soldados alemanes e italianos fueron hechos prisioneros, más que en Stalingrado. "
   "África quedaba libre para los aliados, y desde allí saltarían a Sicilia e Italia.", T,
   bg='prisioneros',
   html=H('left', ('date', 'en mayo de 1943', 'Mayo de 1943'), ('big', 'unos 250.000', '250.000'),
          ('h3', 'mas que en stalingrado', 'prisioneros, más que en Stalingrado', G)))
sc("Montgomery se convirtió en un héroe nacional. Los británicos lo llamaban «Monty». Fue nombrado caballero y ascendido a general, "
   "y dirigiría después a las tropas británicas en Normandía, como contamos en el capítulo del Día D.", I,
   bg='montgomery',
   html=H('left', ('h2 tw', 'monty', '«Monty»'), ('h3', 'un heroe nacional', 'Héroe nacional'),
          ('h3 amber', 'en normandia', 'Después, Normandía', G)))
sc("Rommel ya no estaba allí. Había vuelto a Alemania en marzo, enfermo. Después dirigiría la defensa de Normandía, y terminaría obligado a envenenarse en 1944, "
   "acusado de saber del complot contra Hitler, como contamos en el capítulo de la Operación Valquiria.", I,
   bg='rommel',
   html=H('left', ('h3', 'habia vuelto a alemania', 'Rommel deja África'), ('h3', 'la defensa de normandia', 'Normandía'),
          ('h2 red tw', 'obligado a envenenarse', '1944: obligado a envenenarse', G)))

# ======================= MEMORIA =======================
sc("Después de la guerra nació el mito de Rommel: el general caballeroso que solo hacía la guerra limpia. Los historiadores lo matizan hoy. "
   "Fue un militar brillante, pero sirvió con entusiasmo a Hitler durante años, y su ejército buscaba también abrir el camino hacia Oriente Próximo.", I,
   bg='rommel',
   html=H('left', ('h3', 'el mito de rommel', 'El mito de Rommel'), ('h3', 'lo matizan', 'Los historiadores lo matizan'),
          ('h2 red tw', 'sirvio con entusiasmo', 'Sirvió con entusiasmo a Hitler', G)))
sc("La batalla también se libró en los cines. Los cámaras del ejército británico filmaron la ofensiva, y con aquellas imágenes se montó el documental «Victoria en el desierto». "
   "En 1944 ganó el Óscar al mejor documental. Muchas de las imágenes que estás viendo vienen de esa película.", I,
   bg='camaras',
   html=H('left', ('h3', 'los camaras', 'Los cámaras del ejército'), ('h2 tw', 'victoria en el desierto', '«Desert Victory»'),
          ('h3 amber', 'el oscar', 'Óscar al mejor documental', G)))
sc("Hoy, en El Alamein hay tres grandes cementerios y memoriales: el de la Commonwealth, con más de siete mil tumbas, el alemán, una especie de fortaleza de piedra junto al mar, y el italiano. "
   "Y el desierto guarda todavía una herencia peligrosa: según Egipto, millones de minas de la guerra siguen enterradas en la arena.", M,
   bg='cementerio',
   html=H('left', ('h3', 'tres grandes cementerios', 'Tres cementerios'), ('h3', 'mas de siete mil tumbas', 'Más de 7.000 tumbas de la Commonwealth'),
          ('h2 red tw', 'millones de minas', 'Millones de minas todavía', G)))

# ======================= CIERRE =======================
sc("El Alamein no fue la batalla más grande de la guerra. Pero fue el momento en que Gran Bretaña, después de tres años de derrotas, supo que podía ganar.", M,
   bg='desierto',
   html=H('center', ('h3', 'no fue la batalla mas grande', 'No fue la más grande…'), ('h2 amber tw', 'podia ganar', '…pero supieron que podían ganar', G)))
sc("Porque a veces, para ganar una guerra, primero hay que volver a creer que se puede ganar.", M,
   bg='desierto',
   html=H('center', ('q', 'porque a veces', 'A veces, para ganar una guerra,<br>primero hay que volver a creer que se puede.')))
sc("En el próximo capítulo volvemos a Europa, a marzo de 1945: el puente de Remagen, los diez días que acortaron la guerra. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿Rommel o Montgomery?", M,
   bg='desierto',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">El puente de Remagen</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Imperial War Museums, National Army Museum, Encyclopaedia Britannica, '
        'despacho oficial del general Alexander (London Gazette, 1948), Commonwealth War Graves Commission. Película: «Desert Victory» (1943, Ministerio de Información británico, dominio público). '
        'Cifras aproximadas.</div></div>')

spec = dict(title='El Alamein', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/montgomery.jpg', 'fy': 0.2, 'l1': 'Rommel vs', 'l2': 'Montgomery'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
