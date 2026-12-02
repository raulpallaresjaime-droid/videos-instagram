# Genera spec.json del episodio 28 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada de cadáveres ni heridos; las cifras dudosas, con «según la mayoría de las fuentes».
# Fuentes: US Army Center of Military History, National WWII Museum, NPS, Bundesarchiv, bpb (APuZ 1955), Stars and Stripes.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'puente'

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
sc("7 de marzo de 1945. Desde lo alto de una colina, unos soldados estadounidenses miran el río Rin y no se creen lo que ven. "
   "Todos los puentes han sido volados por los alemanes. Todos menos uno. Y sigue en pie.", T,
   bg='puente2', shade=True,
   html=H('center', ('date', 0, '7 de marzo de 1945'), ('big', 0.3, 'Remagen'),
          ('h2 red tw', 'y sigue en pie', 'Y sigue en pie', 'margin-top:20px')))
sc("Esta es la historia del puente de Remagen: cómo un teniente con una compañía de infantería cruzó el Rin bajo el fuego, y por qué aquel puente, que solo aguantó diez días, acortó la guerra.", M,
   bg='puente', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 28'), ('h1', 'el puente de remagen', 'El puente de Remagen'),
          ('date', 'solo aguanto diez dias', '10 días que acortaron la guerra', G)))

# ======================= EL RIN =======================
sc("En marzo de 1945, el último gran obstáculo entre los aliados y el corazón de Alemania era el Rin: un río ancho, profundo y con una corriente fuerte. "
   "Durante siglos había sido la frontera natural de Alemania por el oeste.", I,
   bg='rin',
   html=H('left', ('date', 'en marzo de 1945', 'Marzo de 1945'), ('h2 tw', 'el rin', 'El Rin'),
          ('h3', 'ancho, profundo', 'Ancho · profundo · rápido', G)))
sc("Cruzar un río así bajo el fuego enemigo exigía semanas de preparación, miles de barcas y puentes de pontones, y podía costar muchísimas vidas. "
   "Los aliados lo estaban preparando para finales de marzo.", I,
   bg='rin',
   html=H('left', ('h3', 'semanas de preparacion', 'Semanas de preparación'), ('h3', 'puentes de pontones', 'Barcas y pontones'),
          ('h2 red tw', 'muchisimas vidas', 'Muchas vidas en juego', G)))
sc("A principios de marzo, los aliados llegaron por fin a la orilla oeste del Rin en muchos puntos. El 6 de marzo cayó Colonia, con su catedral en pie en medio de una ciudad en ruinas. "
   "Uno tras otro, los alemanes volaban los puentes al retirarse.", I,
   bg='colonia',
   html=H('left', ('date', 'el 6 de marzo', '6 de marzo de 1945'), ('h2 tw', 'cayo colonia', 'Cae Colonia'),
          ('h3 red', 'volaban los puentes', 'Los puentes saltan uno tras otro', G)))
sc("Hitler había dado una orden clara: todos los puentes del Rin debían volarse antes de que llegara el enemigo. Pero no demasiado pronto, para no dejar atrapadas a sus propias tropas. "
   "Y el oficial que dejara caer un puente intacto en manos aliadas sería ejecutado.", T,
   bg='hitler',
   html=H('left', ('h3', 'todos los puentes', 'Volar todos los puentes…'), ('h3', 'no demasiado pronto', '…pero no demasiado pronto'),
          ('h2 red tw', 'seria ejecutado', 'Si cae intacto: ejecución', G)))
sc("Aquella orden puso a los oficiales alemanes en una trampa: si volaban un puente demasiado pronto, los podían castigar; si lo volaban demasiado tarde, también. "
   "Muchos esperaban hasta el último segundo.", I,
   bg='puente',
   html=H('left', ('h3', 'una trampa', 'Una trampa'), ('h2 tw', 'hasta el ultimo segundo', 'Esperar al último segundo', G)))

# ======================= EL PUENTE LUDENDORFF =======================
sc("En el pequeño pueblo de Remagen, al sur de Bonn, había un puente de ferrocarril de acero construido durante la Primera Guerra Mundial para llevar tropas al frente. "
   "Se llamaba puente Ludendorff, por el general alemán de aquella guerra.", I,
   bg='puente',
   html=H('left', ('h3', 'remagen', 'Remagen, al sur de Bonn'), ('h2 tw', 'puente ludendorff', 'El puente Ludendorff'),
          ('h3 dim', 'la primera guerra mundial', 'Construido en la Primera Guerra Mundial', G)))
