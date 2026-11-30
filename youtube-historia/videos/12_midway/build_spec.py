# Genera spec.json del episodio 12 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'hiryu'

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
sc("4 de junio de 1942, diez y veintidós de la mañana. En medio del Pacífico, la flota más poderosa del mundo está a punto de lanzar sus aviones. "
   "Entonces, desde las nubes, caen en picado unos bombarderos estadounidenses. En cinco minutos, tres de los grandes portaaviones de Japón arden sin remedio.", T,
   bg='hiryu', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">4 de junio de 1942 · Pacífico</div><div class="big in" data-t="0.3" style="font-size:200px">10:22</div>'
        '<div class="h2 red in tw" data-cue="en cinco minutos" style="margin-top:20px">5 minutos · 3 portaaviones</div></div>')
sc("Seis meses antes, esos mismos barcos habían atacado Pearl Harbor. Esta es la historia de la batalla de Midway. "
   "Los cinco minutos que cambiaron la guerra del Pacífico.", M,
   bg='hiryu', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 12</div>'
        '<div class="h1 in" data-cue="la batalla de midway">Midway</div>'
        '<div class="date in" data-cue="cambiaron la guerra" style="margin-top:30px">Los cinco minutos que cambiaron la guerra</div></div>')

# ======================= JAPÓN, INVENCIBLE =======================
sc("En la primavera de 1942, Japón parecía imparable. En pocos meses había conquistado Filipinas, Malasia, Singapur, las Indias Orientales Neerlandesas y Birmania. "
   "Su imperio se extendía desde la frontera de la India hasta el centro del Pacífico.", I,
   bg='mapa',
   html='<div class="ov left"><div class="date in" data-cue="en la primavera de 1942">Primavera de 1942</div><div class="h3 in" data-cue="filipinas">Filipinas · Malasia · Singapur</div>'
        '<div class="h3 in" data-cue="indias orientales">Indias Orientales · Birmania</div><div class="h2 red in tw" data-cue="su imperio" style="margin-top:30px">Un imperio inmenso</div></div>', shade=True)
sc("Pero el almirante Isoroku Yamamoto, el hombre que había planeado Pearl Harbor, estaba preocupado. El ataque había dejado viva una amenaza: "
   "los portaaviones estadounidenses no estaban en el puerto aquel domingo. Y mientras existieran, Japón no estaría a salvo.", I,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="isoroku yamamoto">Isoroku<br>Yamamoto</div>'
        '<div class="h3 red in" data-cue="los portaaviones" style="margin-top:30px">Los portaaviones seguían vivos</div></div>')
sc("El 18 de abril de 1942 llegó la prueba. Dieciséis bombarderos del ejército de Estados Unidos despegaron de un portaaviones y bombardearon Tokio y otras ciudades japonesas. "
   "Fue el ataque del coronel Doolittle. Hizo poco daño, pero fue una humillación: el emperador ya no estaba a salvo.", T,
   bg='doolittle',
   html='<div class="ov left"><div class="date in" data-cue="el 18 de abril de 1942">18 de abril de 1942</div><div class="h2 in tw" data-cue="bombardearon tokio">Bombas sobre Tokio</div>'
        '<div class="h3 in" data-cue="doolittle">Ataque Doolittle</div><div class="h3 red in" data-cue="una humillacion" style="margin-top:30px">Una humillación</div></div>', shade=True)

# ======================= EL PLAN =======================
sc("Yamamoto preparó entonces un plan para acabar con la flota estadounidense de una vez. El objetivo sería Midway, un pequeño atolón en mitad del Pacífico, "
   "a unos 2.100 kilómetros de Hawái. Tenía un aeródromo y era la última base de Estados Unidos antes de sus islas.", I,
   bg='atolon',
   html='<div class="ov left"><div class="h2 in tw" data-cue="midway">Midway</div><div class="h3 in" data-cue="un pequeno atolon">Un atolón diminuto</div>'
        '<div class="big in" data-cue="2.100 kilometros" style="margin-top:20px">2.100 km</div><div class="h3 in" data-cue="2.100 kilometros">de Hawái</div></div>', shade=True)
sc("La idea era sencilla. Si Japón atacaba Midway, Estados Unidos tendría que defenderla con sus portaaviones. Y allí los estaría esperando toda la flota japonesa "
   "para destruirlos. Era un cebo y una trampa al mismo tiempo.", T,
   bg='mapa',
   html='<div class="ov center"><div class="h3 in" data-cue="si japon atacaba midway">1. Atacar Midway</div><div class="h3 in" data-cue="tendria que defenderla">2. Los portaaviones acuden</div>'
        '<div class="h3 red in" data-cue="para destruirlos">3. Destruirlos</div><div class="h1 in tw" data-cue="un cebo y una trampa" style="margin-top:30px">Cebo y trampa</div></div>')
