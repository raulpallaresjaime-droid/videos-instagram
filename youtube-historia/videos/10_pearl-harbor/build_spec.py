# Genera spec.json del episodio 10 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'arizona'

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
sc("Domingo 7 de diciembre de 1941, siete y dos minutos de la mañana. En una estación de radar del norte de la isla de Oahu, en Hawái, dos soldados ven en la pantalla algo enorme: "
   "un grupo de aviones que se acerca desde el norte. Avisan. Y un oficial les dice que no se preocupen.", T,
   bg='radar', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">7 de diciembre de 1941 · Oahu</div><div class="big in" data-t="0.3" style="font-size:200px">7:02</div>'
        '<div class="h2 red in tw" data-cue="que no se preocupen" style="margin-top:20px">«No se preocupen»</div></div>')
sc("Cincuenta minutos después, más de 350 aviones japoneses caían sobre la flota de Estados Unidos en Pearl Harbor. Esta es la historia del ataque que Estados Unidos no vio venir. "
   "Y de cómo, en dos horas, la guerra se volvió de verdad mundial.", M,
   bg='arizona', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 10</div>'
        '<div class="h1 in" data-cue="pearl harbor">Pearl Harbor</div>'
        '<div class="date in" data-cue="de verdad mundial" style="margin-top:30px">La guerra se vuelve mundial</div></div>')

# ======================= EL JAPÓN IMPERIAL =======================
sc("Para entender Pearl Harbor hay que irse lejos de Europa. En los años treinta, Japón era un imperio gobernado cada vez más por sus militares, convencidos de que su país debía dominar Asia. "
   "Pero Japón era una isla pobre en recursos: no tenía petróleo, ni hierro, ni caucho suficientes.", I,
   bg='japon',
   html='<div class="ov left"><div class="h3 dim in" data-t="0.2">Años treinta</div><div class="h2 in tw" data-cue="un imperio">El Imperio de Japón</div>'
        '<div class="h3 red in" data-cue="no tenia petroleo" style="margin-top:30px">Sin petróleo · sin hierro · sin caucho</div></div>', shade=True)
sc("En 1931 ocupó Manchuria, en el norte de China. Y en 1937 empezó una guerra abierta contra toda China. Ese mismo año, en la ciudad de Nankín, "
   "sus tropas masacraron a decenas de miles de civiles y prisioneros; según algunas estimaciones, a muchos más. Para muchos asiáticos, la Segunda Guerra Mundial no empezó en 1939, sino en 1937.", T,
   bg='china',
   html=timeline([('1931', 'Manchuria', 'en 1931'), ('1937', 'Guerra contra China', 'en 1937'), ('1937', 'Masacre de Nankín', 'nankin')]))
sc("En septiembre de 1940, Japón firmó con Alemania e Italia el Pacto Tripartito. Los tres se prometían ayuda si alguno era atacado por una potencia que todavía no estuviera en guerra. "
   "Todos sabían cuál era esa potencia: Estados Unidos.", I,
   bg='tripartito',
   html='<div class="ov center"><div class="date in" data-cue="en septiembre de 1940">27 de septiembre de 1940</div><div class="h1 in tw" data-cue="pacto tripartito">Pacto Tripartito</div>'
        '<div class="h3 in" data-cue="alemania e italia" style="margin-top:20px">Japón · Alemania · Italia</div><div class="h3 red in" data-cue="estados unidos" style="margin-top:20px">El objetivo: Estados Unidos</div></div>')

# ======================= EL PETRÓLEO =======================
sc("En el verano de 1941, Japón ocupó el sur de la Indochina francesa. Estados Unidos respondió con lo que más le dolía: congeló los bienes japoneses y, el 1 de agosto, prohibió venderle petróleo. "
   "Gran Bretaña y los Países Bajos hicieron lo mismo.", T,
   bg='indochina',
   html='<div class="ov left"><div class="date in" data-cue="el 1 de agosto">1 de agosto de 1941</div><div class="h1 red in tw" data-cue="prohibio venderle petroleo">Embargo<br>de petróleo</div></div>', shade=True)
