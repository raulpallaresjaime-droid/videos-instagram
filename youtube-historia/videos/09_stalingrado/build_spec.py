# Genera spec.json del episodio 9 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'stalingrado_ruinas'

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
sc("Otoño de 1942. En una ciudad a orillas del río Volga, soldados alemanes y soviéticos luchan por cada calle, por cada casa, por cada escalera. "
   "Hay edificios en los que la planta baja es alemana y la de arriba es soviética. Los alemanes le pusieron un nombre: la guerra de las ratas.", T,
   bg='stalingrado_ruinas', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">Otoño de 1942 · río Volga</div><div class="h1 in" data-t="0.3">Casa por casa</div>'
        '<div class="h2 red in tw" data-cue="la guerra de las ratas" style="margin-top:30px">«La guerra de las ratas»</div></div>')
sc("Durante más de cinco meses, cientos de miles de hombres murieron por una ciudad en ruinas. Al final, un ejército alemán entero dejó de existir. "
   "Esta es la historia de Stalingrado. La batalla que cambió el rumbo de la Segunda Guerra Mundial.", M,
   bg='stalingrado_vista', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 9</div>'
        '<div class="h1 in" data-cue="la historia de stalingrado">Stalingrado</div>'
        '<div class="date in" data-cue="cambio el rumbo" style="margin-top:30px">Agosto de 1942 – febrero de 1943</div></div>')

# ======================= 1942: EL PETRÓLEO =======================
sc("Para entender Stalingrado hay que volver al invierno anterior. A finales de 1941, la invasión de la Unión Soviética se había atascado a las puertas de Moscú. "
   "La guerra rápida que Hitler había prometido no iba a llegar. Y una guerra larga necesitaba algo que Alemania no tenía: petróleo.", I,
   bg='schnee_moskau',
   html='<div class="ov center"><div class="date in" data-t="0.2">Invierno de 1941</div><div class="h2 in tw" data-cue="a las puertas de moscu">Frenados ante Moscú</div>'
        '<div class="h1 red in" data-cue="petroleo" style="margin-top:30px">Petróleo</div></div>')
sc("El petróleo estaba en el sur, en el Cáucaso, en los pozos de Maikop, Grozni y Bakú. Así que en el verano de 1942 Hitler lanzó una nueva ofensiva hacia allí. "
   "Su nombre en clave era Caso Azul. Empezó el 28 de junio, y al principio todo fue como la seda.", T,
   bg='don_vormarsch',
   html='<div class="ov left"><div class="date in" data-cue="el 28 de junio">28 de junio de 1942</div><div class="h2 in tw" data-cue="caso azul">«Caso Azul»</div>'
        '<div class="h3 in" data-cue="maikop" style="margin-top:30px">Maikop · Grozni · Bakú</div></div>', shade=True)
sc("Los carros alemanes avanzaron cientos de kilómetros por las estepas del Don. En julio, Hitler, convencido de que el enemigo estaba casi derrotado, cometió un error: "
   "dividió sus fuerzas. Una parte seguiría hacia el petróleo del Cáucaso. La otra iría hacia el este, hacia el río Volga. Hacia Stalingrado.", T,
   bg='don_vormarsch',
   html='<div class="ov center"><div class="h3 dim in" data-cue="dividio sus fuerzas">Julio de 1942: Hitler divide sus fuerzas</div>'
        '<div class="row in" data-cue="una parte" style="gap:80px;margin-top:40px"><div class="h3">↓ Cáucaso<br><span class="dim">petróleo</span></div>'
        '<div class="h3 in" data-cue="hacia el rio volga">→ Volga<br><span class="red">Stalingrado</span></div></div></div>')

# ======================= LA CIUDAD =======================
sc("Stalingrado era una ciudad industrial de unos 400.000 habitantes, estirada a lo largo de la orilla del Volga. Allí había fábricas de tractores, de cañones, de acero. "
   "Y el Volga era una autopista: por él subían el petróleo y los suministros del sur hacia el resto de la Unión Soviética.", I,
   bg='stalingrado_1942',
   html='<div class="ov left"><div class="h1 in" data-t="0.2">Stalingrado</div><div class="h3 in" data-cue="unos 400.000">≈ 400.000 habitantes</div>'
        '<div class="h3 in" data-cue="fabricas de tractores" style="margin-top:20px">Tractores · cañones · acero</div><div class="h3 amber in" data-cue="una autopista" style="margin-top:20px">El Volga: la gran ruta</div></div>', shade=True)
