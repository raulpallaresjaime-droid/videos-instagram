# Genera spec.json del episodio 18 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada explícito (ni cuerpos en la playa ni heridos graves). Símbolos nazis solo de fondo y con contexto.
# Cifras: National WWII Museum, US Navy History (NHHC), ABMC, Britannica / Mémorial de Caen, MI5. Las discutidas van con «unos», «casi».
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'omaha'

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
sc("6 de junio de 1944, seis y media de la mañana. Miles de soldados vomitan dentro de pequeñas lanchas que saltan sobre las olas. Delante, una playa de Normandía. "
   "Cuando baje la rampa, muchos de ellos tendrán solo unos segundos para correr. Es el Día D.", T,
   bg='lanchas', shade=True,
   html=H('center', ('date', 0, '6 de junio de 1944 · 6:30'), ('big', 0.3, 'Normandía'),
          ('h2 red tw', 'cuando baje la rampa', 'Cuando baje la rampa…', 'margin-top:20px')))
sc("Esta es la historia de las 24 horas que decidieron el destino de Europa. El mayor desembarco de la historia: cómo se preparó, cómo se engañó a Hitler y lo que costó cada metro de arena.", M,
   bg='playa', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 18'), ('h1', 'las 24 horas', 'Día D'),
          ('date', 'cada metro de arena', 'Las 24 horas que decidieron Europa', G)))

# ======================= POR QUÉ =======================
sc("En 1944, Alemania llevaba casi cuatro años ocupando Francia. En el este, el Ejército Rojo avanzaba desde Stalingrado y Kursk. "
   "Stalin llevaba dos años pidiendo a británicos y estadounidenses que abrieran un segundo frente en el oeste.", I,
   bg='mapa',
   html=H('left', ('h3', 'ocupando francia', 'Francia ocupada desde 1940'), ('h3', 'stalingrado y kursk', 'El este: Stalingrado · Kursk'),
          ('h2 red tw', 'un segundo frente', '«¡Un segundo frente!»', G)))
sc("Los aliados ya habían desembarcado en el norte de África, en Sicilia y en Italia. Pero para llegar a Berlín había que cruzar el Canal de la Mancha y entrar en Francia. "
   "El plan se llamó Operación Overlord. Su primera fase, el asalto por mar, Neptuno.", I,
   bg='mapa',
   html=H('left', ('h3 dim', 'norte de africa', 'África · Sicilia · Italia'), ('h2 tw', 'operacion overlord', 'Operación Overlord'),
          ('h3', 'neptuno', 'Fase de asalto: Neptuno', G)))
sc("Al frente pusieron a un general estadounidense que nunca había mandado tropas en combate en primera línea, pero que sabía como nadie poner de acuerdo a gente muy distinta: Dwight Eisenhower.", I,
   side='right',
   html=H('left', ('h2 tw', 'dwight eisenhower', 'Dwight D. Eisenhower'), ('h3', 'poner de acuerdo', 'Comandante supremo aliado', G)))

# ======================= EL MURO =======================
sc("Al otro lado esperaba el Muro del Atlántico: miles de búnkeres, cañones y nidos de ametralladoras desde Noruega hasta la frontera española. "
   "La propaganda nazi lo presentaba como una muralla imposible de atravesar.", T,
   bg='muro',
   html=H('left', ('h2 tw', 'el muro del atlantico', 'El Muro del Atlántico'), ('h3', 'desde noruega', 'De Noruega a la frontera española'),
          ('h3 red', 'imposible de atravesar', '«Imposible de atravesar»', G)))
sc("En Normandía, la defensa estaba en manos del mariscal Erwin Rommel, el antiguo «zorro del desierto». Rommel llenó las playas de obstáculos: estacas, erizos de acero, millones de minas. "
   "En los campos plantó postes para destrozar planeadores. Los soldados los llamaban «los espárragos de Rommel».", T,
   side='right',
   html=H('left', ('h2 tw', 'erwin rommel', 'Erwin Rommel'), ('h3', 'erizos de acero', 'Erizos · estacas · minas'),
          ('h3 amber', 'los esparragos de rommel', '«Los espárragos de Rommel»', G)))