sc("Japón compraba a Estados Unidos la mayor parte de su petróleo. Sin él, su flota y su ejército se quedarían parados en cuestión de meses. "
   "Los dirigentes japoneses sintieron que tenían dos opciones: retirarse de China, o apoderarse por la fuerza del petróleo del sudeste asiático.", I,
   bg='japon',
   html='<div class="ov center"><div class="h3 dim in" data-cue="sin el">Sin petróleo, la flota se para en meses</div>'
        '<div class="row" style="gap:120px;margin-top:40px"><div class="h2 in" data-cue="retirarse de china">Retirarse<br>de China</div>'
        '<div class="h2 red in" data-cue="por la fuerza">Tomarlo<br>por la fuerza</div></div></div>')
sc("Pero en el camino hacia ese petróleo estaban las Filipinas, entonces bajo control de Estados Unidos, y la gran flota estadounidense del Pacífico, con base en Pearl Harbor. "
   "Para el Gobierno japonés, había que dejarla fuera de combate antes de empezar.", I,
   bg='pearl_1941',
   html='<div class="ov left"><div class="h3 in" data-cue="las filipinas">Filipinas</div><div class="h2 in tw" data-cue="la gran flota">La Flota del Pacífico</div>'
        '<div class="h3 amber in" data-cue="con base en pearl harbor">Base: Pearl Harbor (Hawái)</div></div>', shade=True)

# ======================= YAMAMOTO =======================
sc("El plan fue obra del almirante Isoroku Yamamoto, jefe de la flota combinada japonesa. Era un hombre que conocía bien Estados Unidos: había estudiado en Harvard y había sido agregado naval en Washington.", I,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="isoroku yamamoto">Isoroku<br>Yamamoto</div><div class="h3 in" data-cue="harvard" style="margin-top:30px">Estudió en Harvard</div>'
        '<div class="h3 in" data-cue="washington">Agregado naval en Washington</div></div>')
sc("Precisamente por eso sabía que Japón no podía ganar una guerra larga contra una potencia industrial tan enorme. Su apuesta era un golpe tan devastador al principio "
   "que Estados Unidos tardara años en recuperarse. O que, desmoralizado, aceptara negociar.", T,
   side='right',
   html='<div class="ov left"><div class="h3 dim in" data-cue="una guerra larga">Una guerra larga: imposible</div><div class="h2 red in tw" data-cue="un golpe tan devastador">Un golpe devastador</div>'
        '<div class="h3 in" data-cue="aceptara negociar" style="margin-top:30px">… y que negocien</div></div>')
sc("Un año antes, en noviembre de 1940, los británicos habían demostrado que era posible: con unos pocos aviones lanzados desde un portaaviones hundieron o dañaron varios acorazados italianos "
   "en el puerto de Tarento. Los japoneses lo estudiaron con mucha atención.", I,
   bg='portaaviones',
   html='<div class="ov center"><div class="date in" data-cue="en noviembre de 1940">Noviembre de 1940</div><div class="h2 in tw" data-cue="tarento">Tarento</div>'
        '<div class="h3 in" data-cue="desde un portaaviones" style="margin-top:20px">Aviones contra barcos en puerto</div></div>')
sc("Durante meses, los pilotos japoneses entrenaron ataques con torpedos en bahías poco profundas, parecidas a Pearl Harbor. Modificaron los torpedos con aletas de madera para que no se clavaran en el fondo. "
   "Y un espía en Honolulu informaba de los barcos que entraban y salían del puerto.", I,
   bg='aviones_japoneses',
   html='<div class="ov left"><div class="h3 in" data-cue="entrenaron">Entrenamiento en bahías poco profundas</div><div class="h3 in" data-cue="aletas de madera">Torpedos con aletas de madera</div>'
        '<div class="h3 amber in" data-cue="un espia en honolulu">Un espía en Honolulu</div></div>', shade=True)