sc("Tenía unos 325 metros de largo, dos vías de tren y dos torres de piedra en cada orilla, como un castillo, con troneras para disparar. En la orilla este, justo detrás, se alzaba una colina de roca, la Erpeler Ley, "
   "con un túnel de ferrocarril que la atravesaba.", I,
   bg='puente2',
   html=H('left', ('h3', 'unos 325 metros', 'Unos 325 metros'), ('h3', 'dos torres de piedra', 'Torres de piedra en cada orilla'),
          ('h2 tw', 'la erpeler ley', 'La colina de la Erpeler Ley', G)))
sc("Los alemanes lo tenían preparado para volarlo: había cargas de explosivos en los pilares, y también una carga para abrir un gran cráter en el acceso por la orilla oeste, "
   "para que no pudieran pasar vehículos.", T,
   bg='puente',
   html=H('left', ('h3', 'cargas de explosivos', 'Cargas en los pilares'), ('h2 red tw', 'un gran crater', 'Un cráter en el acceso', G)))
sc("Pero había problemas. La guarnición era muy pequeña y estaba mal armada: unos pocos cientos de hombres, muchos de ellos heridos convalecientes, milicianos del Volkssturm y chicos muy jóvenes. "
   "Y faltaban explosivos de buena calidad.", I,
   bg='soldados_alemanes',
   html=H('left', ('h3', 'muy pequena', 'Una guarnición muy pequeña'), ('h3', 'del volkssturm', 'Heridos · milicianos · chicos'),
          ('h2 red tw', 'faltaban explosivos', 'Faltaban buenos explosivos', G)))
sc("Y había otra presión: miles de soldados alemanes en retirada seguían llegando desde el oeste y necesitaban cruzar. Los defensores tenían que mantener el puente abierto para ellos "
   "hasta el último momento. En el túnel de la colina, además, se habían refugiado cientos de civiles de los pueblos cercanos, con mujeres y niños.", I,
   bg='puente2',
   html=H('left', ('h3', 'en retirada', 'Tropas alemanas en retirada'), ('h3', 'mantener el puente abierto', 'Mantener el puente abierto'),
          ('h2 amber tw', 'cientos de civiles', 'Cientos de civiles en el túnel', G)))
sc("El jefe de la defensa era el capitán Willi Bratge. El encargado de los explosivos, el capitán Karl Friesenhahn. Y el mismo 7 de marzo por la mañana llegó un nuevo comandante, "
   "el mayor Hans Scheller, que no conocía el lugar.", I,
   bg='puente',
   html=H('left', ('h3', 'willi bratge', 'Capitán Willi Bratge'), ('h3', 'karl friesenhahn', 'Capitán Karl Friesenhahn'),
          ('h2 tw', 'hans scheller', 'Mayor Hans Scheller, recién llegado', G)))

# ======================= EL 7 DE MARZO =======================
sc("Ese mismo día avanzaba hacia el Rin la 9.ª División Acorazada estadounidense. Hacia la una de la tarde, sus primeros vehículos llegaron a las colinas sobre Remagen. "
   "Abajo, sobre el río, el puente seguía allí, todavía intacto.", T,
   bg='colina',
   html=H('left', ('h3', 'division acorazada', '9.ª División Acorazada'), ('h3', 'hacia la una', 'Hacia la una de la tarde'),
          ('h2 tw', 'el puente seguia alli', 'El puente sigue allí', G)))
sc("Los mandos dudaron. Podía ser una trampa: los alemanes podían volarlo justo cuando los estadounidenses estuvieran encima. Pero el general William Hoge dio la orden: había que intentarlo.", T,
   bg='colina',
   html=H('left', ('h3', 'podia ser una trampa', '¿Una trampa?'), ('h2 tw', 'william hoge', 'El general Hoge'),
          ('h3 amber', 'habia que intentarlo', '«Hay que intentarlo»', G)))