sc("Rommel estaba convencido de una cosa: la batalla se decidiría en la playa. Si los aliados lograban quedarse en tierra el primer día, la guerra estaba perdida. "
   "Según contó su ayudante, lo resumió así: para los aliados y para Alemania, será el día más largo.", T,
   bg='muro',
   html=H('center', ('h3', 'en la playa', 'Todo se decide en la playa'), ('q', 'el dia mas largo', '«Será el día más largo»', G)))

# ======================= EL ENGAÑO =======================
sc("Los alemanes sabían que el desembarco llegaría. Lo que no sabían era dónde. El punto más lógico era Calais: el lugar donde el canal es más estrecho, a solo unos 33 kilómetros de Inglaterra.", I,
   bg='mapa',
   html=H('center', ('h3', 'lo que no sabian', '¿Dónde?'), ('h2 tw', 'calais', 'Calais'), ('h3 dim', 'unos 33 kilometros', 'A 33 km de Inglaterra', G)))
sc("Los aliados decidieron hacerles creer que sería allí. Fue la Operación Fortitude, uno de los mayores engaños de la historia militar. "
   "En el sureste de Inglaterra inventaron un ejército entero que no existía, con carros de combate hinchables, camiones de madera y miles de mensajes de radio falsos.", T,
   bg='hinchable',
   html=H('left', ('h2 tw', 'operacion fortitude', 'Operación Fortitude'), ('h3', 'un ejercito entero', 'Un ejército que no existía'),
          ('h3 amber', 'carros de combate hinchables', 'Carros hinchables', G)))
sc("Al frente de ese ejército fantasma pusieron al general George Patton, el que los alemanes consideraban el mejor general aliado. Si Patton estaba en Kent, frente a Calais, "
   "el ataque tenía que ir allí.", T,
   side='right',
   html=H('left', ('h2 tw', 'george patton', 'George S. Patton'), ('h3', 'ejercito fantasma', 'Jefe del ejército fantasma'),
          ('h3 red', 'frente a calais', '→ Calais', G)))
sc("Y en el centro del engaño había un español. Juan Pujol García, un barcelonés que se ofreció a los alemanes como espía para poder traicionarlos. "
   "Los británicos le pusieron un nombre en clave: Garbo.", I,
   side='right',
   html=H('left', ('h2 tw', 'juan pujol garcia', 'Juan Pujol García'), ('h3', 'un barcelones', 'Barcelonés · agente doble'),
          ('h2 amber tw', 'garbo', '«Garbo»', G)))
sc("Pujol se inventó una red de 27 agentes que no existían, con nombres, familias y problemas personales. Los alemanes le pagaban a todos. "
   "Durante años les mandó cientos de informes: mezclaba datos verdaderos, pero inútiles, con mentiras muy bien construidas.", I,
   bg='documentos',
   html=H('center', ('big amber', '27 agentes', '27 agentes'), ('h3', 'que no existian', 'que no existían'),
          ('h3 dim', 'mentiras muy bien construidas', 'Verdades inútiles + mentiras útiles', G)))
sc("Después del desembarco, Garbo convenció a Berlín de que Normandía era solo una maniobra para despistar, y que el golpe principal seguía llegando por Calais. "
   "Hitler mantuvo allí durante semanas a un ejército entero esperando un ataque que nunca llegó.", T,
   bg='mapa',
   html=H('left', ('h3', 'solo una maniobra', 'Normandía = distracción'), ('h3', 'seguia llegando por calais', 'El golpe real: Calais'),
          ('h2 red tw', 'durante semanas', 'Semanas de espera inútil', G)))
sc("Pujol es el único hombre que recibió condecoraciones de los dos bandos: los alemanes le dieron la Cruz de Hierro, y los británicos la Orden del Imperio Británico. "
   "Después de la guerra fingió su muerte y desapareció en Venezuela.", I,
   bg='documentos',
   html=H('center', ('h3', 'de los dos bandos', 'Condecorado por los dos bandos'), ('h3 dim', 'cruz de hierro', 'Cruz de Hierro · Orden del Imperio Británico'),
          ('h3 amber', 'fingio su muerte', 'Fingió su muerte', G)))

# ======================= LA PREPARACIÓN =======================
sc("Mientras tanto, el sur de Inglaterra se convirtió en un enorme campamento. Hubo que reunir a cientos de miles de soldados, miles de barcos y aviones, "
   "carros, camiones, combustible, munición, comida, hasta mapas de cada tramo de costa.", I,
   bg='inglaterra',
   html=H('center', ('h2 tw', 'un enorme campamento', 'Inglaterra, un campamento gigante'), ('h3 dim', 'cientos de miles', 'Hombres · barcos · aviones · gasolina · mapas', G)))
