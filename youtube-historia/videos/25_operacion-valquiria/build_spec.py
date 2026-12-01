# Genera spec.json del episodio 25 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada de ejecuciones ni imágenes de los ahorcados; los juicios de Freisler solo en foto fija y con contexto.
# Fuentes: Gedenkstätte Deutscher Widerstand, Bundesarchiv, DHM (LeMO), USHMM, Britannica, bpb (Remer-Prozess 1952).
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'stauffenberg'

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
sc("20 de julio de 1944, las doce y cuarenta y dos del mediodía. En un barracón de madera del cuartel general de Hitler, en Prusia Oriental, explota una bomba escondida en un maletín. "
   "Hitler está a menos de dos metros. Y sobrevive.", T,
   bg='barracon', shade=True,
   html=H('center', ('date', 0, '20 de julio de 1944 · 12:42'), ('big', 0.3, 'Valquiria'),
          ('h2 red tw', 'y sobrevive', 'Y sobrevive', 'margin-top:20px')))
sc("Esta es la historia de la Operación Valquiria: el intento más serio de matar a Hitler y acabar con el régimen desde dentro. Quiénes lo planearon, por qué falló por tan poco, y el precio que pagaron.", M,
   bg='stauffenberg', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 25'), ('h1', 'la operacion valquiria', 'Operación Valquiria'),
          ('date', 'el precio que pagaron', 'El atentado contra Hitler', G)))

# ======================= LA RESISTENCIA =======================
sc("En 1944, la mayoría de los alemanes obedecía o callaba. Pero desde hacía años existía una resistencia dentro del propio ejército: oficiales, diplomáticos y políticos conservadores que veían que Hitler llevaba a Alemania a la catástrofe "
   "y que conocían los crímenes en el este.", I,
   bg='beck',
   html=H('left', ('h3', 'obedecia o callaba', 'La mayoría obedecía o callaba'), ('h2 tw', 'dentro del propio ejercito', 'Una resistencia en el ejército'),
          ('h3 red', 'los crimenes en el este', 'Conocían los crímenes', G)))
sc("Uno de sus líderes era el general Ludwig Beck, que había dimitido como jefe del Estado Mayor en 1938 porque se oponía a los planes de guerra de Hitler. Otro, el político Carl Goerdeler, antiguo alcalde de Leipzig, "
   "que iba a ser canciller si el golpe triunfaba.", I,
   side='right',
   html=H('left', ('h2 tw', 'ludwig beck', 'Ludwig Beck'), ('h3', 'habia dimitido', 'Dimitió en 1938'),
          ('h3 amber', 'carl goerdeler', 'Carl Goerdeler, futuro canciller', G)))
sc("El primero en intentarlo ni siquiera era militar. En noviembre de 1939, un carpintero, Georg Elser, escondió una bomba en una columna de la cervecería de Múnich donde Hitler daba un discurso cada año. "
   "Hitler acabó antes de lo previsto y se fue trece minutos antes de la explosión. Elser fue asesinado en Dachau en abril de 1945.", T,
   bg='elser',
   html=H('left', ('date', 'en noviembre de 1939', 'Noviembre de 1939'), ('h2 tw', 'georg elser', 'Georg Elser, carpintero'),
          ('h3 red', 'trece minutos antes', 'Hitler se fue 13 minutos antes', G)))
sc("Hubo intentos anteriores. En marzo de 1943, el coronel Henning von Tresckow consiguió meter una bomba disfrazada de botellas de licor en el avión de Hitler. "
   "El detonador falló, probablemente por el frío de la bodega. Nadie se enteró.", T,
   bg='tresckow',
   html=H('left', ('date', 'en marzo de 1943', 'Marzo de 1943'), ('h2 tw', 'henning von tresckow', 'Henning von Tresckow'),
          ('h3 red', 'el detonador fallo', 'El detonador falló', G)))
sc("Ocho días después, otro oficial, Rudolf von Gersdorff, se ofreció a morir con Hitler: llevaba dos bombas bajo el abrigo durante la visita a una exposición en Berlín. "
   "Hitler recorrió las salas en pocos minutos y se fue. Gersdorff tuvo que correr a un baño a desactivarlas.", T,
   bg='tresckow',
   html=H('left', ('h3', 'rudolf von gersdorff', 'Rudolf von Gersdorff'), ('h3', 'bajo el abrigo', 'Dos bombas bajo el abrigo'),
          ('h2 red tw', 'en pocos minutos', 'Hitler se fue en minutos', G)))