# ======================= LA FLOTA SECRETA =======================
sc("El 26 de noviembre de 1941, una flota japonesa zarpó en secreto de una bahía helada de las islas Kuriles: seis portaaviones con más de 400 aviones, escoltados por acorazados, cruceros y submarinos. "
   "La mandaba el vicealmirante Chuichi Nagumo.", T,
   bg='flota',
   html='<div class="ov left"><div class="date in" data-cue="el 26 de noviembre">26 de noviembre de 1941</div><div class="h2 in tw" data-cue="seis portaaviones">6 portaaviones</div>'
        '<div class="h3 in" data-cue="mas de 400 aviones">+400 aviones</div><div class="h3 dim in" data-cue="chuichi nagumo" style="margin-top:20px">Vicealmirante Chuichi Nagumo</div></div>', shade=True)
sc("Navegó durante doce días por el norte del Pacífico, una ruta tormentosa y poco transitada, lejos de los barcos mercantes. Con silencio absoluto de radio. "
   "Si la descubrían, tenía orden de volver. Nadie la descubrió.", I,
   bg='flota',
   html='<div class="ov center"><div class="h2 in tw" data-cue="doce dias">12 días de navegación</div><div class="h3 in" data-cue="silencio absoluto de radio">Silencio absoluto de radio</div>'
        '<div class="h2 red in" data-cue="nadie la descubrio" style="margin-top:30px">Nadie la descubrió</div></div>')
sc("Mientras tanto, en Washington, los diplomáticos japoneses seguían negociando. Y aquí está una de las grandes paradojas de la historia: "
   "los estadounidenses habían descifrado el código diplomático japonés. Leían sus mensajes. Sabían que algo iba a pasar. Lo que no sabían era dónde.", I,
   bg='washington',
   html='<div class="ov left"><div class="h3 dim in" data-t="0.2">Washington</div><div class="h2 in tw" data-cue="habian descifrado">El código, descifrado</div>'
        '<div class="h3 in" data-cue="sabian que algo" style="margin-top:30px">Sabían que algo iba a pasar</div><div class="h2 red in" data-cue="donde">¿Dónde?</div></div>', shade=True)
sc("El 27 de noviembre, Washington envió a sus comandantes en el Pacífico un mensaje que empezaba con dos palabras: aviso de guerra. "
   "Pero casi todos esperaban el ataque en el sudeste asiático, en Filipinas o en Malasia. A miles de kilómetros de Hawái.", T,
   bg='washington',
   html='<div class="ov center"><div class="date in" data-cue="el 27 de noviembre">27 de noviembre de 1941</div><div class="h1 red in tw" data-cue="aviso de guerra">«Aviso de guerra»</div>'
        '<div class="h3 in" data-cue="filipinas o en malasia" style="margin-top:30px">Esperaban el ataque en Filipinas o Malasia</div></div>')
sc("En Hawái, el almirante Husband Kimmel, jefe de la flota, y el general Walter Short, jefe del ejército, temían sobre todo el sabotaje de los muchos residentes de origen japonés. "
   "Así que Short mandó agrupar los aviones en el centro de los aeródromos, ala con ala, para vigilarlos mejor. Eso los convirtió en un blanco perfecto.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="husband kimmel">Almirante Husband Kimmel</div><div class="h3 in" data-cue="walter short">General Walter Short</div>'
        '<div class="h2 in tw" data-cue="el sabotaje" style="margin-top:30px">Miedo al sabotaje</div><div class="h3 red in" data-cue="ala con ala">Aviones ala con ala</div></div>')

# ======================= LA MAÑANA DEL 7 =======================
sc("En la madrugada del 7 de diciembre, los portaaviones japoneses estaban a unos 370 kilómetros al norte de Oahu. A las seis de la mañana despegó la primera oleada: 183 aviones. "
   "La segunda despegaría poco más de una hora después.", T,
   bg='despegue',
   html='<div class="ov left"><div class="date in" data-cue="en la madrugada">7 de diciembre · 6:00</div><div class="h2 in tw" data-cue="la primera oleada">Primera oleada</div>'
        '<div class="big in" data-cue="183 aviones">183</div><div class="h3 in" data-cue="183 aviones">aviones</div></div>', shade=True)
sc("Antes de que llegaran pasaron dos cosas que podían haberlo cambiado todo. Poco después de las seis y media, un destructor estadounidense hundió un minisubmarino japonés a la entrada del puerto. "
   "El aviso llegó al mando, pero se tomó con calma: había habido falsas alarmas.", I,
   bg='destructor',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">Primera señal</div><div class="h2 in tw" data-cue="un minisubmarino">Un minisubmarino hundido</div>'
        '<div class="h3 in" data-cue="falsas alarmas" style="margin-top:30px">«Otra falsa alarma»</div></div>')