sc("Para no depender de un puerto, que los alemanes defenderían o destruirían, los aliados se llevaron uno con ellos: los puertos Mulberry, "
   "enormes bloques de hormigón que se remolcarían a través del canal y se montarían frente a la costa.", I,
   bg='mulberry',
   html=H('left', ('h3', 'no depender de un puerto', 'Sin puerto…'), ('h2 tw', 'los puertos mulberry', '…se llevaron uno'),
          ('h3 amber', 'bloques de hormigon', 'Puertos artificiales de hormigón', G)))
sc("El día elegido era el 5 de junio. Pero el tiempo empeoró: viento, olas, nubes bajas. El meteorólogo jefe, el escocés James Stagg, "
   "predijo una breve mejoría para el día 6. Era una apuesta.", T,
   bg='mar',
   html=timeline([('5 junio', 'Tormenta: se aplaza', 'el dia elegido'), ('6 junio', 'Una ventana de buen tiempo', 'una breve mejoria')], title='El tiempo'))
sc("En la madrugada del 5 de junio, Eisenhower escuchó a sus generales y tomó la decisión. Según los testigos, dijo solo unas palabras: de acuerdo, adelante. "
   "Ya no había vuelta atrás.", T,
   side='right',
   html=H('left', ('h3', 'tomo la decision', 'Eisenhower decide'), ('q', 'de acuerdo, adelante', '«De acuerdo. Adelante.»', G)))
sc("Esa tarde visitó a los paracaidistas estadounidenses que iban a saltar esa misma noche. Los miró a la cara sabiendo que muchos no volverían. "
   "Y escribió una nota por si todo salía mal: si el desembarco fracasaba, la culpa sería solo suya.", M,
   bg='paracaidistas',
   html=H('left', ('h3', 'visito a los paracaidistas', 'Con los paracaidistas'), ('q', 'la culpa seria solo suya', '«La culpa es solo mía»', G)))

sc("A cada soldado le entregaron un mensaje impreso de Eisenhower: «Estáis a punto de embarcar en la Gran Cruzada… Los ojos del mundo están puestos en vosotros». "
   "Muchos lo guardaron en el bolsillo del uniforme. Algunos lo conservaron toda la vida.", I,
   bg='mensaje',
   html=H('center', ('q', 'la gran cruzada', '«Estáis a punto de embarcar<br>en la Gran Cruzada»'), ('h3 dim', 'los ojos del mundo', '«Los ojos del mundo están puestos en vosotros»', G)))

# ======================= EL ENEMIGO DORMÍA =======================
sc("Al otro lado, los alemanes se relajaron. Con aquel tiempo, pensaban, nadie se atrevería a cruzar. Rommel se fue a Alemania: el 6 de junio era el cumpleaños de su mujer. "
   "Varios jefes alemanes estaban fuera de sus puestos, en unas maniobras.", I,
   side='right',
   html=H('left', ('h3', 'nadie se atreveria', '«Con este tiempo, nadie cruzará»'), ('h2 tw', 'rommel se fue a alemania', 'Rommel, en casa'),
          ('h3 amber', 'el cumpleanos de su mujer', 'Cumpleaños de su mujer', G)))
sc("Esa noche, la radio británica emitió unos versos del poeta Verlaine: «Los largos sollozos de los violines del otoño…». Era un mensaje en clave para la Resistencia francesa. "
   "Significaba que el desembarco empezaba en horas. Cientos de sabotajes cortaron vías de tren y líneas de teléfono.", T,
   bg='radio',
   html=H('center', ('q', 'los largos sollozos', '«Los largos sollozos<br>de los violines del otoño…»'), ('h3 amber', 'la resistencia francesa', 'Mensaje para la Resistencia', G)))

# ======================= LA NOCHE =======================
sc("Pasada la medianoche, los primeros en llegar fueron los paracaidistas. Unos 24.000 hombres, en aviones y planeadores, tenían que caer detrás de las playas para tomar puentes y cruces y frenar los contraataques.", T,
   bg='paracaidistas',
   html=H('center', ('date', 'pasada la medianoche', 'Pasada la medianoche'), ('big', 'unos 24.000', '24.000'), ('h3', 'detras de las playas', 'paracaidistas tras las playas', G)))