sc("Hitler parecía protegido por la suerte. Cambiaba sus planes en el último momento, viajaba sin avisar y estaba rodeado de escoltas. "
   "Hacía falta alguien que pudiera llegar hasta él con una bomba.", I,
   bg='wolfsschanze',
   html=H('left', ('h3', 'protegido por la suerte', '¿Protegido por la suerte?'), ('h2 tw', 'llegar hasta el', 'Alguien que llegara hasta él', G)))

# ======================= STAUFFENBERG =======================
sc("Ese hombre fue el coronel Claus Schenk von Stauffenberg. Nacido en 1907, de una familia noble católica de Suabia, era un oficial brillante. Estaba casado con Nina y tenía cuatro hijos. "
   "Al principio había simpatizado con algunas ideas del nazismo y con sus primeras victorias.", I,
   side='right',
   html=H('left', ('h2 tw', 'claus schenk von stauffenberg', 'Claus von Stauffenberg'), ('h3', 'nacido en 1907', 'Nacido en 1907'),
          ('h3 dim', 'al principio', 'Al principio, simpatizante', G)))
sc("Pero lo que vio en la guerra lo cambió: el trato a los prisioneros, el asesinato de judíos en el este y una estrategia que estaba destruyendo al ejército. "
   "Hacia 1942 ya pensaba que Hitler tenía que desaparecer.", T,
   bg='stauffenberg',
   html=H('left', ('h3', 'lo que vio en la guerra', 'Lo que vio en la guerra'), ('h3 red', 'el asesinato de judios', 'El asesinato de judíos'),
          ('h2 tw', 'tenia que desaparecer', 'Hitler tenía que desaparecer', G)))
sc("En abril de 1943, en Túnez, un avión aliado ametralló su vehículo. Perdió el ojo izquierdo, la mano derecha y dos dedos de la mano izquierda. "
   "Pasó meses en el hospital. Cuando salió, estaba más decidido que nunca.", M,
   bg='tunez',
   html=H('left', ('date', 'en abril de 1943', 'Túnez, abril de 1943'), ('h3 red', 'el ojo izquierdo', 'Un ojo · la mano derecha · dos dedos'),
          ('h2 tw', 'mas decidido que nunca', 'Más decidido que nunca', G)))
sc("En 1944 lo nombraron jefe de Estado Mayor del Ejército de Reserva, en Berlín. Ese cargo tenía una ventaja enorme: le daba acceso a las reuniones militares con Hitler.", I,
   bg='bendlerblock',
   html=H('left', ('h3', 'ejercito de reserva', 'Ejército de Reserva'), ('h2 amber tw', 'acceso a las reuniones', 'Acceso a Hitler', G)))

# ======================= EL PLAN =======================
sc("El plan tenía dos partes. La primera, matar a Hitler. La segunda, tomar el poder en Berlín usando un plan que el propio régimen había preparado: la Operación Valquiria.", I,
   bg='documentos',
   html=H('left', ('h3', 'matar a hitler', '1. Matar a Hitler'), ('h3', 'tomar el poder', '2. Tomar el poder'),
          ('h2 amber tw', 'la operacion valquiria', 'Operación Valquiria', G)))
sc("Valquiria era un plan oficial para movilizar al Ejército de Reserva si había una rebelión interna, por ejemplo de los millones de trabajadores forzados que había en Alemania. "
   "Los conspiradores lo reescribieron en secreto.", I,
   bg='documentos',
   html=H('left', ('h3', 'un plan oficial', 'Un plan oficial'), ('h3', 'una rebelion interna', 'Contra una rebelión interna'),
          ('h2 tw', 'lo reescribieron', 'Reescrito en secreto', G)))
sc("La idea era esta: al morir Hitler, se diría que las SS y el partido habían intentado un golpe. El ejército ocuparía los ministerios, detendría a los jefes nazis y tomaría las emisoras de radio. "
   "Después, un nuevo gobierno pediría la paz.", T,
   bg='berlin44',
   html=H('left', ('h3', 'las ss y el partido', '«Golpe de las SS»'), ('h3', 'ocuparia los ministerios', 'Ministerios · radio · detenciones'),
          ('h2 amber tw', 'pediria la paz', 'Un gobierno que pediría la paz', G)))