sc("La segunda fue el radar. A las siete y dos minutos, los soldados Joseph Lockard y George Elliott vieron en su pantalla la mayor mancha que habían visto nunca. Llamaron al centro de información. "
   "El teniente de guardia pensó que serían unos bombarderos B-17 que esperaban desde California. Y les dijo que lo olvidaran.", T,
   bg='radar',
   html='<div class="ov left"><div class="h3 dim in" data-cue="la segunda fue el radar">Segunda señal: el radar</div><div class="big in" data-cue="a las siete y dos minutos">7:02</div>'
        '<div class="h3 in" data-cue="joseph lockard">Lockard y Elliott</div><div class="h2 red in" data-cue="que lo olvidaran" style="margin-top:20px">«Olvídenlo»</div></div>', shade=True)
sc("En Pearl Harbor era una mañana tranquila de domingo. Muchos marineros tenían permiso o estaban desayunando. En los barcos se preparaban para izar la bandera a las ocho. "
   "Ocho acorazados estaban amarrados uno junto a otro en la llamada fila de los acorazados.", M,
   bg='pearl_1941',
   html='<div class="ov center"><div class="h2 in tw" data-cue="una manana tranquila">Una mañana de domingo</div>'
        '<div class="h3 in" data-cue="ocho acorazados" style="margin-top:30px">8 acorazados en fila</div></div>')

# ======================= EL ATAQUE =======================
sc("A las siete y cuarenta y nueve, el jefe de la formación, el comandante Mitsuo Fuchida, ordenó el ataque. Poco después envió a la flota un mensaje en clave: Tora, tora, tora. "
   "Significaba que habían logrado la sorpresa total.", T,
   bg='aviones_japoneses',
   html='<div class="ov left"><div class="h3 in" data-cue="mitsuo fuchida">Comandante Mitsuo Fuchida</div><div class="h1 red in tw" data-cue="tora, tora, tora">«Tora, tora, tora»</div>'
        '<div class="h3 in" data-cue="la sorpresa total" style="margin-top:20px">Sorpresa total</div></div>', shade=True)
sc("A las siete y cincuenta y cinco, las primeras bombas cayeron sobre los aeródromos. Los aviones, aparcados ala con ala, ardieron en fila sin llegar a despegar. "
   "A la vez, los aviones torpederos bajaron casi a ras del agua y se lanzaron contra la fila de los acorazados.", T,
   bg='aerodromo',
   html='<div class="ov center"><div class="big in" data-t="0.2">7:55</div><div class="h2 in tw" data-cue="los aerodromos">Los aeródromos</div>'
        '<div class="h2 red in" data-cue="la fila de los acorazados" style="margin-top:20px">La fila de los acorazados</div></div>')
sc("Por las radios de la base sonó un mensaje que se haría famoso: ataque aéreo en Pearl Harbor, esto no es un simulacro. "
   "Los marineros corrían a las ametralladoras en pijama. Muchos ni siquiera tenían las llaves de los pañoles de munición.", T,
   bg='ataque',
   html='<div class="ov center"><div class="q in" data-cue="ataque aereo en pearl harbor">«Ataque aéreo en Pearl Harbor.<br>Esto no es un simulacro.»</div></div>')
sc("El acorazado Oklahoma recibió varios torpedos y volcó en pocos minutos, con cientos de hombres atrapados dentro. "
   "Durante días, los equipos de rescate oyeron golpes contra el casco y abrieron agujeros en el acero para sacar a los que seguían vivos.", M,
   bg='oklahoma',
   html='<div class="ov left"><div class="h2 in tw" data-cue="el acorazado oklahoma">USS Oklahoma</div><div class="h3 in" data-cue="volco">Vuelca en minutos</div>'
        '<div class="h3 amber in" data-cue="oyeron golpes" style="margin-top:30px">Golpes contra el casco</div></div>', shade=True)