sc("Un grupo de planeadores británicos aterrizó a pocos metros de un puente sobre el canal de Caen. En unos diez minutos lo tomaron. Hoy se llama el puente Pegasus, por el emblema de aquellos soldados.", T,
   bg='pegasus',
   html=H('left', ('h3', 'planeadores britanicos', 'Planeadores británicos'), ('h2 tw', 'el puente pegasus', 'El puente Pegasus'), ('h3 amber', 'en unos diez minutos', 'Tomado en minutos', G)))
sc("Los estadounidenses lo tuvieron más difícil. Con las nubes y el fuego antiaéreo, muchos pilotos soltaron a sus hombres lejos de donde tocaba. "
   "Los paracaidistas acabaron dispersos por los pantanos y los campos, solos o en pequeños grupos, buscándose en la oscuridad.", T,
   bg='paracaidistas',
   html=H('left', ('h3', 'lejos de donde tocaba', 'Saltos fuera de sitio'), ('h3 red', 'dispersos', 'Dispersos en la noche', G)))
sc("Uno de ellos, John Steele, quedó colgado de la torre de la iglesia de Sainte-Mère-Église, en mitad del combate. Se hizo el muerto durante horas. Sobrevivió. "
   "Aquel pueblo fue uno de los primeros de Francia en ser liberados.", I,
   bg='iglesia',
   html=H('left', ('h2 tw', 'sainte-mere-eglise', 'Sainte-Mère-Église'), ('h3', 'john steele', 'John Steele, colgado del campanario'),
          ('h3 amber', 'uno de los primeros', 'Uno de los primeros pueblos libres', G)))

# ======================= LA FLOTA =======================
sc("Mientras tanto, en el mar, avanzaba la mayor flota de la historia: unos 7.000 barcos y embarcaciones de todos los tamaños, desde acorazados hasta lanchas de desembarco. "
   "Cuando amaneció, los soldados alemanes de la costa vieron el horizonte lleno de barcos.", T,
   bg='flota',
   html=H('center', ('big', 'unos 7.000 barcos', '7.000'), ('h3', 'de todos los tamanos', 'barcos y embarcaciones'),
          ('h3 red', 'el horizonte lleno de barcos', 'El horizonte, lleno de barcos', G)))
sc("Los acorazados abrieron fuego contra la costa. Miles de aviones bombardearon las defensas. El desembarco se repartió en cinco playas con nombre en clave: "
   "Utah y Omaha para los estadounidenses; Gold y Sword para los británicos; Juno para los canadienses.", T,
   bg='mapa',
   html=H('center', ('h3', 'utah y omaha', 'Utah · Omaha (EE. UU.)'), ('h3', 'gold y sword', 'Gold · Sword (Reino Unido)'), ('h3', 'juno', 'Juno (Canadá)')))

# ======================= OMAHA =======================
sc("En Omaha, todo salió mal. Las bombas cayeron demasiado lejos, tierra adentro, y no tocaron los búnkeres. La mayoría de los carros anfibios que tenían que apoyar a la infantería se hundieron en el mar antes de llegar a la playa.", T,
   bg='omaha',
   html=H('left', ('h2 red tw', 'en omaha', 'Omaha'), ('h3', 'demasiado lejos', 'Las bombas fallan'), ('h3', 'se hundieron en el mar', 'Los carros anfibios se hunden', G)))
sc("Las lanchas bajaban la rampa y las ametralladoras alemanas barrían la salida. Los soldados saltaban al agua con más de 30 kilos de equipo. Algunos se ahogaban antes de pisar la arena. "
   "Los que llegaban se refugiaban detrás de los obstáculos de acero, sin poder avanzar.", T,
   bg='omaha',
   html=H('center', ('h3', 'las ametralladoras alemanas', 'Ametralladoras sobre la rampa'), ('h3 dim', 'mas de 30 kilos', '+30 kg de equipo'),
          ('h2 red tw', 'sin poder avanzar', 'Atrapados en la arena', G)))
sc("Durante horas, el general Omar Bradley pensó en retirar a sus hombres de Omaha. Pero poco a poco, pequeños grupos de soldados, muchas veces sin oficiales, empezaron a subir por las laderas y a atacar los búnkeres uno por uno.", T,
   bg='omaha',
   html=H('left', ('h3', 'omar bradley', 'Bradley piensa en retirarse'), ('h2 amber tw', 'pequenos grupos', 'Pequeños grupos suben las laderas', G)))