# ======================= TIMMERMANN =======================
sc("La misión le tocó a la compañía A del 27.º Batallón de Infantería Acorazada. Su jefe, el teniente Karl Timmermann, tenía 22 años y llevaba al mando de la compañía solo un día.", I,
   side='right',
   html=H('left', ('h3', 'la compania a', 'Compañía A'), ('h2 tw', 'karl timmermann', 'Teniente Karl Timmermann'),
          ('h3 amber', 'solo un dia', '22 años · al mando desde hacía un día', G)))
sc("Y su historia tenía algo curioso: Timmermann había nacido en Fráncfort, en Alemania. Su padre había sido soldado estadounidense en la ocupación de la Primera Guerra Mundial, "
   "y la familia emigró después a Nebraska. Ahora volvía al país donde nació, para cruzar su río más famoso.", I,
   bg='timmermann2',
   html=H('left', ('h3', 'nacido en francfort', 'Nacido en Fráncfort'), ('h3', 'a nebraska', 'Criado en Nebraska'),
          ('h2 amber tw', 'pais donde nacio', 'De vuelta al país donde nació', G)))
sc("Hacia las cuatro de la tarde, mientras sus hombres bajaban hacia el puente, los alemanes hicieron estallar la carga del acceso oeste. Una gran explosión abrió un cráter en la entrada. "
   "Ningún vehículo podía pasar. Pero a pie, sí.", T,
   bg='puente',
   html=H('left', ('date', 'hacia las cuatro', 'Hacia las 16:00'), ('h3 red', 'un crater', 'Un cráter en la entrada'),
          ('h2 tw', 'a pie, si', 'A pie, sí se podía', G)))
sc("Al otro lado, el capitán Friesenhahn intentó activar la carga principal por el circuito eléctrico. No funcionó: un disparo había cortado el cable. "
   "Un soldado alemán salió corriendo bajo el fuego para encender la mecha a mano.", T,
   bg='puente',
   html=H('left', ('h3', 'la carga principal', 'La carga principal…'), ('h2 red tw', 'no funciono', '…no funcionó'),
          ('h3', 'encender la mecha a mano', 'Una mecha encendida a mano', G)))
sc("La carga explotó. El puente se levantó entre el humo y el polvo, y todos pensaron que se había derrumbado. Pero cuando el humo se disipó, el puente seguía en pie. "
   "Dañado, con agujeros en el suelo, pero en pie.", T,
   bg='puente_antes',
   html=H('left', ('h3', 'la carga exploto', 'La carga explota'), ('h2 amber tw', 'seguia en pie', 'Y el puente sigue en pie'),
          ('h3 dim', 'danado', 'Dañado, pero en pie', G)))
sc("Por qué no cayó sigue siendo objeto de debate: quizá la carga era demasiado débil, quizá una parte de los explosivos no prendió. En cualquier caso, Timmermann no esperó. "
   "Ordenó a sus hombres cruzar corriendo.", I,
   bg='puente',
   html=H('left', ('h3', 'objeto de debate', '¿Por qué no cayó?'), ('h3 dim', 'demasiado debil', '¿Una carga demasiado débil?'),
          ('h2 tw', 'cruzar corriendo', 'A la carrera', G)))
sc("Corrieron por las vigas y las traviesas, bajo las balas que llegaban desde las torres y desde la colina. Detrás, unos ingenieros iban cortando a toda prisa los cables de las cargas que quedaban.", T,
   bg='puente',
   html=H('left', ('h3', 'por las vigas', 'Por las vigas, bajo las balas'), ('h2 red tw', 'cortando a toda prisa', 'Cortando los cables', G)))
sc("El primer soldado estadounidense que llegó a la otra orilla del Rin fue el sargento Alexander Drabik, un carnicero de Ohio. Detrás llegaron los demás. "
   "Subieron a las torres y entraron en el túnel, donde se habían refugiado soldados y civiles alemanes. Muchos se rindieron.", T,
   bg='cruce',
   html=H('left', ('h2 tw', 'alexander drabik', 'Sargento Alexander Drabik'), ('h3', 'un carnicero de ohio', 'Carnicero de Ohio'),
          ('h3 amber', 'muchos se rindieron', 'Muchos se rinden en el túnel', G)))
sc("Esa noche, los primeros carros de combate cruzaron con cuidado sobre los tablones reparados. Al amanecer, Estados Unidos tenía una cabeza de puente al otro lado del Rin.", I,
   bg='tanque_puente',
   html=H('left', ('h3', 'esa noche', 'Esa noche…'), ('h3', 'los primeros carros', '…los primeros carros'),
          ('h2 amber tw', 'una cabeza de puente', 'Una cabeza de puente al otro lado', G)))