sc("Para ello, Japón reunió una fuerza enorme: más de cien barcos, entre ellos cuatro grandes portaaviones, muchos acorazados, cruceros, submarinos y transportes con soldados para ocupar la isla. "
   "Al mismo tiempo, otra fuerza atacaría las islas Aleutianas, en Alaska, para distraer.", I,
   bg='flota',
   html='<div class="ov left"><div class="big in" data-cue="mas de cien barcos">+100</div><div class="h3 in" data-cue="mas de cien barcos">barcos japoneses</div>'
        '<div class="h3 in" data-cue="cuatro grandes portaaviones" style="margin-top:20px">4 grandes portaaviones</div><div class="h3 dim in" data-cue="aleutianas">Distracción: Aleutianas</div></div>', shade=True)
sc("Los cuatro portaaviones eran el Akagi, el Kaga, el Soryu y el Hiryu. Los cuatro habían participado en Pearl Harbor. Los mandaba el mismo vicealmirante, Chuichi Nagumo. "
   "Sus pilotos eran de los más experimentados del mundo.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="el akagi">Akagi · Kaga</div><div class="h3 in" data-cue="el soryu">Soryu · Hiryu</div>'
        '<div class="h3 amber in" data-cue="chuichi nagumo" style="margin-top:30px">Vicealmirante Nagumo</div></div>')

# ======================= EL MAR DEL CORAL =======================
sc("Pero un mes antes había pasado algo importante. A principios de mayo, en el mar del Coral, cerca de Australia, se libró la primera batalla de la historia entre portaaviones. "
   "Los barcos de los dos bandos ni siquiera llegaron a verse. Todo lo hicieron los aviones.", I,
   bg='coral',
   html='<div class="ov left"><div class="date in" data-cue="a principios de mayo">Mayo de 1942</div><div class="h2 in tw" data-cue="en el mar del coral">Mar del Coral</div>'
        '<div class="h3 red in" data-cue="ni siquiera llegaron a verse" style="margin-top:30px">Los barcos nunca se vieron</div></div>', shade=True)
sc("Estados Unidos perdió el portaaviones Lexington, y el Yorktown quedó muy dañado. Japón perdió un portaaviones pequeño, y dos de sus grandes portaaviones quedaron fuera de combate: "
   "uno, tocado por las bombas, y el otro, sin aviones suficientes. Ninguno de los dos estaría en Midway.", I,
   bg='lexington',
   html='<div class="ov left"><div class="h3 red in" data-cue="lexington">Lexington · hundido</div><div class="h3 in" data-cue="el yorktown">Yorktown · muy dañado</div>'
        '<div class="h2 in tw" data-cue="ninguno de los dos" style="margin-top:30px">Japón: 2 portaaviones menos</div></div>', shade=True)

# ======================= LOS DESCIFRADORES =======================
sc("Y había algo más que Japón no sabía. En un sótano sin ventanas de Pearl Harbor, un equipo de la Marina estadounidense llevaba meses trabajando en el código secreto de la flota japonesa. "
   "Al frente estaba un oficial excéntrico, el comandante Joseph Rochefort.", T,
   bg='codigo',
   html='<div class="ov left"><div class="h3 in" data-cue="en un sotano">Un sótano en Pearl Harbor</div><div class="h2 in tw" data-cue="el codigo secreto">El código japonés</div>'
        '<div class="h3 amber in" data-cue="joseph rochefort" style="margin-top:30px">Joseph Rochefort</div></div>', shade=True)
sc("Trabajaban en turnos de veinte horas, a veces con batín y zapatillas. No podían leer todos los mensajes, pero sí trozos. Y en mayo, en muchos de ellos aparecían dos letras: "
   "«AF». Era el objetivo del próximo gran ataque japonés. Pero ¿qué era AF?", I,
   bg='codigo',
   html='<div class="ov center"><div class="h3 in" data-cue="turnos de veinte horas">Turnos de 20 horas</div>'
        '<div class="big red in" data-cue="af" style="margin-top:30px">«AF»</div><div class="h3 in" data-cue="que era af">¿Qué era AF?</div></div>')
sc("Rochefort estaba convencido de que era Midway. Pero en Washington algunos creían que podía ser Hawái, Alaska o incluso la costa de Estados Unidos. "
   "Así que a uno de sus hombres se le ocurrió una trampa.", I,
   bg='codigo',
   html='<div class="ov center"><div class="h3 in" data-cue="era midway">Rochefort: Midway</div><div class="h3 dim in" data-cue="en washington">Washington: ¿Hawái? ¿Alaska?</div>'
        '<div class="h2 red in tw" data-cue="una trampa" style="margin-top:30px">Una trampa</div></div>')