sc("Otros pensaban ya en el después. Un grupo reunido en la finca de Kreisau, en torno al conde Helmuth James von Moltke, preparaba en secreto una Alemania democrática y unida a Europa. "
   "Moltke fue detenido antes del atentado y ejecutado en enero de 1945.", I,
   bg='documentos',
   html=H('left', ('h3', 'kreisau', 'El Círculo de Kreisau'), ('h2 tw', 'helmuth james von moltke', 'Helmuth James von Moltke'),
          ('h3 dim', 'ejecutado en enero de 1945', 'Ejecutado en enero de 1945', G)))
sc("Tresckow lo resumió en una frase: el atentado había que intentarlo a toda costa, aunque fracasara, para demostrar al mundo y a la historia que la resistencia alemana se había atrevido.", M,
   bg='tresckow',
   html=H('left', ('h2 tw', 'a toda costa', '«A toda costa»'), ('q', 'se habia atrevido', '«Demostrar que la resistencia<br>se atrevió»', G)))

# ======================= 20 DE JULIO =======================
sc("En julio, Stauffenberg llevó la bomba dos veces a reuniones con Hitler, el 11 y el 15. Las dos veces faltaba Himmler, o algo cambió en el último momento, y no la activó.", I,
   bg='wolfsschanze',
   html=H('left', ('h3', 'el 11 y el 15', '11 y 15 de julio'), ('h2 red tw', 'no la activo', 'No la activó', G)))
sc("El 20 de julio voló a la Guarida del Lobo, el cuartel general de Hitler en Prusia Oriental, hoy Polonia: un recinto de búnkeres en medio de un bosque, rodeado de alambradas y minas. "
   "En su cartera llevaba dos paquetes de explosivo.", T,
   bg='wolfsschanze',
   html=H('left', ('h2 tw', 'la guarida del lobo', 'La Guarida del Lobo'), ('h3', 'rodeado de alambradas', 'Búnkeres · alambradas · minas'),
          ('h3 red', 'dos paquetes de explosivo', 'Dos paquetes de explosivo', G)))
sc("Por el calor, la reunión no se hizo en un búnker de hormigón, sino en un barracón de madera con las ventanas abiertas. Eso fue decisivo: en un búnker cerrado, la onda expansiva habría sido mucho más mortal.", I,
   bg='barracon',
   html=H('left', ('h3', 'por el calor', 'Por el calor…'), ('h2 tw', 'un barracon de madera', 'Un barracón de madera'),
          ('h3 amber', 'ventanas abiertas', 'Ventanas abiertas', G)))
sc("Antes de entrar, Stauffenberg pidió un sitio para cambiarse la camisa. Allí, con tres dedos y unas pinzas, empezó a activar los detonadores. Un ayudante lo interrumpió para meterle prisa. "
   "Solo le dio tiempo a preparar uno de los dos paquetes.", T,
   bg='stauffenberg',
   html=H('left', ('h3', 'con tres dedos', 'Con tres dedos y unas pinzas'), ('h3', 'lo interrumpio', 'Lo interrumpen'),
          ('h2 red tw', 'uno de los dos', 'Solo un paquete activado', G)))
sc("En el barracón había unas veinticuatro personas alrededor de una gran mesa de roble. Stauffenberg dejó el maletín debajo, cerca de Hitler. A los pocos minutos dijo que esperaba una llamada urgente y salió.", T,
   bg='barracon',
   html=H('left', ('h3', 'unas veinticuatro personas', 'Unas 24 personas'), ('h3', 'una gran mesa de roble', 'Una gran mesa de roble'),
          ('h2 tw', 'una llamada urgente', '«Una llamada urgente»', G)))
sc("Entonces ocurrió algo que cambió la historia. Un oficial, el coronel Heinz Brandt, tropezó con el maletín y lo movió al otro lado de una de las gruesas patas de la mesa. "
   "La madera quedó entre la bomba y Hitler.", T,
   bg='barracon',
   html=H('left', ('h2 tw', 'heinz brandt', 'Heinz Brandt'), ('h3', 'lo movio', 'Movió el maletín'),
          ('h2 red tw', 'entre la bomba y hitler', 'La pata de la mesa, en medio', G)))