# ======================= LA NOTICIA =======================
sc("Al día siguiente, en la torre de la orilla oeste apareció un cartel pintado por los soldados: «Cruce el Rin sin mojarse los pies, cortesía de la 9.ª División Acorazada». "
   "Se convirtió en una de las imágenes más famosas del final de la guerra.", I,
   bg='cruce',
   html=H('left', ('h3', 'un cartel', 'Un cartel en la torre'), ('q', 'sin mojarse los pies', '«Cruce el Rin sin mojarse los pies»', G)))
sc("Cuando la noticia llegó al general Omar Bradley, reaccionó con entusiasmo: aquello podía partir en dos la defensa alemana. Eisenhower ordenó enviar más tropas de inmediato. "
   "Según el ejército de Estados Unidos, en las primeras veinticuatro horas cruzaron unos 8.000 soldados, y en los días siguientes, cinco divisiones.", T,
   bg='bradley',
   html=H('left', ('h2 tw', 'omar bradley', 'Omar Bradley'), ('h3', 'eisenhower ordeno', 'Eisenhower: más tropas'),
          ('h2 amber tw', 'cinco divisiones', 'Cinco divisiones', G)))
sc("No todos estaban contentos. El plan aliado preveía que el gran cruce del Rin lo hiciera Montgomery, en el norte, y algunos mandos no querían desviar tropas hacia un punto que no estaba previsto. "
   "Pero la oportunidad era demasiado buena para dejarla pasar.", I,
   bg='mapa',
   html=H('left', ('h3', 'no todos estaban contentos', 'No todos estaban contentos'), ('h3', 'en el norte', 'El plan: cruzar por el norte'),
          ('h2 amber tw', 'demasiado buena', 'Una oportunidad demasiado buena', G)))
sc("Según contaría después, Eisenhower dijo que aquel puente valía su peso en oro. Se dijo entonces que era la primera vez desde Napoleón que un ejército invasor cruzaba el Rin.", I,
   bg='eisenhower',
   html=H('left', ('q', 'su peso en oro', '«Vale su peso en oro»'), ('h3 amber', 'desde napoleon', 'Por primera vez desde Napoleón', G)))

# ======================= LA FURIA DE HITLER =======================
sc("El capitán Friesenhahn, el hombre que había intentado volar el puente, fue capturado ese mismo día en la orilla este. Sobrevivió a la guerra, y durante años tuvo que explicar "
   "por qué aquella carga no derribó el puente.", I,
   bg='puente_antes',
   html=H('left', ('h2 tw', 'el capitan friesenhahn', 'Capitán Friesenhahn'), ('h3', 'fue capturado', 'Capturado ese mismo día'),
          ('h3 dim', 'tuvo que explicar', 'Años explicando qué falló', G)))
sc("Hitler estalló de ira. Ordenó un tribunal militar volante, presidido por un general nazi fanático, Rudolf Hübner, para juzgar a los responsables. En pocas horas condenó a muerte a cinco oficiales. "
   "Según la mayoría de las fuentes, cuatro de ellos, entre ellos el mayor Scheller, fueron fusilados.", T,
   bg='hitler',
   html=H('left', ('h3', 'estallo de ira', 'Hitler estalla'), ('h3', 'un tribunal militar volante', 'Un tribunal militar volante'),
          ('h2 red tw', 'fueron fusilados', 'Cuatro fusilados', G)))
sc("El mayor Scheller había salido del puente aquella tarde para intentar avisar a sus superiores y pedir refuerzos. No sirvió de nada: días después fue detenido, "
   "juzgado en minutos y fusilado. Para Hitler, alguien tenía que pagar, y la culpa nunca era suya.", M,
   bg='puente',
   html=H('left', ('h3', 'pedir refuerzos', 'Scheller sale a pedir refuerzos'), ('h3 red', 'juzgado en minutos', 'Juzgado en minutos'),
          ('h2 tw', 'la culpa nunca era suya', 'La culpa nunca era de Hitler', G)))