sc("Por un cable submarino, para que los japoneses no lo oyeran, se pidió a Midway que enviara un falso mensaje por radio, sin cifrar: la planta que fabricaba agua dulce en la isla se había averiado. "
   "Poco después, los descifradores captaron un mensaje japonés: «AF tiene poca agua».", T,
   bg='codigo',
   html='<div class="ov center"><div class="h3 in" data-cue="un falso mensaje">Mensaje falso: «sin agua dulce»</div>'
        '<div class="q in" data-cue="af tiene poca agua" style="margin-top:40px">«AF tiene poca agua»</div><div class="h1 red in tw" data-cue="af tiene poca agua" data-d="1.5">AF = Midway</div></div>')
sc("Ya no había dudas. Y los descifradores sacaron aún más: las fuerzas que iban a participar, la ruta aproximada y la fecha, a principios de junio. "
   "Estados Unidos conocía buena parte del plan de Yamamoto antes de que empezara.", T,
   bg='codigo',
   html='<div class="ov left"><div class="h3 in" data-cue="las fuerzas">Las fuerzas</div><div class="h3 in" data-cue="la ruta">La ruta</div><div class="h3 in" data-cue="la fecha">La fecha</div>'
        '<div class="h2 red in tw" data-cue="conocia buena parte" style="margin-top:30px">Conocían el plan</div></div>', shade=True)

# ======================= NIMITZ =======================
sc("El jefe de la flota del Pacífico, el almirante Chester Nimitz, decidió arriesgarse. Tenía muchos menos barcos que Japón y ningún acorazado en condiciones. "
   "Pero si conocía la trampa, podía tender otra: esperar escondido al norte de Midway y atacar primero.", T,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="chester nimitz">Chester<br>Nimitz</div><div class="h3 in" data-cue="muchos menos barcos">Muchos menos barcos</div>'
        '<div class="h2 red in tw" data-cue="atacar primero" style="margin-top:30px">Atacar primero</div></div>')
sc("Solo tenía dos portaaviones listos, el Enterprise y el Hornet. Necesitaba un tercero. Y el único que quedaba era el Yorktown, que había llegado a Pearl Harbor destrozado tras el mar del Coral. "
   "Los técnicos calcularon que necesitaba unos tres meses de reparaciones.", I,
   bg='yorktown',
   html='<div class="ov left"><div class="h3 in" data-cue="el enterprise">Enterprise · Hornet</div><div class="h2 in tw" data-cue="el yorktown">Yorktown</div>'
        '<div class="h3 red in" data-cue="unos tres meses" style="margin-top:30px">Reparación: 3 meses</div></div>', shade=True)
sc("Nimitz les dio tres días. Unos 1.400 trabajadores del astillero trabajaron sin parar, día y noche. Remendaron la cubierta y reforzaron el casco. "
   "El 30 de mayo, el Yorktown salió del puerto más remendado que reparado, pero listo para luchar. Los japoneses lo creían hundido.", T,
   bg='yorktown',
   html='<div class="ov center"><div class="big in" data-cue="tres dias">3 días</div><div class="h3 in" data-cue="unos 1.400">1.400 trabajadores · día y noche</div>'
        '<div class="date in" data-cue="el 30 de mayo" style="margin-top:30px">30 de mayo de 1942</div><div class="h3 red in" data-cue="lo creian hundido">Japón lo creía hundido</div></div>')
sc("Al frente de los portaaviones iban dos almirantes. Frank Jack Fletcher, con el Yorktown, y Raymond Spruance, con el Enterprise y el Hornet. "
   "Spruance nunca había mandado portaaviones. Sustituía al almirante Halsey, ingresado en un hospital por una enfermedad de la piel.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="frank jack fletcher">Frank J. Fletcher · Yorktown</div><div class="h3 in" data-cue="raymond spruance">Raymond Spruance · Enterprise y Hornet</div>'
        '<div class="h3 dim in" data-cue="sustituia al almirante halsey" style="margin-top:30px">Sustituía a Halsey</div></div>')

# ======================= 4 DE JUNIO: AMANECER =======================
sc("El 4 de junio, de madrugada, Nagumo lanzó más de cien aviones contra Midway. Los defensores de la isla los vieron llegar en el radar. "
   "Despegaron todos sus aviones, pero los cazas estadounidenses eran viejos y lentos, y muchos fueron derribados en minutos.", T,
   bg='atolon',
   html='<div class="ov left"><div class="date in" data-cue="el 4 de junio">4 de junio · madrugada</div><div class="big in" data-cue="mas de cien aviones">+100</div>'
        '<div class="h3 in" data-cue="mas de cien aviones">aviones contra Midway</div><div class="h3 red in" data-cue="derribados en minutos" style="margin-top:20px">Cazas derribados en minutos</div></div>', shade=True)