# ======================= EL ARIZONA =======================
sc("Hacia las ocho y diez, una bomba perforante atravesó la cubierta del acorazado Arizona y estalló junto a uno de sus depósitos de munición. La explosión levantó el barco del agua. "
   "En pocos segundos murieron 1.177 hombres de su tripulación.", T,
   bg='arizona',
   html='<div class="ov center"><div class="date in" data-t="0.2">≈ 8:10</div><div class="h1 in tw" data-cue="acorazado arizona">USS Arizona</div>'
        '<div class="big red in" data-cue="1.177 hombres" style="margin-top:20px">1.177</div><div class="h3 in" data-cue="1.177 hombres">muertos</div></div>')
sc("Casi la mitad de todos los muertos de Pearl Harbor murieron en ese único barco. Entre ellos había 37 parejas de hermanos. El Arizona sigue hoy en el fondo del puerto, "
   "y todavía, más de ochenta años después, de sus tanques salen pequeñas gotas de combustible a la superficie.", M,
   bg='arizona',
   html='<div class="ov center"><div class="h2 in tw" data-cue="casi la mitad">Casi la mitad de los muertos</div><div class="h3 in" data-cue="37 parejas de hermanos">37 parejas de hermanos</div>'
        '<div class="h3 amber in" data-cue="pequenas gotas" style="margin-top:30px">Todavía gotea combustible</div></div>')
sc("En el West Virginia, un cocinero llamado Doris Miller, a quien por ser negro la Marina solo dejaba servir comidas y lavar ropa, cargó con su capitán herido "
   "y después cogió una ametralladora que nunca le habían enseñado a usar. Fue el primer afroamericano condecorado con la Cruz de la Armada.", I,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="doris miller">Doris<br>Miller</div><div class="h3 in" data-cue="una ametralladora">Una ametralladora que nunca había usado</div>'
        '<div class="h3 amber in" data-cue="la cruz de la armada" style="margin-top:30px">Cruz de la Armada</div></div>')
sc("A las ocho y cuarenta llegó la segunda oleada, 167 aviones más. Para entonces el humo negro cubría el puerto y las defensas antiaéreas disparaban sin parar. "
   "Hacia las diez de la mañana, los últimos aviones japoneses volvieron a sus portaaviones. El ataque había durado menos de dos horas.", T,
   bg='humo',
   html='<div class="ov left"><div class="date in" data-cue="a las ocho y cuarenta">8:40</div><div class="h2 in tw" data-cue="la segunda oleada">Segunda oleada · 167</div>'
        '<div class="h3 in" data-cue="menos de dos horas" style="margin-top:30px">Menos de dos horas</div></div>', shade=True)

sc("Pearl Harbor no fue el único ataque de aquel día. En pocas horas, los japoneses atacaron también Malasia, Filipinas, Hong Kong, Guam y la isla de Wake. "
   "Era una ofensiva gigantesca, sincronizada a lo largo de miles de kilómetros del Pacífico.", T,
   bg='mapa',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">El mismo día</div><div class="h2 in tw" data-cue="malasia">Malasia · Filipinas · Hong Kong</div>'
        '<div class="h2 in" data-cue="guam">Guam · Wake</div><div class="h3 red in" data-cue="miles de kilometros" style="margin-top:30px">Miles de kilómetros de frente</div></div>')

# ======================= EL BALANCE =======================
sc("El balance era terrible. Murieron 2.403 estadounidenses, entre ellos 68 civiles, y más de mil resultaron heridos. "
   "Diecinueve barcos fueron hundidos o dañados, entre ellos los ocho acorazados. Y más de 300 aviones quedaron destruidos o dañados.", M,
   bg='humo',
   html='<div class="ov center"><div class="big red in" data-cue="murieron 2.403">2.403</div><div class="h3 in" data-cue="murieron 2.403">muertos</div>'
        '<div class="row" style="gap:100px;margin-top:40px"><div class="h3 in" data-cue="diecinueve barcos">19 barcos</div><div class="h3 in" data-cue="mas de 300 aviones">+300 aviones</div></div></div>')