sc("El capitán Bratge fue condenado a muerte en ausencia: ya estaba prisionero de los estadounidenses, y eso le salvó la vida. "
   "Hitler destituyó además a su comandante en el oeste, el mariscal Gerd von Rundstedt, y lo sustituyó por Albert Kesselring. Kesselring se presentó a sus oficiales con una broma amarga: «Señores, yo soy la nueva V-3».", I,
   bg='kesselring',
   html=H('left', ('h3', 'en ausencia', 'Bratge, condenado en ausencia'), ('h3', 'gerd von rundstedt', 'Rundstedt destituido'),
          ('h2 tw', 'albert kesselring', 'Llega Kesselring', G)))

# ======================= DIEZ DÍAS =======================
sc("Durante diez días, los alemanes intentaron destruir el puente con todo lo que tenían. La artillería lo bombardeó sin descanso. La aviación lanzó ataques casi suicidas, "
   "incluidos los nuevos bombarderos a reacción Arado.", T,
   bg='bombas',
   html=H('left', ('h3', 'durante diez dias', 'Diez días de ataques'), ('h3', 'la artilleria', 'Artillería sin descanso'),
          ('h2 red tw', 'bombarderos a reaccion', 'Bombarderos a reacción', G)))
sc("Al otro lado, la cabeza de puente se fue ampliando pueblo a pueblo, colina a colina, contra los contraataques alemanes. Los combates fueron duros en los bosques y en las laderas sobre el río, "
   "y muchos pueblos de la orilla quedaron destrozados por la artillería de los dos bandos.", T,
   bg='colina',
   html=H('left', ('h3', 'pueblo a pueblo', 'Pueblo a pueblo'), ('h3', 'los contraataques alemanes', 'Contraataques alemanes'),
          ('h2 red tw', 'quedaron destrozados', 'Pueblos destrozados', G)))
sc("Los estadounidenses reunieron alrededor del puente cientos de cañones antiaéreos. Según los informes de la época, derribaron decenas de aviones alemanes en pocos días.", I,
   bg='antiaereos',
   html=H('left', ('h3', 'canones antiaereos', 'Cientos de cañones antiaéreos'), ('h2 tw', 'decenas de aviones', 'Decenas de aviones derribados', G)))
sc("Hitler llegó a enviar contra el puente a un grupo de hombres rana de la unidad de Otto Skorzeny, que debían bajar por el río con explosivos. Era la noche del 16 al 17 de marzo. Los estadounidenses los descubrieron con focos "
   "y los capturaron en el agua.", T,
   bg='rin',
   html=H('left', ('h3', 'hombres rana', 'Hombres rana'), ('h2 tw', 'otto skorzeny', 'Comando de Skorzeny'),
          ('h3 amber', 'los capturaron', 'Capturados en el agua', G)))
sc("Y por primera vez en la historia, se usaron misiles balísticos contra un objetivo militar concreto: los alemanes dispararon contra el puente once cohetes V-2. "
   "Ninguno lo alcanzó. El más cercano cayó a unos 270 metros.", T,
   bg='v2',
   html=H('left', ('h3', 'misiles balisticos', 'Misiles contra un puente'), ('big', 'once cohetes v-2', '11'),
          ('h3 dim', 'ninguno lo alcanzo', 'cohetes V-2 · ninguno acertó', G)))
sc("Mientras tanto, los ingenieros estadounidenses trabajaban día y noche. Reparaban el puente bajo las bombas y, al mismo tiempo, tendían puentes de pontones junto a él, "
   "por si acababa cayendo.", I,
   bg='pontones',
   html=H('left', ('h3', 'dia y noche', 'Trabajo día y noche'), ('h2 tw', 'puentes de pontones', 'Puentes de pontones'),
          ('h3 amber', 'por si acababa cayendo', 'Por si caía', G)))

# ======================= EL HUNDIMIENTO =======================
sc("El 17 de marzo, a primera hora de la tarde, unos doscientos ingenieros trabajaban sobre el puente cuando se oyó un crujido. En pocos segundos, la parte central se partió "
   "y cayó al Rin.", T,
   bg='hundido',
   html=H('left', ('date', 'el 17 de marzo', '17 de marzo de 1945'), ('h3', 'un crujido', 'Un crujido…'),
          ('h2 red tw', 'cayo al rin', 'El puente cae al Rin', G)))