sc("Al final del día, los estadounidenses se habían quedado en Omaha. Pero solo en esa playa sufrieron unas 2.400 bajas entre muertos, heridos y desaparecidos. Los soldados la llamaron para siempre «Omaha la sangrienta».", M,
   bg='omaha',
   html=H('center', ('big red', 'unas 2.400', '2.400'), ('h3', 'muertos, heridos', 'bajas en Omaha'), ('h2 tw', 'omaha la sangrienta', '«Bloody Omaha»', G)))
sc("Muy cerca, 225 rangers escalaron con cuerdas y escaleras un acantilado de 30 metros, la Pointe du Hoc, para destruir unos cañones alemanes. Arriba descubrieron que los habían movido. Los encontraron en un huerto cercano y los inutilizaron. "
   "Dos días después, solo unos 90 seguían en condiciones de combatir.", T,
   bg='hoc',
   html=H('left', ('h2 tw', 'la pointe du hoc', 'Pointe du Hoc'), ('h3', '225 rangers', '225 rangers · acantilado de 30 m'),
          ('h3 red', 'solo unos 90', 'Dos días después: unos 90 en pie', G)))

# ======================= LAS OTRAS PLAYAS =======================
sc("En Utah, la corriente empujó las lanchas lejos del punto previsto, y eso fue una suerte: allí las defensas eran más débiles. Desembarcaron unos 23.000 hombres con menos de 200 bajas. "
   "Entre los primeros iba un general de 56 años con bastón, Theodore Roosevelt hijo, el hijo del antiguo presidente.", I,
   bg='utah',
   html=H('left', ('h2 tw', 'en utah', 'Utah'), ('h3', 'unos 23.000', '23.000 hombres · menos de 200 bajas'),
          ('h3 amber', 'theodore roosevelt', 'Theodore Roosevelt Jr., 56 años, con bastón', G)))
sc("En Gold y en Sword, los británicos usaron carros especiales, los «funnies» del general Hobart: carros que limpiaban minas con cadenas giratorias, que lanzaban puentes o que tendían alfombras sobre la arena blanda.", I,
   bg='gold',
   html=H('left', ('h2 tw', 'gold y en sword', 'Gold · Sword'), ('h3 amber', 'funnies', 'Los «funnies» de Hobart'),
          ('h3', 'cadenas giratorias', 'Desminado · puentes · alfombras', G)))
sc("Con los británicos de Sword desembarcaron 177 comandos franceses del capitán Philippe Kieffer. Fueron los únicos franceses que pisaron las playas aquel día. Volvían a su país después de cuatro años.", M,
   bg='sword',
   html=H('center', ('big amber', '177 comandos franceses', '177'), ('h3', 'philippe kieffer', 'comandos franceses de Kieffer'),
          ('h3 dim', 'volvian a su pais', 'Vuelven a Francia', G)))
sc("En Juno, los canadienses encontraron mar gruesa y defensas intactas. Sufrieron muchas bajas en la primera hora, pero al final del día fueron los que más avanzaron tierra adentro.", I,
   bg='juno',
   html=H('left', ('h2 tw', 'en juno', 'Juno'), ('h3 red', 'muchas bajas', 'Primera hora durísima'), ('h3 amber', 'los que mas avanzaron', 'Los que más avanzaron', G)))

# ======================= EL OTRO LADO =======================
sc("¿Y los alemanes? Su respuesta fue lenta. Las mejores divisiones de carros estaban en la reserva, y solo Hitler podía darles la orden de moverse. "
   "Hitler dormía, y sus generales no se atrevieron a despertarlo con noticias que todavía parecían confusas.", T,
   side='right',
   html=H('left', ('h3', 'su respuesta fue lenta', 'Respuesta lenta'), ('h3', 'solo hitler', 'Solo Hitler puede mover los carros'),
          ('h2 red tw', 'hitler dormia', 'Hitler dormía', G)))