sc("A las 12:42, la bomba explotó. El barracón quedó destrozado. Murieron cuatro personas, entre ellas Brandt y un taquígrafo. Hitler salió con los pantalones hechos jirones, los tímpanos dañados y quemaduras leves. "
   "Estaba vivo.", T,
   bg='ruinas_barracon',
   html=H('left', ('date', 'a las 12:42', '12:42'), ('h3 red', 'murieron cuatro personas', '4 muertos'),
          ('h2 tw', 'estaba vivo', 'Hitler, vivo', G)))
sc("Stauffenberg vio la explosión desde lejos, convencido de que nadie podía haber sobrevivido. Consiguió salir del recinto con una mezcla de sangre fría y suerte, y voló hacia Berlín. Tardaría unas dos horas en llegar, y durante el vuelo no podía saber qué estaba pasando en Berlín.", I,
   bg='wolfsschanze',
   html=H('left', ('h3', 'convencido', 'Convencido de que Hitler había muerto'), ('h2 tw', 'volo hacia berlin', 'Vuelo a Berlín', G)))

# ======================= BERLÍN =======================
sc("Y aquí falló la segunda parte del plan. En Berlín, los conspiradores recibieron noticias confusas: Hitler estaba herido, no muerto. El general Friedrich Olbricht dudó. "
   "Durante horas, no se dio la orden de Valquiria.", T,
   bg='bendlerblock',
   html=H('left', ('h3', 'noticias confusas', 'Noticias confusas'), ('h2 tw', 'friedrich olbricht', 'El general Olbricht duda'),
          ('h3 red', 'durante horas', 'Horas perdidas', G)))
sc("Cuando Stauffenberg llegó al Ministerio de la Guerra, el Bendlerblock, hacia las cuatro y media de la tarde, insistió en que Hitler estaba muerto y puso en marcha la operación. Pero se había perdido un tiempo precioso. "
   "Las emisoras de radio seguían en manos del régimen.", T,
   bg='bendlerblock',
   html=H('left', ('h2 tw', 'el bendlerblock', 'El Bendlerblock'), ('h3', 'puso en marcha', 'Valquiria, en marcha'),
          ('h3 red', 'las emisoras de radio', 'La radio, en manos del régimen', G)))
sc("Su jefe, el general Friedrich Fromm, conocía la conspiración, pero se negó a unirse al saber que Hitler seguía vivo. Los conspiradores lo encerraron en su despacho.", I,
   bg='bendlerblock',
   html=H('left', ('h2 tw', 'friedrich fromm', 'General Friedrich Fromm'), ('h3', 'se nego a unirse', 'Se negó'),
          ('h3 dim', 'lo encerraron', 'Encerrado en su despacho', G)))
sc("Mientras tanto, un comandante del batallón de guardia de Berlín, Otto Remer, recibió la orden de detener a Goebbels. Goebbels lo recibió, cogió el teléfono y llamó a la Guarida del Lobo. "
   "Le pasó a Hitler. Remer reconoció su voz.", T,
   bg='goebbels',
   html=H('left', ('h3', 'otto remer', 'El comandante Otto Remer'), ('h3', 'detener a goebbels', 'Orden: detener a Goebbels'),
          ('h2 red tw', 'reconocio su voz', 'Al teléfono: Hitler', G)))
sc("Hitler le ordenó aplastar el golpe y lo ascendió en ese mismo momento a coronel. Desde entonces, las tropas de Remer trabajaron para el régimen. "
   "Por la tarde, la radio anunció que Hitler había sobrevivido a un atentado.", T,
   bg='berlin44',
   html=H('left', ('h3', 'aplastar el golpe', '«Aplasta el golpe»'), ('h3', 'a coronel', 'Ascendido a coronel'),
          ('h2 tw', 'la radio anuncio', 'La radio: Hitler vive', G)))
sc("Solo en un lugar el golpe salió como estaba previsto: en París. Allí, el gobernador militar, el general Carl-Heinrich von Stülpnagel, mandó detener a unos 1.200 miembros de las SS y de la policía de seguridad sin disparar un tiro. "
   "Cuando se supo que Hitler estaba vivo, tuvo que soltarlos esa misma noche. Stülpnagel intentó suicidarse, quedó ciego y fue ahorcado semanas después.", T,
   bg='paris',
   html=H('left', ('date', 'en paris', 'París, 20 de julio'), ('h2 tw', 'carl-heinrich von stulpnagel', 'General von Stülpnagel'),
          ('h3 amber', 'unos 1.200', '1.200 SS detenidos…'), ('h3 red', 'tuvo que soltarlos', '…y liberados esa noche', G)))