sc("Murieron 28 ingenieros estadounidenses, y más de sesenta resultaron heridos. El puente, debilitado por las explosiones, los bombardeos y el peso de miles de vehículos, "
   "no aguantó más.", M,
   bg='hundido',
   html=H('left', ('big', 'murieron 28', '28'), ('h3', 'mas de sesenta', 'ingenieros muertos · más de 60 heridos'),
          ('h3 dim', 'no aguanto mas', 'Debilitado, no aguantó más', G)))
sc("Pero ya daba igual. Para entonces, los puentes de pontones estaban listos, y al otro lado del Rin había una cabeza de puente con decenas de miles de soldados aliados que ya no podían ser expulsados.", I,
   bg='pontones',
   html=H('left', ('h2 amber tw', 'ya daba igual', 'Ya daba igual'), ('h3', 'los puentes de pontones', 'Los pontones, listos'),
          ('h3', 'decenas de miles', 'Decenas de miles de soldados al otro lado', G)))

# ======================= LAS CONSECUENCIAS =======================
sc("En los días siguientes, el Rin cayó por todas partes. Patton lo cruzó por sorpresa en Oppenheim la noche del 22 de marzo. "
   "Y Montgomery lanzó en el norte una gran operación con barcas y miles de paracaidistas.", I,
   bg='cruce_rin',
   html=H('left', ('h3', 'oppenheim', 'Patton cruza en Oppenheim'), ('h3', 'montgomery lanzo', 'Montgomery cruza en el norte'),
          ('h2 tw', 'miles de paracaidistas', 'Barcas y paracaidistas', G)))
sc("El 19 de marzo, dos días después de que cayera el puente, Hitler firmó la llamada orden Nerón: había que destruir en Alemania todo lo que pudiera servir al enemigo, "
   "puentes, fábricas, centrales eléctricas, depósitos. Según contó después Speer, Hitler le dijo que si la guerra se perdía, el pueblo alemán también estaba perdido.", T,
   bg='hitler',
   html=H('left', ('date', 'el 19 de marzo', '19 de marzo de 1945'), ('h2 red tw', 'la llamada orden neron', 'La orden Nerón'),
          ('h3', 'puentes, fabricas', 'Destruirlo todo'), ('h3 dim', 'tambien estaba perdido', '«El pueblo también estará perdido»', G)))
sc("Su ministro de Armamento, Albert Speer, se dedicó en secreto a desobedecerla: viajó por todo el país convenciendo a gobernadores y generales para que no volaran lo que la población necesitaría después de la guerra. "
   "Gracias a eso, muchas fábricas y puentes se salvaron.", I,
   bg='speer',
   html=H('left', ('h2 tw', 'albert speer', 'Albert Speer'), ('h3', 'desobedecerla', 'Desobedece en secreto'),
          ('h3 amber', 'se salvaron', 'Muchas fábricas y puentes se salvan', G)))
sc("Desde la cabeza de puente de Remagen, las tropas estadounidenses avanzaron hacia el este y, junto con otras que venían del norte, rodearon la región industrial del Ruhr. "
   "A mediados de abril, más de 300.000 soldados alemanes se rindieron allí.", T,
   bg='prisioneros',
   html=H('left', ('h3', 'rodearon la region industrial', 'Cerco del Ruhr'), ('big', 'mas de 300.000', '300.000'),
          ('h3 red', 'se rindieron', 'soldados alemanes se rinden', G)))
sc("El 25 de abril, soldados estadounidenses llegados desde el Rin se encontraron con los soviéticos en el río Elba, en Torgau. Alemania quedaba partida en dos. "
   "Dos semanas después, la guerra en Europa había terminado.", I,
   bg='torgau',
   html=H('left', ('date', 'el 25 de abril', '25 de abril de 1945'), ('h2 tw', 'torgau', 'Encuentro en Torgau'),
          ('h3 amber', 'dos semanas despues', 'Dos semanas después: el fin', G)))
sc("¿Acortó Remagen la guerra? Muchos historiadores creen que sí, aunque no está claro cuánto: quizá semanas. Obligó a Alemania a mandar sus últimas reservas a un solo punto "
   "y desequilibró toda su defensa del Rin.", I,
   bg='puente',
   html=H('left', ('h3', 'acorto remagen la guerra', '¿Acortó la guerra?'), ('h3 dim', 'quiza semanas', 'Quizá semanas'),
          ('h2 tw', 'desequilibro', 'Desequilibró la defensa alemana', G)))