sc("Pero había algo más. La ciudad llevaba el nombre de Stalin. Para él, perderla era impensable. Y para Hitler, tomarla se convirtió en una obsesión personal. "
   "Lo que para los generales era un objetivo militar acabó siendo un duelo entre dos dictadores.", T,
   bg='stalingrado_1942',
   html='<div class="ov center"><div class="h1 in tw" data-cue="el nombre de stalin">«La ciudad de Stalin»</div>'
        '<div class="h3 red in" data-cue="un duelo entre dos dictadores" style="margin-top:40px">Un duelo entre dos dictadores</div></div>')
sc("El encargado de tomarla fue el Sexto Ejército alemán, el más poderoso de la Wehrmacht, mandado por el general Friedrich Paulus. "
   "Paulus era un oficial de Estado Mayor, metódico y obediente, que había ayudado a planear la invasión de la Unión Soviética. Nunca había mandado un ejército en combate hasta ese año.", I,
   side='right',
   html='<div class="ov left"><div class="h3 dim in" data-cue="sexto ejercito">El 6.º Ejército</div><div class="h1 in" data-cue="friedrich paulus">Friedrich<br>Paulus</div>'
        '<div class="h3 in" data-cue="metodico y obediente" style="margin-top:30px">Metódico · obediente</div></div>')
sc("Del otro lado, Stalin firmó el 28 de julio de 1942 la orden número 227, conocida por su lema: ni un paso atrás. "
   "Quien se retirase sin permiso sería considerado un traidor. Detrás de las tropas se colocaron unidades con orden de disparar contra los que huyeran.", T,
   bg='orden227',
   html='<div class="ov center"><div class="date in" data-cue="el 28 de julio">28 de julio de 1942 · Orden n.º 227</div>'
        '<div class="h1 red in tw" data-cue="ni un paso atras">«¡Ni un paso atrás!»</div><div class="h3 in" data-cue="disparar contra" style="margin-top:40px">Disparar contra los que huyan</div></div>')

# ======================= 23 DE AGOSTO =======================
sc("El 23 de agosto de 1942, los carros alemanes llegaron al Volga, al norte de la ciudad. Ese mismo día, la aviación alemana lanzó sobre Stalingrado el mayor bombardeo que había sufrido nunca el frente del este.", T,
   bg='bombardeo',
   html='<div class="ov left"><div class="date in" data-t="0.2">23 de agosto de 1942</div><div class="h2 in tw" data-cue="llegaron al volga">Los alemanes, en el Volga</div>'
        '<div class="h2 red in" data-cue="el mayor bombardeo" style="margin-top:20px">El gran bombardeo</div></div>', shade=True)
sc("En una sola jornada, unas 1.600 salidas de bombarderos y cerca de 1.000 toneladas de bombas. Ardieron los barrios de casas de madera y los depósitos de petróleo de la orilla, "
   "y el río mismo parecía en llamas. Murieron miles de civiles: las estimaciones soviéticas hablaron de decenas de miles, pero la cifra exacta nunca se ha podido establecer.", T,
   bg='bombardeo',
   html='<div class="ov center"><div class="row" style="gap:120px"><div><div class="big in" data-cue="unas 1.600">1.600</div><div class="h3 in" data-cue="unas 1.600">salidas</div></div>'
        '<div><div class="big in" data-cue="cerca de 1.000 toneladas">≈ 1.000 t</div><div class="h3 in" data-cue="cerca de 1.000 toneladas">de bombas</div></div></div>'
        '<div class="h3 red in" data-cue="murieron miles de civiles" style="margin-top:50px">Miles de civiles muertos</div></div>')
sc("Muchos vecinos no habían sido evacuados. Las mujeres cavaban trincheras y los obreros seguían en las fábricas, algunos montando carros de combate que salían de la cadena directamente al frente.", I,
   bg='civiles',
   html='<div class="ov right"><div class="h2 in tw" data-cue="muchos vecinos">Los vecinos</div><div class="h3 in" data-cue="cavaban trincheras">Trincheras</div>'
        '<div class="h3 in" data-cue="directamente al frente">De la fábrica al frente</div></div>')