sc("Esa misma tarde, Hitler recibió en la Guarida del Lobo a Mussolini, que tenía una visita prevista. Le enseñó el barracón destrozado y su uniforme roto. "
   "Le dijo que la providencia lo había salvado para cumplir su misión.", I,
   bg='mussolini',
   html=H('left', ('h3', 'a mussolini', 'Visita de Mussolini'), ('h3', 'el barracon destrozado', 'El barracón destrozado'),
          ('h2 red tw', 'la providencia', '«La providencia me salvó»', G)))

# ======================= LA NOCHE =======================
sc("Al caer la noche, oficiales leales a Hitler se rebelaron dentro del Bendlerblock. Hubo disparos. Stauffenberg fue herido en el brazo. Fromm, liberado, quiso borrar las pruebas de que conocía el complot.", T,
   bg='bendlerblock',
   html=H('left', ('h3', 'oficiales leales', 'Contragolpe en el Bendlerblock'), ('h3 red', 'herido en el brazo', 'Stauffenberg, herido'),
          ('h2 tw', 'borrar las pruebas', 'Fromm borra las pruebas', G)))
sc("Organizó un consejo de guerra improvisado. El general Beck, de 64 años, pidió una pistola para quitarse la vida; tras dos intentos fallidos, un sargento lo remató. "
   "Stauffenberg, Olbricht, su ayudante Werner von Haeften y el coronel Mertz von Quirnheim fueron condenados a muerte.", T,
   bg='bendlerblock',
   html=H('left', ('h3', 'un consejo de guerra', 'Consejo de guerra improvisado'), ('h3 dim', 'el general beck', 'Beck: suicidio'),
          ('h2 red tw', 'condenados a muerte', 'Cuatro condenados', G)))
sc("Poco después de medianoche, los fusilaron en el patio del Bendlerblock, a la luz de los faros de un camión. Según varios testigos, Stauffenberg gritó antes de morir: «¡Viva la sagrada Alemania!». "
   "Haeften se puso delante de él en el último momento.", M,
   bg='patio',
   html=H('left', ('h3', 'poco despues de medianoche', 'Poco después de medianoche'), ('q', 'viva la sagrada alemania', '«¡Viva la sagrada Alemania!»', G)))
sc("A la una de la madrugada, Hitler habló por radio a todos los alemanes. Dijo que una camarilla muy pequeña de oficiales ambiciosos y criminales había intentado matarlo, y prometió ajustar cuentas. "
   "Lo cumplió.", T,
   bg='radio',
   html=H('left', ('date', 'a la una de la madrugada', '21 de julio · 1:00'), ('h3', 'una camarilla muy pequena', '«Una camarilla muy pequeña»'),
          ('h2 red tw', 'lo cumplio', 'Ajustó cuentas', G)))

# ======================= LA VENGANZA =======================
sc("Al día siguiente, Tresckow, en el frente del este, se alejó de sus hombres y se suicidó con una granada para no delatar a nadie bajo tortura. "
   "La Gestapo creó una comisión especial para investigar el complot. Miles de personas fueron detenidas.", M,
   bg='tresckow',
   html=H('left', ('h3', 'tresckow', 'Tresckow se quita la vida'), ('h3', 'una comision especial', 'Comisión especial de la Gestapo'),
          ('h2 red tw', 'miles de personas', 'Miles de detenidos', G)))
sc("Los acusados fueron juzgados ante el Tribunal del Pueblo, presidido por Roland Freisler, un juez fanático que gritaba e insultaba a los acusados. Les quitaron los cinturones para que tuvieran que sujetarse los pantalones. "
   "Los juicios se filmaron para humillarlos.", T,
   bg='freisler',
   html=H('left', ('h2 tw', 'roland freisler', 'Roland Freisler'), ('h3', 'gritaba e insultaba', 'Gritaba e insultaba'),
          ('h3 red', 'para humillarlos', 'Filmados para humillarlos', G)))