sc("Las bombas cayeron sobre la isla. Ardieron depósitos de combustible, hangares y edificios. Entre los que filmaban el ataque desde la isla estaba un famoso director de Hollywood, John Ford, "
   "que servía en la Marina. Una explosión lo hirió, pero siguió rodando.", T,
   bg='atolon',
   html='<div class="ov left"><div class="h2 in tw" data-cue="las bombas cayeron">Bombas sobre Midway</div><div class="h3 in" data-cue="depositos de combustible">Combustible · hangares</div>'
        '<div class="h3 amber in" data-cue="john ford" style="margin-top:30px">John Ford rueda el ataque</div></div>', shade=True)
sc("Desde Midway salieron también aviones para atacar a la flota japonesa: bombarderos de la Marina, bombarderos pesados del ejército, aviones de los marines. "
   "Fue un desastre. Los cazas japoneses derribaron a muchos y casi ninguna bomba dio en el blanco.", T,
   bg='flota',
   html='<div class="ov center"><div class="h3 in" data-cue="bombarderos de la marina">Marina · Ejército · Marines</div>'
        '<div class="h1 red in tw" data-cue="fue un desastre" style="margin-top:20px">Un desastre</div><div class="h3 in" data-cue="casi ninguna bomba">Casi ninguna bomba acierta</div></div>')

# ======================= EL DILEMA DE NAGUMO =======================
sc("Mientras tanto, en el puente del Akagi, Nagumo tenía un problema. Sus pilotos le dijeron que había que atacar Midway otra vez. "
   "Y Nagumo tenía en reserva decenas de aviones armados con torpedos y bombas especiales contra barcos, preparados por si aparecía la flota enemiga.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="en el puente del akagi">Puente del Akagi</div><div class="h2 in tw" data-cue="atacar midway otra vez">¿Atacar Midway otra vez?</div>'
        '<div class="h3 in" data-cue="en reserva" style="margin-top:30px">Reserva: torpedos contra barcos</div></div>')
sc("No había visto ninguno. Así que, poco después de las siete, ordenó cambiar los torpedos por bombas para atacar la isla. Era un trabajo lento y pesado, en cubiertas abarrotadas. "
   "Y entonces llegó un mensaje de uno de sus hidroaviones de reconocimiento.", T,
   bg='portaaviones',
   html='<div class="ov center"><div class="date in" data-cue="poco despues de las siete">≈ 7:15</div><div class="h2 in tw" data-cue="cambiar los torpedos">Torpedos → bombas</div>'
        '<div class="h3 red in" data-cue="llego un mensaje" style="margin-top:30px">Llega un mensaje</div></div>')
sc("Ese hidroavión, del crucero Tone, había despegado con media hora de retraso. Y ahora informaba de barcos enemigos al noreste. Primero dijo diez barcos, sin más. "
   "Más tarde, añadió algo que heló a Nagumo: parecía que había un portaaviones.", T,
   bg='portaaviones',
   html='<div class="ov center"><div class="h3 in" data-cue="media hora de retraso">Despegó 30 min tarde</div><div class="h3 in" data-cue="diez barcos">«Diez barcos enemigos»</div>'
        '<div class="h1 red in tw" data-cue="un portaaviones" style="margin-top:30px">«Un portaaviones»</div></div>')
sc("Nagumo dudó. Podía lanzar ya los aviones que tenía, sin cazas de escolta y con armas mezcladas. O podía esperar: recoger primero a los aviones que volvían de Midway, "
   "que se estaban quedando sin combustible, y preparar un gran ataque bien armado. Eligió esperar. Y volvió a ordenar que se cambiaran las bombas por torpedos.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="lanzar ya">¿Atacar ya?</div><div class="h3 in" data-cue="podia esperar">¿O esperar?</div>'
        '<div class="h2 red in tw" data-cue="eligio esperar" style="margin-top:30px">Eligió esperar</div></div>')
sc("Sobre las cubiertas y en los hangares, los mecánicos trabajaban a toda prisa. Bombas y torpedos se amontonaban junto a los aviones, con mangueras de combustible por todas partes. "
   "Los portaaviones japoneses eran, en ese momento, auténticos polvorines.", T,
   bg='portaaviones',
   html='<div class="ov center"><div class="h3 in" data-cue="los mecanicos">Mecánicos a toda prisa</div><div class="h3 in" data-cue="bombas y torpedos">Bombas y torpedos en cubierta</div>'
        '<div class="h1 red in tw" data-cue="autenticos polvorines" style="margin-top:30px">Polvorines</div></div>')

# ======================= LOS TORPEDEROS =======================
sc("Spruance, en cambio, no esperó. Calculó que podía sorprender a los japoneses mientras recogían a sus aviones, y lanzó todo lo que tenía, aunque los portaaviones japoneses estaban casi en el límite de alcance. "
   "Los aviones despegaron a partir de las siete de la mañana.", T,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="no espero">Spruance no espera</div><div class="h3 in" data-cue="lanzo todo lo que tenia">Lanza todo lo que tiene</div>'
        '<div class="h3 red in" data-cue="en el limite de alcance" style="margin-top:30px">Al límite del alcance</div></div>')