sc("Pero el bombardeo tuvo un efecto que los alemanes no esperaban. Convirtió la ciudad en un laberinto de escombros, sótanos y paredes rotas. "
   "Allí los carros de combate no podían maniobrar, y cada montaña de ladrillos era un escondite perfecto para un tirador.", I,
   bg='stalingrado_ruinas',
   html='<div class="ov center"><div class="h2 in tw" data-cue="un laberinto">Un laberinto de escombros</div>'
        '<div class="h3 amber in" data-cue="un escondite perfecto" style="margin-top:40px">Cada ruina, un escondite</div></div>')

# ======================= CHUIKOV =======================
sc("A mediados de septiembre los alemanes entraron en la ciudad. Para defenderla, el mando soviético eligió a un general duro y testarudo: Vasili Chuikov, al frente del 62.º Ejército. "
   "Su promesa fue tajante: defenderemos la ciudad o moriremos en ella.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-t="0.2">Septiembre de 1942</div><div class="h1 in" data-cue="vasili chuikov">Vasili<br>Chuikov</div>'
        '<div class="h3 in" data-cue="62.o ejercito">62.º Ejército</div><div class="h3 red in" data-cue="o moriremos en ella" style="margin-top:30px">«La defenderemos o moriremos en ella»</div></div>')
sc("Chuikov se dio cuenta de algo. La gran ventaja alemana era la aviación y la artillería. Así que ordenó a sus hombres pegarse al enemigo, combatir tan cerca de los alemanes, a veces a unos pocos metros, "
   "que sus aviones no pudieran bombardear sin matar a sus propios soldados.", I,
   bg='combate_calle',
   html='<div class="ov center"><div class="h3 dim in" data-cue="la gran ventaja alemana">Aviación · artillería</div>'
        '<div class="h1 in tw" data-cue="pegarse al enemigo" style="margin-top:30px">«Abrazar»<br>al enemigo</div><div class="h3 in" data-cue="unos pocos metros" style="margin-top:30px">A pocos metros</div></div>')
sc("Los refuerzos llegaban de noche, cruzando el Volga en barcazas y botes bajo el fuego alemán. Muchos morían antes de pisar la orilla. Los que llegaban subían directamente a las ruinas. "
   "A los recién llegados, se decía, les quedaba de vida un día o dos.", T,
   bg='volga',
   html='<div class="ov left"><div class="h2 in tw" data-cue="cruzando el volga">Cruzar el Volga</div><div class="h3 in" data-cue="de noche">De noche · bajo el fuego</div>'
        '<div class="h3 red in" data-cue="un dia o dos" style="margin-top:30px">Esperanza de vida: un día o dos</div></div>', shade=True)

# ======================= LA GUERRA DE LAS RATAS =======================
sc("Y empezó la guerra de las ratas. Se combatía calle por calle, casa por casa, habitación por habitación. Con granadas, con cuchillos, con palas. "
   "Una estación de tren cambió de manos varias veces en pocos días. Una sola calle podía costar semanas.", T,
   bg='combate_calle',
   html='<div class="ov center"><div class="h1 red in tw" data-t="0.2">Rattenkrieg</div><div class="h3 in" data-cue="calle por calle">Calle · casa · habitación</div>'
        '<div class="h3 in" data-cue="con granadas" style="margin-top:20px">Granadas · cuchillos · palas</div></div>')
sc("En medio de la ciudad había una colina, el Mamáyev Kurgan, una antigua tumba de la estepa. Desde arriba se dominaba todo el río. "
   "Durante meses cambió de manos una y otra vez. Cuando acabó la batalla, la tierra estaba tan llena de metralla que, según se cuenta, en la primavera siguiente apenas creció la hierba.", I,
   bg='mamayev',
   html='<div class="ov left"><div class="h2 in tw" data-cue="mamayev kurgan">Mamáyev Kurgan</div><div class="h3 in" data-cue="se dominaba todo el rio">La colina que domina el Volga</div>'
        '<div class="h3 amber in" data-cue="apenas crecio la hierba" style="margin-top:30px">Tierra hecha de metralla</div></div>', shade=True)
sc("En una plaza del centro, un pequeño grupo de soldados soviéticos tomó un edificio de cuatro plantas a finales de septiembre. Lo mandaba un sargento, Yákov Pávlov. "
   "Lo convirtieron en una fortaleza: minaron los accesos, abrieron agujeros en las paredes y aguantaron allí casi dos meses.", I,
   side='right',
   html='<div class="ov left"><div class="h3 dim in" data-t="0.2">Septiembre – noviembre de 1942</div><div class="h1 in tw" data-cue="yakov pavlov">La casa<br>de Pávlov</div>'
        '<div class="h3 in" data-cue="casi dos meses" style="margin-top:30px">≈ 2 meses resistiendo</div></div>')