sc("Cuando por fin llegó la orden, ya era por la tarde. Los carros avanzaban de día bajo los cazabombarderos aliados, que dominaban el cielo. "
   "Solo una división atacó con fuerza el primer día, y no llegó al mar.", T,
   bg='aviones',
   html=H('left', ('h3', 'ya era por la tarde', 'La orden llega por la tarde'), ('h3', 'dominaban el cielo', 'Cielo aliado'),
          ('h3 red', 'no llego al mar', 'No llegaron al mar', G)))
sc("Muchos defensores de la costa no eran alemanes. En el Muro del Atlántico había prisioneros soviéticos, polacos o georgianos obligados a vestir el uniforme alemán. "
   "Algunos soldados aliados se quedaron asombrados al capturar a enemigos que no hablaban alemán.", I,
   bg='prisioneros',
   html=H('left', ('h3', 'no eran alemanes', 'No todos eran alemanes'), ('h3 dim', 'prisioneros sovieticos', 'Soviéticos · polacos · georgianos'), ('h3 amber', 'no hablaban aleman', 'Ni siquiera hablaban alemán', G)))

# ======================= EL PRECIO =======================
sc("Al caer la noche del 6 de junio, unos 156.000 soldados aliados habían llegado a Francia por mar y por aire. No habían cumplido todos los objetivos: Caen, que debía caer el primer día, resistiría más de un mes. "
   "Pero estaban en tierra. Y ya nadie podría echarlos.", I,
   bg='playa',
   html=H('center', ('big', 'unos 156.000', '156.000'), ('h3', 'por mar y por aire', 'soldados aliados en Francia'),
          ('h2 amber tw', 'ya nadie podria echarlos', 'Ya nadie podría echarlos', G)))
sc("El precio fue enorme. Ese día, los aliados sufrieron unas 10.000 bajas, de ellas más de 4.400 muertos. Los alemanes perdieron entre 4.000 y 9.000 hombres; nadie lo sabe con exactitud.", M,
   bg='cementerio',
   html=H('center', ('h3', 'unas 10.000 bajas', '≈ 10.000 bajas aliadas'), ('big red', 'mas de 4.400', '4.400 muertos'),
          ('h3 dim', 'entre 4.000 y 9.000', 'Alemanes: 4.000-9.000', G)))
sc("Y hay unas víctimas que casi nunca se recuerdan: los civiles franceses. Solo el Día D murieron unos 3.000, sobre todo por los bombardeos aliados. En toda la batalla de Normandía, unos 20.000. "
   "Ciudades como Caen, Saint-Lô o Le Havre quedaron casi borradas del mapa.", M,
   bg='caen',
   html=H('center', ('h3', 'los civiles franceses', 'Civiles franceses'), ('h2 red', 'unos 3.000', '≈ 3.000 el Día D · ≈ 20.000 en Normandía'),
          ('h3 dim', 'caen, saint-lo', 'Caen · Saint-Lô · Le Havre', G)))

# ======================= DESPUÉS =======================
sc("En las semanas siguientes llegaron los puertos artificiales, y con ellos un río de hombres y material. A finales de junio ya habían desembarcado unos 850.000 soldados y casi 150.000 vehículos.", I,
   bg='mulberry',
   html=H('center', ('h3', 'los puertos artificiales', 'Llegan los puertos Mulberry'), ('big', 'unos 850.000', '850.000'), ('h3', '150.000 vehiculos', 'soldados · 150.000 vehículos', G)))
sc("Pero la batalla de Normandía fue larga y dura. Los campos de setos, el famoso «bocage», eran trampas perfectas para los defensores. Hasta finales de julio los aliados no lograron romper el frente.", T,
   bg='bocage',
   html=H('left', ('h3', 'larga y dura', 'Una batalla larga'), ('h2 tw', 'bocage', 'El bocage'), ('h3 red', 'finales de julio', 'Ruptura: finales de julio', G)))
sc("En agosto, el ejército alemán en Normandía quedó cercado cerca de Falaise. Decenas de miles de alemanes fueron capturados. El camino a París estaba abierto.", T,
   bg='falaise',
   html=H('left', ('date', 'en agosto', 'Agosto de 1944'), ('h2 tw', 'falaise', 'La bolsa de Falaise'), ('h3 amber', 'el camino a paris', 'Camino a París', G)))