sc("Los primeros en encontrar a la flota japonesa fueron los torpederos. Eran aviones lentos y anticuados, que tenían que volar bajos y en línea recta para soltar sus torpedos. "
   "Llegaron sin cazas que los protegieran.", T,
   bg='torpederos',
   html='<div class="ov left"><div class="h2 in tw" data-cue="los torpederos">Los torpederos</div><div class="h3 in" data-cue="lentos y anticuados">Lentos y anticuados</div>'
        '<div class="h3 red in" data-cue="sin cazas" style="margin-top:30px">Sin escolta</div></div>', shade=True)
sc("El escuadrón Torpedo 8, del Hornet, atacó con quince aviones. Los cazas japoneses los derribaron a todos. De los treinta hombres que iban en ellos, solo sobrevivió uno, "
   "el alférez George Gay, que pasó horas flotando en el agua en medio de la batalla.", M,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="torpedo 8">Torpedo 8 · Hornet</div><div class="big red in" data-cue="quince aviones">15 → 0</div>'
        '<div class="h3 in" data-cue="de los treinta hombres" style="margin-top:20px">30 hombres · 1 superviviente</div><div class="h3 amber in" data-cue="george gay">George Gay</div></div>')
sc("Les siguieron los torpederos del Enterprise y los del Yorktown. También fueron masacrados. De unos cuarenta torpederos que atacaron aquella mañana, volvieron muy pocos. "
   "Y ni uno solo de sus torpedos alcanzó a un portaaviones japonés.", M,
   bg='torpederos',
   html='<div class="ov center"><div class="big in" data-cue="unos cuarenta torpederos">≈ 40</div><div class="h3 in" data-cue="volvieron muy pocos">torpederos · volvieron muy pocos</div>'
        '<div class="h2 red in tw" data-cue="ni uno solo" style="margin-top:30px">Ningún impacto</div></div>', shade=True)
sc("Parecía un sacrificio inútil. Pero no lo fue. Para derribarlos, los cazas japoneses habían bajado hasta casi tocar el agua y se habían quedado sin munición y sin combustible. "
   "El cielo sobre la flota japonesa estaba, de repente, vacío.", T,
   bg='torpederos',
   html='<div class="ov center"><div class="h3 dim in" data-cue="parecia un sacrificio inutil">¿Un sacrificio inútil?</div><div class="h3 in" data-cue="casi tocar el agua">Cazas japoneses a ras del agua</div>'
        '<div class="h1 red in tw" data-cue="de repente, vacio" style="margin-top:30px">Cielo vacío</div></div>')

# ======================= LOS CINCO MINUTOS =======================
sc("Mientras tanto, los bombarderos en picado del Enterprise, dirigidos por el capitán de corbeta Wade McClusky, no encontraban a los japoneses. Estaban casi sin combustible. "
   "Entonces McClusky vio un destructor japonés que navegaba a toda velocidad, dejando una estela blanca. Decidió seguirlo.", T,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="wade mcclusky">Wade McClusky</div><div class="h3 in" data-cue="casi sin combustible">Casi sin combustible</div>'
        '<div class="h3 red in" data-cue="decidio seguirlo" style="margin-top:30px">Sigue a un destructor</div></div>')
sc("El destructor lo llevó directo a la flota de Nagumo. Y por casualidad, casi al mismo tiempo, llegaron desde otra dirección los bombarderos del Yorktown. "
   "Abajo, las cubiertas japonesas estaban llenas de aviones preparándose para despegar.", T,
   bg='bombarderos',
   html='<div class="ov left"><div class="h3 in" data-cue="directo a la flota">Directo a la flota</div><div class="h3 in" data-cue="los bombarderos del yorktown">+ los del Yorktown</div>'
        '<div class="h2 red in tw" data-cue="llenas de aviones" style="margin-top:30px">Cubiertas llenas</div></div>', shade=True)
sc("A las diez y veintidós empezaron a caer en picado desde más de cuatro mil metros. El Kaga recibió varias bombas y se convirtió en una hoguera. "
   "El Akagi, el buque insignia de Nagumo, recibió una bomba que estalló entre los aviones del hangar.", T,
   bg='bombarderos',
   html=timeline([('10:22', 'Kaga', 'el kaga'), ('≈ 10:26', 'Akagi', 'el akagi')], title='En picado'))