sc("Algunos acusados le plantaron cara. Uno de ellos, el conde Ulrich-Wilhelm Schwerin von Schwanenfeld, dijo ante el tribunal que había pensado en los muchos asesinatos cometidos dentro y fuera de Alemania. "
   "Freisler no le dejó terminar.", I,
   bg='juicio',
   html=H('left', ('h3', 'le plantaron cara', 'Algunos plantaron cara'), ('q', 'los muchos asesinatos', '«Los muchos asesinatos…»', G)))
sc("Las condenas a muerte se ejecutaron sobre todo en la prisión berlinesa de Plötzensee. Se calcula que unas doscientas personas relacionadas con el 20 de julio fueron ejecutadas, "
   "y muchas más murieron en prisión o en los campos.", M,
   bg='plotzensee',
   html=H('left', ('h2 tw', 'plotzensee', 'Plötzensee'), ('big', 'unas doscientas', '≈ 200'),
          ('h3 dim', 'murieron en prision', 'ejecutados, y muchos más en prisión', G)))
sc("El régimen castigó también a las familias: lo llamaron «responsabilidad de sangre». Detuvieron a la mujer de Stauffenberg, Nina, embarazada, y a parientes de muchos conspiradores. "
   "Sus hijos fueron separados de sus madres y llevados a un hogar infantil en Bad Sachsa, con otros apellidos.", M,
   bg='familia',
   html=H('left', ('h3', 'responsabilidad de sangre', '«Responsabilidad de sangre»'), ('h3', 'embarazada', 'Nina von Stauffenberg, embarazada'),
          ('h2 red tw', 'con otros apellidos', 'Los niños, con otros apellidos', G)))
sc("Nina von Stauffenberg sobrevivió a la guerra. Su quinta hija nació en prisión, en enero de 1945. Los niños recuperaron su apellido al terminar la guerra, "
   "y el mayor, Berthold, llegó a ser general del nuevo ejército alemán democrático.", M,
   bg='familia',
   html=H('left', ('h3', 'sobrevivio a la guerra', 'Nina sobrevivió'), ('h3', 'en enero de 1945', 'Una hija nacida en prisión'),
          ('h2 amber tw', 'berthold', 'Berthold, general de la Bundeswehr', G)))
sc("La venganza alcanzó incluso al mariscal Erwin Rommel, el héroe del Afrika Korps, que conocía los planes de la conspiración. En octubre de 1944 le dieron a elegir: un juicio, o veneno y un funeral de Estado. "
   "Eligió el veneno.", T,
   bg='rommel',
   html=H('left', ('h2 tw', 'erwin rommel', 'Erwin Rommel'), ('h3', 'le dieron a elegir', 'Juicio… o veneno'),
          ('h3 red', 'eligio el veneno', 'Eligió el veneno', G)))
sc("Fromm, que había fusilado a Stauffenberg para salvarse, tampoco se salvó: fue condenado por cobardía y fusilado en marzo de 1945. "
   "Y Freisler murió en febrero de 1945, cuando una bomba estadounidense cayó sobre su tribunal durante un juicio.", I,
   bg='freisler',
   html=H('left', ('h3', 'fusilado en marzo de 1945', 'Fromm, fusilado en 1945'), ('h2 tw', 'freisler murio', 'Freisler muere en un bombardeo', G)))

# ======================= ¿POR QUÉ FALLÓ? =======================
sc("¿Por qué falló Valquiria? Por una suma de casualidades y errores: el barracón de madera en lugar del búnker, el segundo paquete de explosivo que no se activó, el maletín movido detrás de la pata de la mesa. "
   "Y en Berlín, horas de dudas.", I,
   bg='barracon',
   html=H('left', ('h3', 'el barracon de madera', 'El barracón de madera'), ('h3', 'el segundo paquete', 'El segundo paquete'),
          ('h3', 'el maletin movido', 'El maletín movido'), ('h2 red tw', 'horas de dudas', 'Horas de dudas', G)))
sc("Y el precio de ese fracaso fue enorme. Según muchos historiadores, en los diez meses siguientes, hasta el final de la guerra, murieron más soldados y civiles alemanes que en los casi cinco años anteriores. "
   "Los campos siguieron funcionando hasta el último momento.", M,
   bg='ruinas',
   html=H('left', ('h3', 'los diez meses siguientes', 'Los diez meses siguientes'), ('h2 red tw', 'murieron mas soldados', 'Más muertos que en cinco años', G)))