sc("Japón perdió 29 aviones y cinco minisubmarinos, y menos de 130 hombres. Desde su punto de vista, fue un éxito rotundo. "
   "Pero no completo. Porque los objetivos más importantes no estaban en el puerto.", I,
   bg='flota',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">Pérdidas japonesas</div><div class="h2 in" data-cue="29 aviones">29 aviones · 5 minisubmarinos</div>'
        '<div class="h2 red in tw" data-cue="no estaban en el puerto" style="margin-top:40px">Faltaba lo más importante</div></div>')
sc("Los tres portaaviones de la flota del Pacífico estaban fuera aquel domingo: dos en el mar y uno en California. Y los japoneses no atacaron los enormes depósitos de combustible "
   "ni los talleres de reparación. Casi todos los acorazados hundidos se reflotaron, y seis volvieron a combatir.", I,
   bg='portaaviones',
   html='<div class="ov left"><div class="h2 in tw" data-cue="los tres portaaviones">Los portaaviones, fuera</div><div class="h3 in" data-cue="depositos de combustible">Combustible y talleres, intactos</div>'
        '<div class="h3 amber in" data-cue="seis volvieron a combatir" style="margin-top:30px">6 acorazados volvieron a combatir</div></div>', shade=True)

sc("Entre los 68 civiles muertos había niños. La mayoría no murió por las bombas japonesas, sino por los proyectiles de la propia artillería antiaérea estadounidense, "
   "que en la confusión cayeron sobre las calles de Honolulu y explotaron al tocar el suelo.", M,
   bg='honolulu',
   html='<div class="ov center"><div class="big in" data-cue="entre los 68">68</div><div class="h3 in" data-cue="entre los 68">civiles muertos</div>'
        '<div class="h3 amber in" data-cue="la propia artillería" style="margin-top:30px">Muchos, por proyectiles antiaéreos propios</div></div>')

# ======================= LA DECLARACIÓN =======================
sc("Había un último detalle. Japón quería romper las negociaciones con una nota oficial entregada media hora antes del ataque. Pero la embajada en Washington tardó en descifrarla y mecanografiarla. "
   "Los diplomáticos la entregaron cuando las bombas llevaban casi una hora cayendo.", I,
   bg='washington',
   html='<div class="ov center"><div class="h3 dim in" data-cue="una nota oficial">La nota japonesa</div><div class="h3 in" data-cue="media hora antes">Prevista: 30 min antes</div>'
        '<div class="h2 red in tw" data-cue="casi una hora cayendo" style="margin-top:30px">Entregada casi una hora después</div></div>')
sc("Para los estadounidenses, aquello fue la prueba de una traición: un ataque a traición en plena negociación. "
   "Al día siguiente, el presidente Franklin D. Roosevelt habló ante el Congreso.", T,
   side='right',
   html='<div class="ov left"><div class="h2 red in tw" data-cue="una traicion">«Traición»</div><div class="h3 in" data-cue="franklin d. roosevelt" style="margin-top:30px">Franklin D. Roosevelt</div>'
        '<div class="date in" data-cue="ante el congreso">8 de diciembre de 1941</div></div>')
sc("Lo llamó una fecha que vivirá en la infamia. Su discurso duró unos siete minutos. Una hora después, el Congreso declaró la guerra a Japón: en el Senado, por 82 votos a cero. "
   "En la Cámara de Representantes, por 388 a uno.", T,
   side='right',
   html='<div class="ov left"><div class="q in" data-cue="una fecha que vivira en la infamia">«Una fecha que vivirá<br>en la infamia»</div>'
        '<div class="h3 in" data-cue="82 votos a cero" style="margin-top:30px">Senado: 82 – 0</div><div class="h3 in" data-cue="388 a uno">Cámara: 388 – 1</div></div>')
sc("El único voto en contra fue el de la congresista Jeannette Rankin, pacifista convencida, que ya había votado contra la entrada en la Primera Guerra Mundial. "
   "Tuvo que salir del Capitolio escoltada para protegerse de la multitud.", I,
   bg='congreso',
   html='<div class="ov center"><div class="h2 in tw" data-cue="jeannette rankin">Jeannette Rankin</div><div class="h3 in" data-cue="pacifista">El único «no»</div></div>')