sc("Y el Soryu, atacado por los aviones del Yorktown, recibió tres impactos. Las bombas, el combustible y los torpedos amontonados hicieron el resto. "
   "En unos cinco minutos, tres de los cuatro grandes portaaviones japoneses estaban ardiendo y ya no podían salvarse.", T,
   bg='hiryu',
   html='<div class="ov center"><div class="h2 in tw" data-cue="y el soryu">Soryu</div><div class="h3 in" data-cue="tres impactos">3 impactos</div>'
        '<div class="big red in" data-cue="en unos cinco minutos" style="margin-top:20px">5 min</div><div class="h3 in" data-cue="tres de los cuatro">3 de 4 portaaviones</div></div>', shade=True)
sc("En los barcos, el infierno. Explosiones en cadena, incendios imposibles de apagar, marineros saltando al agua. Nagumo tuvo que abandonar el Akagi y pasar a un crucero. "
   "Cientos de hombres murieron en cada uno de aquellos portaaviones.", M,
   bg='hiryu',
   html='<div class="ov center"><div class="h3 in" data-cue="explosiones en cadena">Explosiones en cadena</div><div class="h3 in" data-cue="abandonar el akagi">Nagumo abandona el Akagi</div>'
        '<div class="h2 red in tw" data-cue="cientos de hombres" style="margin-top:30px">Cientos de muertos en cada barco</div></div>')

# ======================= EL HIRYU =======================
sc("Pero quedaba uno. El Hiryu estaba algo más lejos y se había salvado. A bordo iba el contraalmirante Tamon Yamaguchi, uno de los oficiales más agresivos de la flota. "
   "Sin esperar órdenes, lanzó sus aviones contra el enemigo.", T,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="quedaba uno">Queda uno: el Hiryu</div><div class="h3 in" data-cue="tamon yamaguchi">Tamon Yamaguchi</div>'
        '<div class="h3 red in" data-cue="lanzo sus aviones" style="margin-top:30px">Contraataca</div></div>')
sc("Encontraron al Yorktown. Al mediodía le acertaron con tres bombas, pero sus marineros apagaron los incendios y lo pusieron en marcha otra vez. "
   "Por la tarde llegó una segunda oleada japonesa, y dos torpedos lo dejaron escorado y sin energía. La tripulación tuvo que abandonarlo.", T,
   bg='yorktown',
   html='<div class="ov left"><div class="h3 in" data-cue="al mediodia">Mediodía: 3 bombas</div><div class="h3 in" data-cue="lo pusieron en marcha">Lo ponen en marcha otra vez</div>'
        '<div class="h3 red in" data-cue="dos torpedos" style="margin-top:20px">Tarde: 2 torpedos</div><div class="h2 in tw" data-cue="abandonarlo">Abandonado</div></div>', shade=True)
sc("Fletcher pasó el mando a Spruance. Y a última hora de la tarde, los bombarderos del Enterprise encontraron al Hiryu y lo alcanzaron con cuatro bombas. "
   "Al día siguiente, Yamaguchi decidió hundirse con su barco.", M,
   bg='hiryu',
   html='<div class="ov left"><div class="h3 in" data-cue="paso el mando">Fletcher → Spruance</div><div class="h2 red in tw" data-cue="encontraron al hiryu">El Hiryu, alcanzado</div>'
        '<div class="h3 in" data-cue="hundirse con su barco" style="margin-top:30px">Yamaguchi se hunde con él</div></div>', shade=True)
sc("Aquí hay una foto que sobrevivió a la batalla. La tomó un avión japonés la mañana del 5 de junio. Muestra al Hiryu, todavía a flote, con la cubierta destrozada. "
   "Unas horas después se hundió.", M,
   bg='hiryu',
   html='<div class="ov center"><div class="date in" data-cue="la manana del 5 de junio">5 de junio de 1942</div><div class="h2 in tw" data-cue="muestra al hiryu">El Hiryu, aún a flote</div></div>', shade=True)

# ======================= LA PRUDENCIA DE SPRUANCE =======================
sc("Esa noche, Yamamoto intentó una última jugada: lanzar sus acorazados contra los portaaviones estadounidenses en la oscuridad, cuando los aviones no podían volar. "
   "Spruance lo intuyó y se retiró hacia el este durante la noche. Lo criticaron por ser demasiado prudente. Pero evitó la trampa.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="sus acorazados">Yamamoto: acorazados de noche</div><div class="h3 in" data-cue="se retiro hacia el este">Spruance se retira</div>'
        '<div class="h2 red in tw" data-cue="evito la trampa" style="margin-top:30px">Evita la trampa</div></div>')
sc("El 5 de junio, Yamamoto suspendió la operación. La flota japonesa dio media vuelta. En los días siguientes, los aviones estadounidenses hundieron además un crucero pesado, el Mikuma.", I,
   bg='mikuma',
   html='<div class="ov left"><div class="date in" data-cue="el 5 de junio">5 de junio</div><div class="h2 in tw" data-cue="suspendio la operacion">Operación suspendida</div>'
        '<div class="h3 red in" data-cue="el mikuma" style="margin-top:30px">Hundido el crucero Mikuma</div></div>', shade=True)