# ======================= LA NUEVE =======================
sc("Y aquí aparece otra historia española. El 24 de agosto por la noche, los primeros blindados aliados que entraron en París eran de la Nueve, la novena compañía de la división del general Leclerc. "
   "Casi todos sus soldados eran republicanos españoles que habían perdido la Guerra Civil.", M,
   bg='paris',
   html=H('left', ('date', 'el 24 de agosto', '24 de agosto de 1944'), ('h2 tw', 'la nueve', 'La Nueve'),
          ('h3 amber', 'republicanos espanoles', 'Republicanos españoles', G)))
sc("Sus semiorugas llevaban pintados nombres de batallas de la guerra de España: Guadalajara, Teruel, Ebro, Madrid, Guernica. Para ellos, liberar París era el primer paso para volver a liberar España. "
   "Ese segundo paso nunca llegó.", M,
   bg='paris',
   html=H('center', ('h3', 'guadalajara', 'Guadalajara · Teruel · Ebro · Madrid · Guernica'), ('h2 tw', 'el primer paso', 'El primer paso…'),
          ('h3 red', 'nunca llego', '…el segundo nunca llegó', G)))
sc("El 25 de agosto, París quedó libre. Menos de tres meses después del Día D, casi toda Francia estaba liberada. Desde el este y desde el oeste, Alemania estaba ya cercada.", I,
   bg='paris',
   html=H('center', ('date', 'el 25 de agosto', '25 de agosto de 1944'), ('h2 amber tw', 'paris quedo libre', 'París, libre'), ('h3', 'alemania estaba ya cercada', 'Alemania, entre dos frentes', G)))

# ======================= HOY =======================
sc("Hoy, sobre la playa de Omaha, en Colleville-sur-Mer, hay un cementerio con más de 9.300 cruces y estrellas de David blancas, alineadas sobre la hierba frente al mar.", M,
   bg='cementerio',
   html=H('center', ('h2 tw', 'colleville-sur-mer', 'Colleville-sur-Mer'), ('h3', 'mas de 9.300', '+9.300 tumbas'), ('h3 dim', 'frente al mar', 'frente al mar', G)))
sc("Cerca hay cementerios británicos, canadienses, polacos. Y también alemanes: en La Cambe descansan más de 21.000 soldados alemanes. Muchos eran chicos de 18 o 19 años.", M,
   bg='lacambe',
   html=H('left', ('h3', 'britanicos, canadienses', 'Británicos · canadienses · polacos'), ('h2 tw', 'la cambe', 'La Cambe'),
          ('h3 dim', 'mas de 21.000', '+21.000 soldados alemanes', G)))
sc("Cada 6 de junio, los últimos veteranos, ya centenarios, vuelven a esas playas. Cada año son menos. En 2024, en el 80 aniversario, apenas unas decenas pudieron hacer el viaje.", M,
   bg='playa',
   html=H('center', ('h3', 'cada 6 de junio', 'Cada 6 de junio'), ('h2 amber tw', 'cada ano son menos', 'Cada año son menos', G)))

# ======================= CIERRE =======================
sc("El Día D no ganó la guerra en un solo día. Pero en esas 24 horas se decidió que Europa occidental no sería liberada solo por el Ejército Rojo, y que la Europa de la posguerra tendría dos mitades.", M,
   bg='playa',
   html=H('center', ('h3', 'en un solo dia', 'No ganó la guerra en un día'), ('h2 tw', 'dos mitades', 'Pero dibujó la Europa de la posguerra', G)))
sc("Porque la libertad de un continente se ganó, metro a metro, en unas pocas playas de arena. Y la pagaron, sobre todo, chicos de veinte años.", M,
   bg='cementerio',
   html=H('center', ('q', 'la libertad de un continente', 'La libertad de un continente se ganó, metro a metro,<br>en unas pocas playas de arena.')))
sc("En el próximo capítulo: qué pasó con las armas secretas de Hitler cuando acabó la guerra. De los cohetes V-2 a la NASA, y su rastro en España. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿conocías la historia de Garbo o de la Nueve?", M,
   bg='playa',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Las armas nazis</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: The National WWII Museum, Naval History and Heritage Command, American Battle Monuments Commission, '
        'MI5 (agente Garbo), Mémorial de Caen, Ayuntamiento de París (La Nueve), Encyclopaedia Britannica. '
        'Imágenes: US Army, US Navy, US Coast Guard, NARA, Imperial War Museums y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Día D', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/omaha.jpg', 'fy': 0.5, 'l1': '6:30 · Omaha', 'l2': '2.400 bajas'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