# ======================= DESPUÉS =======================
sc("Timmermann recibió la Cruz por Servicio Distinguido, la segunda condecoración más alta del ejército estadounidense. Volvió a Nebraska, sirvió después en la guerra de Corea "
   "y murió de cáncer en 1951, con solo 29 años.", M,
   bg='timmermann',
   html=H('left', ('h3', 'cruz por servicio distinguido', 'Cruz por Servicio Distinguido'), ('h3', 'la guerra de corea', 'Después, Corea'),
          ('h2 red tw', 'con solo 29 anos', 'Muere en 1951, con 29 años', G)))
sc("Junto a Remagen hubo también otra historia, menos conocida. En la primavera de 1945, los aliados levantaron en las praderas del Rin enormes campos al aire libre para cientos de miles de prisioneros alemanes. "
   "En el de Remagen y Sinzig, más de un millar murieron por el frío, el hambre y las enfermedades. El museo de Remagen también los recuerda.", M,
   bg='prisioneros',
   html=H('left', ('h3', 'las praderas del rin', 'Campos en las praderas del Rin'), ('h3', 'al aire libre', 'Prisioneros al aire libre'),
          ('h2 red tw', 'mas de un millar', 'Más de un millar de muertos', G)))
sc("El puente nunca se reconstruyó. Hoy solo quedan las torres de piedra de las dos orillas, frente a frente, separadas por el río.", M,
   bg='torres_hoy',
   html=H('left', ('h3', 'nunca se reconstruyo', 'Nunca se reconstruyó'), ('h2 tw', 'las torres de piedra', 'Solo quedan las torres', G)))
sc("En 1980, el alcalde de Remagen convirtió las torres de la orilla oeste en un Museo de la Paz. Para financiarlo, vendió pequeños trozos de piedra del viejo puente, cada uno con un certificado.", I,
   bg='museo',
   html=H('left', ('date', 'en 1980', '1980'), ('h2 amber tw', 'un museo de la paz', 'Museo de la Paz'),
          ('h3', 'trozos de piedra', 'Financiado con trozos del puente', G)))
sc("Y Hollywood hizo su propia versión en 1969, «El puente de Remagen». Se rodó en Checoslovaquia, y el rodaje tuvo que interrumpirse de golpe en agosto de 1968: "
   "los tanques soviéticos estaban invadiendo el país de verdad.", I,
   bg='puente2',
   html=H('left', ('date', 'en 1969', '1969'), ('h2 tw', 'el puente de remagen', '«El puente de Remagen»'),
          ('h3 red', 'los tanques sovieticos', 'Rodaje interrumpido por tanques de verdad', G)))

# ======================= CIERRE =======================
sc("Un puente viejo, una carga que no estalló como debía y un teniente de 22 años que decidió no esperar. A veces, la historia se decide en un minuto, sobre unas vigas de acero. Y aquel minuto ayudó a que la guerra en Europa terminara un poco antes.", M,
   bg='puente',
   html=H('center', ('h3', 'un puente viejo', 'Un puente viejo…'), ('h3', 'un teniente de 22 anos', '…un teniente de 22 años…'),
          ('h2 amber tw', 'en un minuto', '…y un minuto decisivo', G)))
sc("Porque en la guerra, como en la vida, las oportunidades no esperan: o se cruzan corriendo, o desaparecen.", M,
   bg='torres_hoy',
   html=H('center', ('q', 'porque en la guerra', 'Las oportunidades no esperan:<br>o se cruzan corriendo, o desaparecen.')))
sc("En el próximo capítulo viajamos a 1938: el Anschluss, el día que Austria desapareció del mapa. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿tú habrías cruzado aquel puente?", M,
   bg='puente',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Anschluss</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: US Army Center of Military History, National WWII Museum, National Park Service, '
        'Bundesarchiv, Bundeszentrale für politische Bildung (APuZ, 1955), Stars and Stripes. Imágenes y película: US Army Signal Corps, NARA y «The True Glory» (1945). Cifras aproximadas.</div></div>')

spec = dict(title='El puente de Remagen', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/puente.jpg', 'fy': 0.5, 'face': {'img': 'img/timmermann.jpg', 'fy': 0.25, 'w': 40}, 'l1': 'El último puente', 'l2': 'del Rin'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