sc("Los alemanes la atacaban cada día y no lograron tomarla. En el mapa de Chuikov, según la leyenda, figuraba como si fuera una fortaleza entera. "
   "Hoy el edificio sigue en pie en Volgogrado, el nombre actual de la ciudad.", M,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="no lograron tomarla">Nunca cayó</div><div class="h3 dim in" data-cue="hoy el edificio">Hoy sigue en pie · Volgogrado</div></div>')
sc("En las ruinas, el arma más temida era el francotirador. Los soviéticos convirtieron a algunos en héroes nacionales, como Vasili Záitsev, un cazador de los Urales "
   "al que la propaganda atribuyó más de 200 enemigos abatidos. Nadie podía asomar la cabeza sin arriesgar la vida.", T,
   bg='francotirador',
   html='<div class="ov right"><div class="h2 in tw" data-cue="el francotirador">Francotiradores</div><div class="h3 in" data-cue="vasili zaitsev">Vasili Záitsev</div>'
        '<div class="h3 amber in" data-cue="mas de 200" style="margin-top:20px">+200, según la propaganda</div></div>', shade=True)
sc("En el norte, la lucha se metió dentro de las fábricas. La de tractores, la de cañones Barricadas, la acería Octubre Rojo. Se combatía entre las máquinas, en los talleres, "
   "por una nave industrial durante días. Hubo semanas en que los soviéticos solo conservaban una franja de unos cientos de metros junto al río.", T,
   bg='fabrica',
   html='<div class="ov left"><div class="h2 in tw" data-cue="dentro de las fabricas">Las fábricas</div><div class="h3 in" data-cue="la de tractores">Tractores · Barricadas · Octubre Rojo</div>'
        '<div class="h3 red in" data-cue="unos cientos de metros" style="margin-top:30px">A unos cientos de metros del Volga</div></div>', shade=True)
sc("Y en medio de todo, los civiles. Miles de familias vivían en sótanos y agujeros bajo los escombros, sin agua ni comida, entre los dos ejércitos. "
   "Los niños se jugaban la vida para conseguir un cubo de agua del río.", M,
   bg='civiles',
   html='<div class="ov center"><div class="h2 in tw" data-cue="los civiles">Los civiles</div><div class="h3 in" data-cue="vivian en sotanos">Sótanos · sin agua · sin comida</div>'
        '<div class="h3 amber in" data-cue="un cubo de agua" style="margin-top:30px">Un cubo de agua del Volga</div></div>')
sc("A comienzos de noviembre, los alemanes controlaban casi toda la ciudad. El 8 de noviembre, en Múnich, Hitler presumió ante sus veteranos de que Stalingrado estaba prácticamente tomado. "
   "Solo quedaban, dijo, unos pocos rincones. No sabía lo que se le venía encima.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 8 de noviembre">8 de noviembre de 1942 · Múnich</div><div class="h2 in tw" data-cue="practicamente tomado">«Prácticamente tomada»</div>'
        '<div class="h3 red in" data-cue="lo que se le venia encima" style="margin-top:30px">No sabía lo que venía</div></div>')

# ======================= URANO =======================
sc("Mientras el Sexto Ejército se desangraba dentro de la ciudad, dos generales soviéticos, Gueorgui Zhúkov y Aleksandr Vasilevski, preparaban en secreto una trampa gigantesca. "
   "Se llamaba Operación Urano.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="georgui zhukov">Gueorgui Zhúkov</div><div class="h3 in" data-cue="aleksandr vasilevski">Aleksandr Vasilevski</div>'
        '<div class="h1 red in tw" data-cue="operacion urano" style="margin-top:30px">Operación<br>Urano</div></div>')
sc("La idea era no atacar donde estaban los alemanes, sino a los lados. Los flancos del Sexto Ejército los cubrían tropas rumanas, peor armadas y extendidas a lo largo de cientos de kilómetros. "
   "Durante semanas, el Ejército Rojo reunió en silencio cientos de miles de soldados y miles de carros.", I,
   bg='mapa_cerco',
   html='<div class="ov center"><div class="h3 dim in" data-cue="sino a los lados">Atacar los flancos</div><div class="h2 in tw" data-cue="tropas rumanas">Tropas rumanas</div>'
        '<div class="h3 in" data-cue="en silencio" style="margin-top:30px">Preparado en secreto</div></div>')
sc("El 19 de noviembre de 1942, con niebla y nieve, la artillería soviética abrió fuego al noroeste de la ciudad. Al día siguiente atacaron también por el sur. "
   "Las líneas rumanas se hundieron en pocas horas.", T,
   bg='uranus',
   html='<div class="ov left"><div class="date in" data-cue="el 19 de noviembre">19 de noviembre de 1942</div><div class="h2 in tw" data-cue="abrio fuego">Ataque por el norte</div>'
        '<div class="h2 in" data-cue="por el sur">… y por el sur</div></div>', shade=True)
sc("El 23 de noviembre, las dos pinzas se encontraron en Kalach, a orillas del Don. Dentro del cerco quedaron atrapados entre 250.000 y 300.000 soldados alemanes, rumanos y de otros países aliados. "
   "En cuatro días, los cazadores se habían convertido en presa.", T,
   bg='mapa_cerco',
   html='<div class="ov center"><div class="date in" data-cue="el 23 de noviembre">23 de noviembre · Kalach</div><div class="h1 in tw" data-cue="dentro del cerco">El cerco</div>'
        '<div class="big red in" data-cue="entre 250.000" style="margin-top:20px">250.000 – 300.000</div><div class="h3 in" data-cue="se habian convertido en presa">atrapados</div></div>')

# ======================= LA FORTALEZA =======================
sc("Paulus pidió permiso para romper el cerco y escapar hacia el oeste mientras aún tenía fuerzas. Hitler se negó. El Sexto Ejército debía quedarse donde estaba. "
   "Stalingrado sería una fortaleza.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="pidio permiso">Paulus: romper el cerco</div><div class="h2 red in tw" data-cue="hitler se nego">Hitler: «No»</div>'
        '<div class="h3 in" data-cue="una fortaleza" style="margin-top:30px">«Fortaleza Stalingrado»</div></div>')
sc("¿Y cómo se alimenta a un ejército encerrado? Por el aire. Hermann Göring, el jefe de la aviación, aseguró que la Luftwaffe podía abastecerlo. "
   "Para sobrevivir, el ejército necesitaba como mínimo unas 300 toneladas de suministros al día.", I,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="hermann goring">Göring</div><div class="h3 in" data-cue="podia abastecerlo">«La Luftwaffe puede hacerlo»</div>'
        '<div class="big amber in" data-cue="unas 300 toneladas" style="margin-top:30px">300 t / día</div><div class="h3 in" data-cue="unas 300 toneladas">mínimo necesario</div></div>')
sc("No llegó ni de lejos. Con la nieve, la niebla y los cazas soviéticos, el puente aéreo entregó de media poco más de 100 toneladas diarias. "
   "Cientos de aviones de transporte fueron derribados o destruidos. Y cada día que pasaba, el cerco se hacía más pequeño.", T,
   bg='ju52',
   html='<div class="ov center"><div class="row" style="gap:120px"><div><div class="big in" data-cue="como minimo" style="opacity:.6">300 t</div><div class="h3">necesarias</div></div>'
        '<div><div class="big red in" data-cue="poco mas de 100">≈ 117 t</div><div class="h3 in" data-cue="poco mas de 100">entregadas de media</div></div></div>'
        '<div class="h3 in" data-cue="cientos de aviones" style="margin-top:50px">Cientos de aviones perdidos</div></div>')
sc("Dentro empezó el hambre. Se comieron los caballos. Luego se redujeron las raciones a un trozo de pan al día. "
   "Las temperaturas bajaban a treinta grados bajo cero, y los soldados, muchos sin ropa de invierno, se refugiaban en agujeros cavados en la tierra helada.", M,
   bg='nieve',
   html='<div class="ov center"><div class="h2 in tw" data-cue="empezo el hambre">El hambre</div><div class="h3 in" data-cue="los caballos">Se comen los caballos</div>'
        '<div class="big in" data-cue="treinta grados" style="margin-top:30px">−30 °C</div></div>')

# ======================= TORMENTA DE INVIERNO =======================
sc("Hubo un intento de rescate. El mariscal Erich von Manstein, uno de los generales más brillantes de Hitler, lanzó el 12 de diciembre la Operación Tormenta de Invierno, "
   "un ataque desde el suroeste para abrir un pasillo hasta la ciudad.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 12 de diciembre">12 de diciembre de 1942</div><div class="h1 in" data-cue="erich von manstein">Manstein</div>'
        '<div class="h2 in tw" data-cue="tormenta de invierno">«Tormenta de Invierno»</div></div>')
sc("Sus carros llegaron a unos 48 kilómetros del cerco. Desde dentro se veían, de noche, los destellos de sus cañones. Pero Paulus no salió a su encuentro: "
   "no tenía combustible suficiente, y Hitler seguía sin dar la orden. Una nueva ofensiva soviética obligó a Manstein a retirarse. La última oportunidad se había perdido.", M,
   bg='tormenta',
   html='<div class="ov center"><div class="big amber in" data-cue="unos 48 kilometros">48 km</div><div class="h3 in" data-cue="unos 48 kilometros">del cerco</div>'
        '<div class="h3 red in" data-cue="la ultima oportunidad" style="margin-top:40px">La última oportunidad</div></div>')
sc("Aquella Navidad, un médico del Sexto Ejército, Kurt Reuber, dibujó con carboncillo, en el reverso de un mapa soviético, una Virgen abrazando a su hijo. "
   "Escribió alrededor tres palabras: luz, vida, amor. Hoy se conoce como la Virgen de Stalingrado.", M,
   bg='nieve',
   html='<div class="ov center"><div class="date in" data-t="0.2">Navidad de 1942</div><div class="h2 in tw" data-cue="kurt reuber">La Virgen de Stalingrado</div>'
        '<div class="q in" data-cue="luz, vida, amor" style="margin-top:30px">«Luz · vida · amor»</div></div>')
sc("Los soldados escribían a casa sabiendo que podía ser la última carta. Muchas lo fueron. En las últimas semanas salieron de la ciudad los últimos aviones, cargados de heridos y de sacas de correo.", M,
   bg='nieve',
   html='<div class="ov center"><div class="h2 in tw" data-cue="escribian a casa">Las últimas cartas</div></div>')

# ======================= EL FINAL =======================
sc("El 8 de enero de 1943, los soviéticos ofrecieron a Paulus una rendición honrosa: comida, atención a los heridos y el regreso a casa al terminar la guerra. Paulus la rechazó. "
   "Dos días después empezó el ataque final.", T,
   bg='ultimatum',
   html='<div class="ov left"><div class="date in" data-cue="el 8 de enero">8 de enero de 1943</div><div class="h2 in tw" data-cue="una rendicion">Oferta de rendición</div>'
        '<div class="h2 red in" data-cue="paulus la rechazo">Rechazada</div></div>', shade=True)
sc("El cerco se fue partiendo en pedazos. Cayó el aeródromo principal y, con él, los últimos vuelos. Decenas de miles de heridos se amontonaban sin medicinas en sótanos y ruinas. "
   "Los soldados, agotados y con los pies congelados, apenas podían ya sostener un fusil.", M,
   bg='nieve',
   html='<div class="ov center"><div class="h3 in" data-cue="cayo el aerodromo">Cae el aeródromo</div><div class="h2 in tw" data-cue="decenas de miles de heridos">Heridos sin medicinas</div></div>')
sc("El 30 de enero, Hitler ascendió a Paulus a mariscal de campo. No era un premio. Era un mensaje. Ningún mariscal alemán se había rendido nunca. "
   "Hitler esperaba que Paulus luchara hasta el final o se quitara la vida.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 30 de enero">30 de enero de 1943</div><div class="h2 in tw" data-cue="mariscal de campo">Mariscal de campo</div>'
        '<div class="h3 red in" data-cue="ningun mariscal aleman" style="margin-top:30px">«Ningún mariscal alemán se ha rendido»</div></div>')
sc("Paulus no hizo ninguna de las dos cosas. Al día siguiente, el 31 de enero, se rindió en el sótano de unos grandes almacenes del centro de la ciudad. "
   "El 2 de febrero se rindieron los últimos soldados, en las fábricas del norte. La batalla de Stalingrado había terminado.", M,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 31 de enero">31 de enero de 1943</div><div class="h2 in tw" data-cue="se rindio">Paulus se rinde</div>'
        '<div class="date in" data-cue="el 2 de febrero" style="margin-top:30px">2 de febrero</div><div class="h3 in" data-cue="habia terminado">Fin de la batalla</div></div>')

# ======================= LOS PRISIONEROS =======================
sc("Unos 91.000 soldados alemanes y aliados salieron de las ruinas como prisioneros. Muchos estaban enfermos, heridos o tan débiles que no podían andar. "
   "Los llevaron a pie, por la nieve, hacia campos improvisados.", M,
   bg='prisioneros_alemanes',
   html='<div class="ov center"><div class="big in" data-cue="unos 91.000">91.000</div><div class="h3 in" data-cue="unos 91.000">prisioneros</div></div>')
sc("El tifus, el hambre y el frío hicieron el resto. La gran mayoría murió en los meses siguientes. Solo unos 5.000 o 6.000 volvieron a Alemania. "
   "Los últimos regresaron en 1955, doce años después de la rendición.", M,
   bg='prisioneros_alemanes',
   html='<div class="ov center"><div class="row" style="gap:120px"><div><div class="big in" data-t="0.2" style="opacity:.6">91.000</div><div class="h3">prisioneros</div></div>'
        '<div><div class="big red in" data-cue="unos 5.000">≈ 5.000–6.000</div><div class="h3 in" data-cue="volvieron a alemania">volvieron a casa</div></div></div>'
        '<div class="date in" data-cue="en 1955" style="margin-top:50px">Los últimos, en 1955</div></div>')

# ======================= LAS CIFRAS =======================
sc("Nadie sabe con exactitud cuántas personas murieron en Stalingrado. Las estimaciones más citadas hablan de cerca de dos millones de bajas entre los dos bandos, sumando muertos, heridos y prisioneros. "
   "Solo el Ejército Rojo perdió en torno a un millón de hombres.", M,
   bg='stalingrado_vista',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">Bajas totales (estimación)</div><div class="big red in" data-cue="cerca de dos millones">≈ 2.000.000</div>'
        '<div class="h3 in" data-cue="en torno a un millon" style="margin-top:30px">Ejército Rojo: ≈ 1 millón</div></div>')
sc("Además están los civiles: decenas de miles de muertos, aunque nunca se contaron. Cuando terminó la batalla, de una ciudad que había tenido cientos de miles de habitantes "
   "solo quedaban unos pocos miles de personas viviendo entre las ruinas.", M,
   bg='civiles',
   html='<div class="ov center"><div class="h2 in tw" data-cue="los civiles">Los civiles</div><div class="h3 in" data-cue="nunca se contaron">Nunca se contaron</div>'
        '<div class="h3 amber in" data-cue="unos pocos miles" style="margin-top:30px">Unos pocos miles entre las ruinas</div></div>')

# ======================= EN ALEMANIA =======================
sc("En Alemania no se pudo ocultar. El régimen decretó tres días de luto nacional: se cerraron teatros y cines, y la radio solo emitía música solemne. "
   "Por primera vez, muchos alemanes empezaron a pensar que la guerra se podía perder.", M,
   bg='luto',
   html='<div class="ov center"><div class="h2 in tw" data-cue="tres dias de luto">Tres días de luto</div><div class="h3 in" data-cue="se cerraron teatros">Teatros y cines cerrados</div>'
        '<div class="h3 red in" data-cue="se podia perder" style="margin-top:30px">«La guerra se puede perder»</div></div>')
sc("El 18 de febrero, Joseph Goebbels respondió con un discurso en el Palacio de los Deportes de Berlín, ante miles de seguidores escogidos. Les preguntó a gritos si querían la guerra total. "
   "La sala respondió que sí. Fue la primera vez que el régimen admitió en público que Alemania estaba en peligro.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 18 de febrero">18 de febrero de 1943 · Berlín</div><div class="h1 in" data-cue="joseph goebbels">Goebbels</div>'
        '<div class="h2 red in tw" data-cue="la guerra total" style="margin-top:30px">«¿Queréis la guerra total?»</div></div>')

# ======================= POR QUÉ CAMBIÓ LA GUERRA =======================
sc("¿Por qué Stalingrado fue el punto de inflexión? Primero, por lo que se perdió: un ejército entero, el más fuerte de Alemania, con sus carros, sus cañones y sus oficiales. "
   "Una pérdida que nunca pudo reponerse.", I,
   bg='stalingrado_vista',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">¿Por qué fue el punto de inflexión?</div><div class="h2 in tw" data-cue="un ejercito entero">1 · Un ejército entero perdido</div></div>')
sc("Segundo, por lo que se ganó. El Ejército Rojo demostró que podía planear y ejecutar una gran operación moderna y derrotar a la Wehrmacht en campo abierto. "
   "Y tercero, por la moral: el mito de la invencibilidad alemana se rompió en todo el mundo.", I,
   bg='stalingrado_vista',
   html='<div class="ov center"><div class="h2 in" data-cue="por lo que se gano">2 · El Ejército Rojo aprende a vencer</div>'
        '<div class="h2 in tw" data-cue="por la moral" style="margin-top:30px">3 · Se rompe el mito</div></div>')
sc("A partir de entonces, Alemania ya no volvería a lanzar una gran ofensiva que cambiara el mapa del este. En julio de 1943 lo intentó una última vez en Kursk, y fracasó. "
   "Desde Stalingrado, el camino del Ejército Rojo apuntaba hacia el oeste. Hacia Berlín.", T,
   bg='avance_sovietico',
   html=timeline([('Feb. 1943', 'Stalingrado', 'desde stalingrado'), ('Jul. 1943', 'Kursk', 'en kursk'), ('Mayo 1945', 'Berlín', 'hacia berlin')]))

# ======================= DESPUÉS =======================
sc("¿Y Paulus? En el cautiverio cambió de bando. Habló por la radio soviética contra Hitler y, en 1946, apareció como testigo de la acusación soviética en los juicios de Núremberg. "
   "Pasó años como prisionero en la Unión Soviética. Lo liberaron en 1953 y murió en Dresde, en la Alemania del Este, en 1957.", M,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-t="0.2">Paulus</div><div class="h3 in" data-cue="en 1946">1946 · testigo en Núremberg</div>'
        '<div class="h3 in" data-cue="lo liberaron en 1953">1953 · liberado</div><div class="h3 dim in" data-cue="murio en dresde">1957 · muere en Dresde</div></div>')
sc("La ciudad dejó de llamarse Stalingrado en 1961, cuando la Unión Soviética quiso borrar el nombre del dictador. Hoy se llama Volgogrado. "
   "Junto al río se conservan, sin reparar, las ruinas de un molino, tal como quedaron en 1943.", M,
   bg='molino',
   html='<div class="ov center"><div class="h3 dim in" data-cue="en 1961">1961</div><div class="h1 in tw" data-cue="volgogrado">Volgogrado</div>'
        '<div class="h3 in" data-cue="las ruinas de un molino" style="margin-top:30px">El molino, como quedó en 1943</div></div>')
sc("Y sobre el Mamáyev Kurgan, la colina por la que tantos murieron, se levanta desde 1967 una estatua gigantesca: una mujer con una espada que llama a defender la patria. "
   "Bajo ella están enterrados miles de los soldados que cayeron en la batalla.", M,
   bg='madre_patria',
   html='<div class="ov center"><div class="h2 in tw" data-cue="una estatua gigantesca">«La Madre Patria llama»</div><div class="date in" data-cue="desde 1967">Mamáyev Kurgan · 1967</div></div>')

# ======================= CIERRE =======================
sc("Hitler quiso Stalingrado por su nombre. Stalin no podía perderla por el mismo motivo. Y entre los dos orgullos quedaron atrapados cientos de miles de soldados y civiles que no habían elegido estar allí.", M,
   bg='stalingrado_ruinas',
   html='<div class="ov center"><div class="h3 in" data-cue="hitler quiso">Hitler: tomarla</div><div class="h3 in" data-cue="stalin no podia">Stalin: no perderla</div>'
        '<div class="h2 red in tw" data-cue="quedaron atrapados" style="margin-top:30px">En medio, las personas</div></div>')
sc("Stalingrado demostró que una guerra no la gana el que más avanza, sino el que mejor resiste. Y que cuando un líder confunde su orgullo con una estrategia, son otros los que pagan la cuenta.", M,
   bg='stalingrado_vista',
   html='<div class="ov center"><div class="q in" data-cue="cuando un lider">Cuando un líder confunde su orgullo<br>con una estrategia,<br>son otros los que pagan la cuenta.</div></div>')
sc("En el próximo capítulo viajamos al otro lado del mundo, a un domingo por la mañana de diciembre de 1941: Pearl Harbor, el ataque que Estados Unidos no vio venir. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿crees que Paulus debió desobedecer a Hitler y romper el cerco?", M,
   bg='stalingrado_vista',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Pearl Harbor</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Britannica, EBSCO, World History Encyclopedia, Deutsches Historisches Museum, German History in Documents (GHI). '
        'Imágenes: Bundesarchiv, RIA Novosti, «Why We Fight» y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Stalingrado', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/stalingrado_ruinas.jpg', 'fy': 0.5, 'l1': 'Casa<br>por casa', 'l2': '1942'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