sc("Y el Yorktown, que seguía a flote y estaba siendo remolcado, recibió el golpe final. El 6 de junio, un submarino japonés lo torpedeó, y también al destructor Hammann, que estaba a su lado. "
   "El Hammann se hundió casi en el acto. El Yorktown aguantó hasta el amanecer del 7 de junio.", M,
   bg='yorktown',
   html='<div class="ov left"><div class="date in" data-cue="el 6 de junio">6 de junio</div><div class="h3 in" data-cue="un submarino japones">Un submarino japonés</div>'
        '<div class="h3 red in" data-cue="el hammann se hundio">Hammann · hundido</div><div class="h2 in tw" data-cue="el yorktown aguanto">Yorktown · 7 de junio</div></div>', shade=True)

# ======================= EL BALANCE =======================
sc("El balance fue demoledor. Japón perdió cuatro portaaviones, un crucero pesado, casi 300 aviones y unos 3.000 hombres, entre ellos muchos de sus pilotos y mecánicos más experimentados.", T,
   bg='hiryu',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">Japón</div><div class="big red in" data-cue="cuatro portaaviones">4</div><div class="h3 in" data-cue="cuatro portaaviones">portaaviones</div>'
        '<div class="h3 in" data-cue="casi 300 aviones" style="margin-top:20px">≈ 300 aviones · ≈ 3.000 hombres</div></div>')
sc("Estados Unidos perdió el Yorktown, un destructor, unos 145 aviones y 307 hombres. En un solo día, el equilibrio del Pacífico había dado la vuelta.", I,
   bg='yorktown',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">Estados Unidos</div><div class="h3 in" data-cue="el yorktown">Yorktown · 1 destructor</div>'
        '<div class="big in" data-cue="307 hombres" style="margin-top:20px">307</div><div class="h3 in" data-cue="307 hombres">muertos</div></div>', shade=True)
sc("En Japón, la derrota se ocultó. La prensa la presentó como una victoria. Los heridos fueron aislados para que no contaran lo que habían visto, "
   "y durante mucho tiempo ni siquiera buena parte del gobierno conoció toda la verdad.", I,
   bg='flota',
   html='<div class="ov center"><div class="h2 in tw" data-cue="la derrota se oculto">Derrota oculta</div><div class="h3 in" data-cue="como una victoria">«Una victoria»</div>'
        '<div class="h3 red in" data-cue="los heridos fueron aislados" style="margin-top:30px">Heridos aislados</div></div>', shade=True)

# ======================= POR QUÉ CAMBIÓ LA GUERRA =======================
sc("¿Por qué fue tan decisiva Midway? Porque los portaaviones eran ya el arma más importante del mar. Y Japón no podía reponerlos. "
   "Un gran portaaviones tardaba años en construirse, y su industria era mucho más pequeña que la estadounidense.", I,
   bg='portaaviones',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">¿Por qué fue decisiva?</div><div class="h2 in tw" data-cue="el arma mas importante">Los portaaviones</div>'
        '<div class="h3 red in" data-cue="no podia reponerlos" style="margin-top:30px">Japón no podía reponerlos</div></div>')
sc("Estados Unidos, en cambio, construyó durante la guerra decenas de portaaviones. Tras Midway, Japón ya nunca volvió a lanzar una gran ofensiva en el Pacífico. "
   "Dos meses después, los marines desembarcaron en Guadalcanal. La iniciativa había cambiado de bando.", T,
   bg='guadalcanal',
   html='<div class="ov left"><div class="h3 in" data-cue="decenas de portaaviones">EE. UU.: decenas de portaaviones</div><div class="h3 in" data-cue="nunca volvio">Japón: ninguna gran ofensiva más</div>'
        '<div class="date in" data-cue="dos meses despues" style="margin-top:20px">Agosto de 1942</div><div class="h2 red in tw" data-cue="guadalcanal">Guadalcanal</div></div>', shade=True)
sc("Midway no ganó la guerra en un día. Quedaban más de tres años de combates terribles. Pero a partir de entonces, la pregunta ya no era quién ganaría en el Pacífico, "
   "sino cuánto tardaría Estados Unidos en hacerlo.", M,
   bg='guadalcanal',
   html='<div class="ov center"><div class="h3 in" data-cue="mas de tres anos">Quedaban más de 3 años</div>'
        '<div class="h2 red in tw" data-cue="cuanto tardaria" style="margin-top:30px">¿Cuánto tardaría?</div></div>')