sc("En todo el país se formaron colas ante las oficinas de alistamiento. Hasta ese domingo, la mayoría de los estadounidenses no quería entrar en la guerra. "
   "En una mañana, eso cambió por completo.", I,
   bg='alistamiento',
   html='<div class="ov center"><div class="h2 in tw" data-cue="colas">Colas para alistarse</div>'
        '<div class="h3 amber in" data-cue="eso cambio por completo" style="margin-top:30px">En una mañana, todo cambió</div></div>')

# ======================= HITLER =======================
sc("Y entonces Hitler cometió otro error. El 11 de diciembre, sin que nadie le obligara, declaró la guerra a Estados Unidos. El pacto con Japón no le exigía hacerlo: "
   "Japón había atacado, no había sido atacado.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 11 de diciembre">11 de diciembre de 1941</div><div class="h2 red in tw" data-cue="declaro la guerra">Hitler declara la guerra<br>a Estados Unidos</div></div>')
sc("Hitler despreciaba a Estados Unidos, al que consideraba un país débil y mezclado, y creía que Japón lo mantendría ocupado en el Pacífico. "
   "Con esa decisión, puso contra Alemania a la mayor potencia industrial del mundo.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="despreciaba">Desprecio</div><div class="h2 in tw" data-cue="la mayor potencia industrial" style="margin-top:20px">Contra la mayor<br>potencia industrial</div></div>')
sc("La guerra europea y la guerra de Asia se habían unido en una sola. Ahora sí, la guerra era mundial. Churchill escribió después que aquella noche durmió el sueño de los salvados: "
   "con Estados Unidos dentro, estaba seguro de que ganarían.", M,
   bg='mapa',
   html='<div class="ov center"><div class="h1 in tw" data-cue="la guerra era mundial">Guerra mundial</div>'
        '<div class="q in" data-cue="el sueno de los salvados" style="margin-top:30px">«Dormí el sueño<br>de los salvados»</div><div class="who in" data-cue="el sueno de los salvados">— Winston Churchill</div></div>')

# ======================= LAS CONSECUENCIAS =======================
sc("En los meses siguientes, Japón conquistó un imperio enorme: Hong Kong, Malasia, Singapur, Filipinas, las Indias Orientales Neerlandesas. Parecía imparable. "
   "Pero en junio de 1942, en la batalla de Midway, perdió cuatro portaaviones en un solo día. Los portaaviones que se salvaron en Pearl Harbor estaban allí.", T,
   bg='midway',
   html=timeline([('Dic. 1941', 'Hong Kong · Malasia', 'hong kong'), ('Feb. 1942', 'Singapur', 'singapur'), ('Jun. 1942', 'Midway: 4 portaaviones hundidos', 'midway')]))
sc("Pearl Harbor tuvo también una cara oscura dentro de Estados Unidos. En febrero de 1942, Roosevelt firmó una orden que permitió encerrar en campos a unas 120.000 personas de origen japonés, "
   "la mayoría ciudadanos estadounidenses, solo por su origen.", M,
   bg='internamiento',
   html='<div class="ov center"><div class="date in" data-cue="en febrero de 1942">Febrero de 1942 · Orden 9066</div><div class="big in" data-cue="unas 120.000">120.000</div>'
        '<div class="h3 in" data-cue="la mayoria ciudadanos">personas encerradas, la mayoría ciudadanos de EE. UU.</div></div>')
sc("Familias enteras perdieron sus casas y sus negocios y pasaron años detrás de alambradas. En 1988, el Gobierno de Estados Unidos pidió perdón oficialmente "
   "y pagó una indemnización a los supervivientes.", M,
   bg='internamiento',
   html='<div class="ov center"><div class="h2 in tw" data-cue="familias enteras">Familias tras las alambradas</div>'
        '<div class="h3 amber in" data-cue="en 1988" style="margin-top:30px">1988: perdón oficial</div></div>')
sc("¿Y Yamamoto? Según una frase que se le atribuye, temía haber despertado a un gigante dormido. Nunca se ha encontrado prueba de que la dijera. "
   "Pero acertó. En abril de 1943, aviones estadounidenses que habían descifrado su itinerario derribaron su avión sobre las islas Salomón. Murió en el acto.", M,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="y yamamoto">Yamamoto</div><div class="q in" data-cue="un gigante dormido" style="margin-top:20px">«Hemos despertado<br>a un gigante dormido»</div>'
        '<div class="who in" data-cue="nunca se ha encontrado">Frase atribuida, sin prueba</div><div class="date in" data-cue="en abril de 1943" style="margin-top:20px">Abril de 1943: derribado</div></div>')
sc("Desde entonces circula una teoría: que Roosevelt sabía que iban a atacar Pearl Harbor y lo permitió para meter a su país en la guerra. "
   "Las investigaciones del Congreso y los historiadores no han encontrado ninguna prueba. Los mensajes descifrados nunca mencionaban Hawái como objetivo.", I,
   bg='washington',
   html='<div class="ov center"><div class="h2 in tw" data-cue="una teoria">«Roosevelt lo sabía»</div><div class="h3 red in" data-cue="ninguna prueba" style="margin-top:30px">Ninguna prueba</div>'
        '<div class="h3 in" data-cue="nunca mencionaban hawai">Los mensajes nunca mencionaban Hawái</div></div>')
sc("¿Y Kimmel y Short? Fueron destituidos diez días después y cargaron durante el resto de su vida con la culpa del desastre. "
   "Muchos historiadores creen que el fallo fue de todo un sistema que no supo unir las piezas que tenía delante.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="kimmel y short">Kimmel y Short</div><div class="h2 in tw" data-cue="destituidos">Destituidos</div>'
        '<div class="h3 amber in" data-cue="todo un sistema" style="margin-top:30px">El fallo de todo un sistema</div></div>')

# ======================= HOY =======================
sc("Hoy, sobre los restos del Arizona hay un memorial blanco que cruza el barco sin tocarlo. En una de sus paredes están grabados los nombres de los hombres que siguen dentro. "
   "Algunos supervivientes pidieron que, al morir, sus cenizas se depositaran junto a sus compañeros.", M,
   bg='memorial',
   html='<div class="ov center"><div class="h2 in tw" data-cue="un memorial blanco">El memorial del Arizona</div>'
        '<div class="h3 in" data-cue="sus cenizas" style="margin-top:30px">Junto a sus compañeros</div></div>')

# ======================= CIERRE =======================
sc("Pearl Harbor no fue un ataque que nadie pudiera prever. Hubo mensajes descifrados, avisos de guerra, un minisubmarino hundido y una mancha enorme en una pantalla de radar. "
   "Todas las piezas estaban ahí. Nadie las juntó a tiempo.", M,
   bg='radar',
   html='<div class="ov center"><div class="h3 in" data-cue="mensajes descifrados">Mensajes descifrados</div><div class="h3 in" data-cue="avisos de guerra">Avisos de guerra</div>'
        '<div class="h3 in" data-cue="un minisubmarino">Un minisubmarino</div><div class="h3 in" data-cue="pantalla de radar">Una mancha en el radar</div>'
        '<div class="h2 red in tw" data-cue="nadie las junto" style="margin-top:30px">Nadie las juntó</div></div>')
sc("Porque el peligro casi nunca es que falte información. Es que nadie se crea lo que tiene delante hasta que ya es demasiado tarde.", M,
   bg='memorial',
   html='<div class="ov center"><div class="q in" data-cue="el peligro">El peligro no es que falte información.<br>Es que nadie se crea lo que tiene delante<br>hasta que ya es demasiado tarde.</div></div>')
sc("En el próximo capítulo volvemos a Europa, a una villa junto a un lago de Berlín: la conferencia de Wannsee, la reunión de 90 minutos que organizó el Holocausto. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿crees que Estados Unidos podría haber evitado Pearl Harbor?", M,
   bg='arizona',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Wannsee</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: National Park Service, Naval History and Heritage Command, Britannica, National WWII Museum, National Archives (NARA). '
        'Imágenes: US Navy, NARA, Library of Congress y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Pearl Harbor', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/arizona.jpg', 'fy': 0.5, 'face': {'img': 'personas/yamamoto.jpg', 'fx': 0.5, 'fy': 0.2, 'zoom': 1.8, 'w': 40}, 'l1': 'Lo vieron<br>en el radar', 'l2': '7:02'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