# ======================= MEMORIA =======================
sc("Durante años, muchos alemanes vieron a los conspiradores como traidores que habían roto su juramento en plena guerra. En 1952, el antiguo comandante Remer, convertido en político de extrema derecha, los llamó traidores en público.", I,
   bg='documentos',
   html=H('left', ('h3', 'como traidores', '¿Traidores?'), ('date', 'en 1952', '1952'), ('h2 tw', 'remer', 'Remer los insulta en público', G)))
sc("El fiscal Fritz Bauer lo llevó a juicio. El tribunal de Brunswick declaró que el régimen nazi era un Estado criminal y que resistirse a él había sido legítimo. Remer fue condenado a tres meses de prisión. "
   "Fue un momento clave para la nueva Alemania.", I,
   bg='documentos',
   html=H('left', ('h2 tw', 'fritz bauer', 'Fritz Bauer'), ('h3', 'un estado criminal', '«Un Estado criminal»'),
          ('h3 amber', 'legitimo', 'Resistir fue legítimo', G)))
sc("Hoy, en el patio del Bendlerblock donde fusilaron a Stauffenberg hay un monumento y un museo, el Memorial de la Resistencia Alemana. Muchos años, cada 20 de julio, allí juran bandera nuevos soldados del ejército alemán.", M,
   bg='memorial',
   html=H('left', ('h3', 'un monumento y un museo', 'Memorial de la Resistencia Alemana'), ('h2 amber tw', 'cada 20 de julio', 'Cada 20 de julio, la jura de bandera', G)))
sc("De la Guarida del Lobo quedan ruinas de hormigón en un bosque de Polonia, que se pueden visitar: los propios alemanes volaron los búnkeres en enero de 1945, al retirarse ante el Ejército Rojo. Del barracón del atentado solo queda una placa.", I,
   bg='wolfsschanze_hoy',
   html=H('left', ('h3', 'ruinas de hormigon', 'Ruinas de hormigón'), ('h3 dim', 'solo queda una placa', 'Del barracón, solo una placa', G)))
sc("Los historiadores siguen discutiendo sobre los conspiradores. Muchos tenían ideas conservadoras y algunos habían servido al régimen durante años. Pero al final arriesgaron su vida, y la de sus familias, para detener a Hitler.", M,
   bg='stauffenberg',
   html=H('left', ('h3', 'siguen discutiendo', 'Un debate abierto'), ('h3 dim', 'ideas conservadoras', 'Conservadores · algunos, antes leales al régimen'),
          ('h2 amber tw', 'arriesgaron su vida', 'Arriesgaron su vida', G)))

# ======================= CIERRE =======================
sc("Valquiria fracasó por unos centímetros de madera y unas horas de duda. Pero demostró que, incluso dentro del ejército de Hitler, hubo alemanes que dijeron basta.", M,
   bg='barracon',
   html=H('center', ('h3', 'unos centimetros de madera', 'Unos centímetros de madera…'), ('h2 amber tw', 'dijeron basta', 'Hubo quien dijo basta', G)))
sc("Porque la historia no la escriben solo los que ganan. También la escriben los que se atreven a intentarlo, aunque sepan que pueden perderlo todo.", M,
   bg='memorial',
   html=H('center', ('q', 'porque la historia', 'La historia también la escriben<br>los que se atreven a intentarlo.')))
sc("En el próximo capítulo seguiremos con otra de las grandes historias de la Segunda Guerra Mundial. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿qué crees que habría pasado si la bomba hubiera matado a Hitler?", M,
   bg='stauffenberg',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Muy pronto</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Gedenkstätte Deutscher Widerstand, Bundesarchiv, Deutsches Historisches Museum (LeMO), '
        'United States Holocaust Memorial Museum, Encyclopaedia Britannica, Bundeszentrale für politische Bildung (proceso Remer, 1952). '
        'Imágenes: Bundesarchiv y Wikimedia Commons (créditos en la descripción). Cifras de detenidos y ejecutados aproximadas.</div></div>')

spec = dict(title='Operación Valquiria', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/barracon_escombros.jpg', 'fy': 0.5, 'face': {'img': 'img/stauffenberg_cara.jpg', 'fy': 0.25, 'w': 40}, 'l1': '12:42', 'l2': 'Y sobrevivió'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