# ======================= LA SUERTE Y LOS HOMBRES =======================
sc("Mucho se ha hablado de la suerte en Midway. Un hidroavión que despegó tarde, un destructor que dejó una estela, dos grupos de bombarderos que llegaron a la vez sin haberlo planeado. "
   "Todo eso es verdad.", I,
   bg='bombarderos',
   html='<div class="ov left"><div class="h2 in tw" data-cue="la suerte">¿Suerte?</div><div class="h3 in" data-cue="un hidroavion">Un hidroavión que despegó tarde</div>'
        '<div class="h3 in" data-cue="un destructor">Un destructor y su estela</div><div class="h3 in" data-cue="dos grupos">Dos ataques a la vez</div></div>', shade=True)
sc("Pero la suerte solo sirvió porque antes otros hicieron su trabajo. Los descifradores que adivinaron el plan. Los trabajadores que repararon el Yorktown en tres días. "
   "Y los pilotos de los torpederos, que murieron sabiendo que tenían pocas posibilidades.", M,
   bg='torpederos',
   html='<div class="ov left"><div class="h3 in" data-cue="los descifradores">Los descifradores</div><div class="h3 in" data-cue="los trabajadores">Los trabajadores del astillero</div>'
        '<div class="h2 red in tw" data-cue="los pilotos de los torpederos" style="margin-top:20px">Los pilotos de los torpederos</div></div>', shade=True)
sc("Rochefort nunca recibió en vida la medalla que sus jefes pidieron para él. Se la concedieron en 1986, diez años después de su muerte. "
   "George Gay vivió hasta 1994. Cuando murió, sus cenizas se esparcieron en el mar, cerca de donde cayó su escuadrón.", M,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="rochefort nunca recibio">Rochefort: medalla en 1986</div>'
        '<div class="h3 in" data-cue="george gay vivio" style="margin-top:20px">George Gay (1917-1994)</div><div class="h3 amber in" data-cue="sus cenizas">Sus cenizas, sobre el mar de Midway</div></div>')
sc("Y John Ford convirtió lo que había rodado en un documental de dieciocho minutos, «La batalla de Midway». Ganó el Óscar. "
   "Muchas de las imágenes que estás viendo en este capítulo salieron de su cámara y de las de los fotógrafos de la Marina.", I,
   bg='atolon',
   html='<div class="ov left"><div class="h2 in tw" data-cue="john ford">John Ford</div><div class="h3 in" data-cue="la batalla de midway">«La batalla de Midway» (1942)</div>'
        '<div class="h3 amber in" data-cue="gano el oscar" style="margin-top:30px">Óscar al mejor documental</div></div>', shade=True)

# ======================= HOY =======================
sc("Hoy, Midway es una reserva natural, poblada por cientos de miles de albatros. En 2019, una expedición localizó a más de cinco mil metros de profundidad los restos del Kaga y del Akagi. "
   "El Hiryu y el Soryu siguen perdidos en el fondo del Pacífico.", M,
   bg='atolon',
   html='<div class="ov left"><div class="h3 in" data-cue="una reserva natural">Hoy: reserva natural</div><div class="date in" data-cue="en 2019" style="margin-top:20px">2019</div>'
        '<div class="h2 in tw" data-cue="el kaga y del akagi">Kaga y Akagi, localizados</div><div class="h3 dim in" data-cue="siguen perdidos">Hiryu y Soryu, aún perdidos</div></div>', shade=True)

# ======================= CIERRE =======================
sc("Midway nos enseña algo que se repite en toda la guerra. Las batallas no solo se ganan con más barcos o más armas. "
   "Se ganan con información, con decisiones tomadas en segundos y con el valor de quienes van delante sabiendo que quizá no vuelvan.", M,
   bg='torpederos',
   html='<div class="ov center"><div class="h3 in" data-cue="con informacion">Información</div><div class="h3 in" data-cue="decisiones tomadas en segundos">Decisiones en segundos</div>'
        '<div class="h3 red in tw" data-cue="el valor" style="margin-top:30px">Valor</div></div>')
sc("Porque a veces el destino de millones de personas cabe en cinco minutos y en un cielo que, de repente, se queda vacío.", M,
   bg='hiryu',
   html='<div class="ov center"><div class="q in" data-cue="a veces el destino">A veces el destino de millones de personas<br>cabe en cinco minutos.</div></div>')
sc("En el próximo capítulo entramos en la organización más temida del Tercer Reich: las SS por dentro, cómo convertían a jóvenes normales en verdugos. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿qué habrías hecho tú en el lugar de Nagumo?", M,
   bg='atolon',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Las SS por dentro</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Naval History and Heritage Command, National Security Agency, NAVSEA, Britannica, National Archives (NARA). '
        'Imágenes: US Navy, NARA y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Midway', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/hiryu.jpg', 'fy': 0.5, 'face': {'img': 'personas/nagumo.jpg', 'fx': 0.5, 'fy': 0.25, 'zoom': 1.8, 'w': 38}, 'l1': '10:22', 'l2': '4 portaaviones'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
