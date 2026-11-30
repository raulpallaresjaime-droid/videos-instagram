# Genera spec.json del episodio 14 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'muro'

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
sc("19 de abril de 1943, víspera de la Pascua judía. Unos 2.000 soldados alemanes, con tanques y artillería, entran en un barrio cerrado de Varsovia para vaciarlo. "
   "Los esperan unos 700 jóvenes con pistolas, unos pocos fusiles y botellas de gasolina. Saben que no pueden ganar. Y aun así disparan.", T,
   bg='uprising', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">19 de abril de 1943 · Varsovia</div><div class="big in" data-t="0.3" style="font-size:170px">2.000 vs 700</div>'
        '<div class="h2 red in tw" data-cue="y aun asi disparan" style="margin-top:20px">Y aun así disparan</div></div>')
sc("Esta es la historia del gueto de Varsovia. El lugar donde encerraron a cientos de miles de personas tras un muro, "
   "y donde los que no tenían nada que perder decidieron morir luchando.", M,
   bg='uprising', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 14</div>'
        '<div class="h1 in" data-cue="el gueto de varsovia">El gueto de Varsovia</div>'
        '<div class="date in" data-cue="morir luchando" style="margin-top:30px">Los que no tenían nada que perder</div></div>')

# ======================= ANTES =======================
sc("Antes de la guerra, Varsovia tenía la mayor comunidad judía de Europa: unas 375.000 personas, casi un tercio de la ciudad. "
   "Había escritores, médicos, sastres, periódicos en yidis y en polaco, teatros, escuelas, partidos políticos, equipos de fútbol.", I,
   bg='antes',
   html='<div class="ov left"><div class="h3 in" data-cue="la mayor comunidad judia">La mayor comunidad judía de Europa</div><div class="big in" data-cue="unas 375.000" style="margin-top:20px">375.000</div>'
        '<div class="h3 in" data-cue="casi un tercio">Casi un tercio de la ciudad</div><div class="h3 dim in" data-cue="periodicos en yidis">Periódicos · teatros · escuelas</div></div>', shade=True)
sc("En septiembre de 1939, Alemania invadió Polonia. Varsovia resistió casi un mes bajo las bombas y se rindió el 28 de septiembre. "
   "Para sus judíos empezaba algo mucho peor que un asedio.", T,
   bg='asedio',
   html='<div class="ov left"><div class="date in" data-cue="en septiembre de 1939">Septiembre de 1939</div><div class="h2 in tw" data-cue="bajo las bombas">Varsovia bajo las bombas</div>'
        '<div class="h3 red in" data-cue="algo mucho peor" style="margin-top:30px">Algo mucho peor</div></div>', shade=True)
sc("Llegaron las leyes. Los judíos tuvieron que llevar un brazalete blanco con una estrella azul. Se les quitaron los negocios, las cuentas del banco, los trabajos. "
   "No podían usar el tranvía de los demás ni pasear por los parques. En la calle, cualquier soldado podía golpearlos o humillarlos.", I,
   bg='brazalete',
   html='<div class="ov left"><div class="h3 in" data-cue="un brazalete blanco">Brazalete con la estrella</div><div class="h3 in" data-cue="los negocios">Sin negocios · sin dinero · sin trabajo</div>'
        '<div class="h3 red in" data-cue="golpearlos o humillarlos" style="margin-top:30px">Humillados en la calle</div></div>', shade=True)

# ======================= EL MURO =======================
sc("En octubre de 1940, los alemanes anunciaron la creación de un «barrio judío». Unas 113.000 personas no judías tuvieron que salir de él, "
   "y unos 138.000 judíos de otras partes de la ciudad tuvieron que entrar, llevando lo que pudieran cargar.", I,
   bg='mudanza',
   html='<div class="ov left"><div class="date in" data-cue="en octubre de 1940">Octubre de 1940</div><div class="h2 in tw" data-cue="barrio judio">El «barrio judío»</div>'
        '<div class="h3 in" data-cue="unas 113.000" style="margin-top:20px">113.000 salen · 138.000 entran</div></div>', shade=True)
sc("A mediados de noviembre de 1940, el barrio se cerró. Un muro de unos tres metros, coronado de alambre y cristales rotos, lo separaba del resto de la ciudad. "
   "Los propios judíos tuvieron que pagar su construcción.", T,
   bg='muro',
   html='<div class="ov center"><div class="date in" data-cue="a mediados de noviembre de 1940">Noviembre de 1940</div><div class="h1 in tw" data-cue="un muro">El muro</div>'
        '<div class="h3 in" data-cue="unos tres metros">≈ 3 metros · alambre · cristales</div><div class="h3 red in" data-cue="tuvieron que pagar">Lo pagaron los encerrados</div></div>', shade=True)
sc("Dentro llegaron a vivir más de 400.000 personas. Casi un tercio de la población de Varsovia, encerrado en poco más del dos por ciento de su superficie. "
   "En cada habitación vivían de media siete u ocho personas.", T,
   bg='calle',
   html='<div class="ov center"><div class="big red in" data-cue="mas de 400.000">+400.000</div><div class="h3 in" data-cue="casi un tercio">1/3 de la población · 2,4 % del espacio</div>'
        '<div class="h2 in tw" data-cue="siete u ocho personas" style="margin-top:30px">7-8 personas por habitación</div></div>', shade=True)
sc("El gueto estaba partido en dos por una calle que debía quedar fuera, la calle Chlodna. En 1942 los alemanes construyeron encima un puente de madera. "
   "Cada día, miles de personas lo cruzaban para ir de una parte del gueto a la otra, mirando desde arriba la ciudad libre que pasaba por debajo.", I,
   bg='puente',
   html='<div class="ov left"><div class="h3 in" data-cue="partido en dos">Un gueto partido en dos</div><div class="h2 in tw" data-cue="un puente de madera" style="margin-top:20px">El puente de madera</div>'
        '<div class="h3 red in" data-cue="la ciudad libre" style="margin-top:30px">Debajo, la ciudad libre</div></div>', shade=True)

# ======================= EL HAMBRE =======================
sc("El arma principal fue el hambre. Las raciones oficiales que los alemanes daban a los judíos eran de apenas unos cientos de calorías al día, una pequeña parte de lo que necesita una persona. "
   "Era una forma de matar sin disparar.", T,
   bg='hambre',
   html='<div class="ov center"><div class="h2 in tw" data-cue="el hambre">El hambre como arma</div><div class="h3 in" data-cue="unos cientos de calorias" style="margin-top:20px">Raciones: unos cientos de calorías</div>'
        '<div class="h3 red in" data-cue="matar sin disparar" style="margin-top:30px">Matar sin disparar</div></div>')
sc("Para sobrevivir había que pasar comida a escondidas. Los mejores contrabandistas eran niños, lo bastante pequeños para colarse por agujeros del muro o por las alcantarillas. "
   "Si los atrapaban los guardias, muchas veces los mataban allí mismo.", T,
   bg='ninos',
   html='<div class="ov left"><div class="h3 in" data-cue="pasar comida a escondidas">Contrabando de comida</div><div class="h2 in tw" data-cue="eran ninos" style="margin-top:20px">Los contrabandistas eran niños</div>'
        '<div class="h3 red in" data-cue="los mataban alli mismo" style="margin-top:30px">Si los atrapaban, los mataban</div></div>', shade=True)
sc("En las aceras aparecían cada mañana personas muertas de hambre, cubiertas con papeles de periódico. Llegó el tifus. "
   "Entre 1940 y mediados de 1942, unas 83.000 personas murieron en el gueto de hambre y enfermedades.", M,
   bg='hambre',
   html='<div class="ov center"><div class="h3 in" data-cue="cada manana">Cada mañana, en las aceras</div><div class="h3 in" data-cue="el tifus">El tifus</div>'
        '<div class="big red in" data-cue="unas 83.000" style="margin-top:20px">83.000</div><div class="h3 in" data-cue="unas 83.000">muertos de hambre y enfermedad</div></div>')
sc("Los médicos del gueto, que se morían de hambre como los demás, decidieron estudiar lo que les pasaba. Durante meses registraron en secreto cómo el hambre destruía el cuerpo. "
   "Su estudio se salvó y se publicó después de la guerra. Casi todos sus autores murieron antes de verlo.", M,
   bg='hambre',
   html='<div class="ov center"><div class="h3 in" data-cue="los medicos del gueto">Los médicos del gueto</div><div class="h2 in tw" data-cue="estudiar lo que les pasaba" style="margin-top:20px">Estudiaron su propia hambre</div>'
        '<div class="h3 red in" data-cue="casi todos sus autores murieron" style="margin-top:30px">Casi todos murieron antes de verlo</div></div>')

# ======================= LA VIDA QUE RESISTÍA =======================
sc("Y sin embargo, dentro del muro, la vida intentaba seguir. Había comedores populares, escuelas clandestinas, conciertos, obras de teatro. "
   "Enseñar a un niño a leer cuando estaba prohibido era también una forma de resistir.", I,
   bg='escuela',
   html='<div class="ov left"><div class="h3 in" data-cue="comedores populares">Comedores populares</div><div class="h3 in" data-cue="escuelas clandestinas">Escuelas clandestinas</div>'
        '<div class="h3 in" data-cue="conciertos">Conciertos · teatro</div><div class="h2 red in tw" data-cue="una forma de resistir" style="margin-top:20px">Resistir sin armas</div></div>', shade=True)
sc("Un historiador, Emanuel Ringelblum, organizó en secreto un grupo para documentarlo todo: diarios, carteles, cartas, fotografías, informes. "
   "Lo llamaron Oneg Shabat. Querían que el mundo supiera algún día qué había pasado.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="emanuel ringelblum">Emanuel Ringelblum</div><div class="h3 in" data-cue="documentarlo todo">Documentarlo todo</div>'
        '<div class="h3 amber in" data-cue="oneg shabat" style="margin-top:30px">El archivo Oneg Shabat</div></div>')
sc("En los cafés del gueto tocaba el piano un joven músico que antes de la guerra trabajaba en la radio polaca: Wladyslaw Szpilman. "
   "Su historia la conocerás quizá por la película «El pianista», de Roman Polanski.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="szpilman">Wladyslaw Szpilman</div><div class="h3 in" data-cue="la radio polaca">Pianista de la radio polaca</div>'
        '<div class="h3 amber in" data-cue="el pianista" style="margin-top:30px">«El pianista»</div></div>')
sc("Cuando llegó el final, enterraron el archivo en cajas de metal y en lecheras. Después de la guerra se encontraron dos partes, en 1946 y en 1950. "
   "Hoy son una de las fuentes más importantes del Holocausto, y están en la lista de Memoria del Mundo de la UNESCO.", M,
   bg='archivo',
   html='<div class="ov center"><div class="h3 in" data-cue="en cajas de metal">Enterrado en cajas y lecheras</div><div class="date in" data-cue="en 1946" style="margin-top:20px">Encontrado en 1946 y 1950</div>'
        '<div class="h3 amber in" data-cue="memoria del mundo" style="margin-top:30px">Memoria del Mundo · UNESCO</div></div>', shade=True)

# ======================= EL CONSEJO JUDÍO =======================
sc("Los alemanes obligaron a la comunidad a gobernarse a través de un consejo judío, el Judenrat. Su presidente era un ingeniero, Adam Czerniaków. "
   "Tenía que cumplir las órdenes alemanas mientras intentaba salvar a quien pudiera. Una posición imposible.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="el judenrat">El Judenrat</div><div class="h3 in" data-cue="adam czerniakow">Adam Czerniaków</div>'
        '<div class="h3 red in" data-cue="una posicion imposible" style="margin-top:30px">Una posición imposible</div></div>')

# ======================= LA GRAN DEPORTACIÓN =======================
sc("El 22 de julio de 1942 llegó la orden: «reasentar» a los judíos de Varsovia hacia el este. Cada día, miles de personas debían presentarse en una plaza junto a las vías, "
   "la Umschlagplatz, donde las esperaban los trenes.", T,
   bg='umschlagplatz',
   html='<div class="ov left"><div class="date in" data-cue="el 22 de julio de 1942">22 de julio de 1942</div><div class="q in" data-cue="reasentar" style="margin-top:20px">«Reasentamiento»</div>'
        '<div class="h2 in tw" data-cue="la umschlagplatz" style="margin-top:20px">La Umschlagplatz</div></div>', shade=True)
sc("Al día siguiente, Czerniaków entendió lo que significaba aquel «reasentamiento». Se negó a firmar las listas de niños. Esa tarde se quitó la vida en su despacho. "
   "Dejó una nota: no podía entregar a niños indefensos para que los mataran.", M,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="al dia siguiente">23 de julio de 1942</div><div class="h3 in" data-cue="se nego a firmar">Se niega a firmar</div>'
        '<div class="h2 red in tw" data-cue="se quito la vida" style="margin-top:30px">Se quita la vida</div></div>')
sc("Los trenes no iban a ningún lugar de trabajo en el este. Iban a Treblinka, un campo de exterminio a unos 100 kilómetros. Casi todos los deportados eran asesinados en las cámaras de gas "
   "pocas horas después de llegar.", T,
   bg='treblinka',
   html='<div class="ov left"><div class="h2 red in tw" data-cue="iban a treblinka">Destino: Treblinka</div><div class="h3 in" data-cue="unos 100 kilometros">≈ 100 km</div>'
        '<div class="h3 in" data-cue="pocas horas despues" style="margin-top:30px">Asesinados pocas horas después</div></div>', shade=True)

# ======================= KORCZAK =======================
sc("Entre los deportados de aquellos días estaba un hombre que todo Polonia conocía: Janusz Korczak, médico, escritor de libros infantiles y director de un orfanato. "
   "Tenía 64 años.", I,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="janusz korczak">Janusz<br>Korczak</div><div class="h3 in" data-cue="medico">Médico · escritor · educador</div>'
        '<div class="h3 amber in" data-cue="tenia 64 anos" style="margin-top:30px">64 años</div></div>')
sc("Varias veces le ofrecieron escapar. Se negó: no iba a dejar solos a sus niños. A principios de agosto de 1942, caminó con unos 190 huérfanos y sus educadores hasta la Umschlagplatz. "
   "Según los testigos, los niños iban en orden, con su ropa más limpia.", M,
   bg='umschlagplatz',
   html='<div class="ov left"><div class="h3 in" data-cue="le ofrecieron escapar">Le ofrecieron escapar</div><div class="h2 red in tw" data-cue="se nego">Se negó</div>'
        '<div class="big in" data-cue="unos 190 huerfanos" style="margin-top:20px">≈ 190</div><div class="h3 in" data-cue="unos 190 huerfanos">huérfanos</div></div>', shade=True)
sc("Todos murieron en Treblinka. En aquellas semanas fueron deportados unos 4.000 niños de casi treinta orfanatos del gueto. "
   "Ninguno volvió.", M,
   bg='treblinka',
   html='<div class="ov center"><div class="big red in" data-cue="unos 4.000 ninos">≈ 4.000 niños</div><div class="h3 in" data-cue="casi treinta orfanatos">de casi 30 orfanatos</div>'
        '<div class="h2 in tw" data-cue="ninguno volvio" style="margin-top:30px">Ninguno volvió</div></div>')
sc("Szpilman estuvo a punto de correr la misma suerte. En agosto de 1942 ya estaba en la fila para subir al tren con su familia cuando un policía judío del gueto lo reconoció "
   "y lo sacó a empujones. Sus padres y sus hermanos murieron en Treblinka. Él sobrevivió escondido en las ruinas de Varsovia, ayudado al final por un oficial alemán, Wilm Hosenfeld.", M,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="en la fila">En la fila del tren</div><div class="h3 in" data-cue="lo saco a empujones">Lo sacan de la fila</div>'
        '<div class="h3 red in" data-cue="sus padres y sus hermanos">Su familia muere en Treblinka</div><div class="h2 in tw" data-cue="wilm hosenfeld" style="margin-top:20px">Le ayuda Wilm Hosenfeld</div></div>')
sc("La gran deportación duró hasta el 21 de septiembre de 1942. En dos meses, los alemanes enviaron a Treblinka a unas 265.000 personas del gueto. "
   "Otras 35.000 fueron asesinadas dentro, en las calles. Solo quedaron unas 55.000 o 60.000.", M,
   bg='umschlagplatz',
   html='<div class="ov center"><div class="date in" data-cue="hasta el 21 de septiembre">22 de julio – 21 de septiembre de 1942</div><div class="big red in" data-cue="unas 265.000" style="margin-top:20px">265.000</div>'
        '<div class="h3 in" data-cue="unas 265.000">a Treblinka</div><div class="h3 in" data-cue="otras 35.000">+ 35.000 asesinados en el gueto</div></div>', shade=True)

# ======================= LA DECISIÓN DE LUCHAR =======================
sc("Los que quedaron eran sobre todo jóvenes y trabajadores. Ya no tenían padres, ni hermanos, ni ilusiones. Sabían que el «reasentamiento» significaba la muerte. "
   "Y tomaron una decisión: si había que morir, morirían luchando.", T,
   bg='jovenes',
   html='<div class="ov center"><div class="h3 in" data-cue="ya no tenian padres">Sin familia · sin ilusiones</div>'
        '<div class="h1 red in tw" data-cue="moririan luchando" style="margin-top:30px">Morir luchando</div></div>')
sc("El 28 de julio de 1942 se había fundado la Organización Judía de Combate, la ZOB. La dirigía Mordejai Anielewicz, un joven de unos 23 años. "
   "Junto a ella se formó otro grupo armado, la Unión Militar Judía.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 28 de julio de 1942">28 de julio de 1942</div><div class="h3 in" data-cue="organizacion judia de combate">Organización Judía de Combate</div>'
        '<div class="h2 in tw" data-cue="mordejai anielewicz" style="margin-top:20px">Mordejai Anielewicz</div><div class="h3 amber in" data-cue="unos 23 anos">≈ 23 años</div></div>')
sc("Las armas eran el gran problema. Las compraban a precio de oro en el mercado negro o las conseguían de la resistencia polaca, que les dio muy pocas. "
   "Fabricaban granadas caseras y cócteles molotov en sótanos.", I,
   bg='armas',
   html='<div class="ov left"><div class="h3 in" data-cue="mercado negro">Mercado negro</div><div class="h3 in" data-cue="la resistencia polaca">Resistencia polaca: muy pocas armas</div>'
        '<div class="h2 red in tw" data-cue="cocteles molotov" style="margin-top:30px">Granadas caseras · molotov</div></div>', shade=True)
sc("El 18 de enero de 1943, los alemanes entraron para una nueva deportación. Por primera vez, los encontraron disparando. Tras varios días de combates, "
   "los alemanes suspendieron la deportación. Era la primera vez que el gueto les plantaba cara.", T,
   bg='jovenes',
   html='<div class="ov left"><div class="date in" data-cue="el 18 de enero de 1943">18 de enero de 1943</div><div class="h2 in tw" data-cue="disparando">Primeros disparos</div>'
        '<div class="h3 red in" data-cue="plantaba cara" style="margin-top:30px">El gueto planta cara</div></div>', shade=True)
sc("Para los jóvenes del gueto fue una victoria moral enorme. Durante tres meses prepararon búnkeres, túneles y posiciones de tiro. "
   "Sabían que la próxima vez sería la definitiva.", I,
   bg='bunker',
   html='<div class="ov center"><div class="h2 in tw" data-cue="una victoria moral">Una victoria moral</div><div class="h3 in" data-cue="bunkeres">Búnkeres · túneles · posiciones</div>'
        '<div class="h3 red in" data-cue="la definitiva" style="margin-top:30px">La próxima, la definitiva</div></div>')

# ======================= EL LEVANTAMIENTO =======================
sc("Himmler ordenó destruir el gueto. Al frente de la operación puso a un general de las SS, Jürgen Stroop. "
   "Al amanecer del 19 de abril de 1943, sus tropas entraron por la calle Nalewki.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="himmler ordeno">Orden de Himmler</div><div class="h2 in tw" data-cue="jurgen stroop">Jürgen Stroop</div>'
        '<div class="date in" data-cue="al amanecer del 19 de abril" style="margin-top:30px">19 de abril de 1943 · amanecer</div></div>')
sc("Los combatientes los esperaban en los tejados y en las ventanas. Les lanzaron granadas y cócteles molotov. Los alemanes tuvieron que retirarse con bajas. "
   "Por primera vez en la guerra, los judíos de un gueto echaban a las SS de sus calles.", T,
   bg='uprising',
   html='<div class="ov center"><div class="h3 in" data-cue="en los tejados">Desde tejados y ventanas</div><div class="h2 in tw" data-cue="tuvieron que retirarse" style="margin-top:20px">Los alemanes se retiran</div>'
        '<div class="h3 red in" data-cue="echaban a las ss" style="margin-top:30px">Las SS, expulsadas de las calles</div></div>', shade=True)
sc("El 23 de abril, Anielewicz escribió una carta a un compañero que estaba fuera del gueto. En ella decía que el sueño de su vida se había cumplido: "
   "la autodefensa judía en el gueto de Varsovia era un hecho. Fue una de sus últimas cartas.", M,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 23 de abril">23 de abril de 1943</div><div class="h3 in" data-cue="anielewicz escribio">Carta de Anielewicz</div>'
        '<div class="q in" data-cue="el sueno de su vida" style="margin-top:30px">«El sueño de mi vida se ha cumplido»</div></div>')
sc("Aquel día, en el gueto ondearon dos banderas: la azul y blanca de los combatientes judíos y la roja y blanca de Polonia. "
   "Desde el otro lado del muro, los varsovianos podían verlas.", M,
   bg='uprising',
   html='<div class="ov center"><div class="h3 in" data-cue="dos banderas">Dos banderas</div><div class="h3 in" data-cue="la azul y blanca">Azul y blanca · roja y blanca</div></div>', shade=True)
sc("Stroop cambió de táctica. Como no podía tomar el gueto casa por casa, decidió quemarlo entero, edificio por edificio. "
   "La gente se escondía en los búnkeres de los sótanos mientras las casas ardían encima.", T,
   bg='incendio',
   html='<div class="ov center"><div class="h2 red in tw" data-cue="quemarlo entero">Quemar el gueto</div><div class="h3 in" data-cue="edificio por edificio">Edificio por edificio</div>'
        '<div class="h3 in" data-cue="los bunkeres de los sotanos" style="margin-top:30px">La gente, en los sótanos</div></div>', shade=True)
sc("Los alemanes usaron gas y explosivos para sacarlos. Muchos saltaban desde las ventanas en llamas. Otros salían de los búnkeres con las manos en alto, "
   "cubiertos de hollín. Casi todos fueron fusilados o enviados a los campos.", M,
   bg='incendio',
   html='<div class="ov center"><div class="h3 in" data-cue="gas y explosivos">Gas y explosivos</div><div class="h3 in" data-cue="con las manos en alto">Con las manos en alto</div>'
        '<div class="h3 red in" data-cue="fusilados o enviados" style="margin-top:30px">Fusilados o deportados</div></div>')
sc("Stroop lo documentó todo en un informe para Himmler, encuadernado en cuero, con fotografías. Lo tituló: «Ya no existe un barrio judío en Varsovia». "
   "Ese informe se usó después como prueba en los juicios de Núremberg.", I,
   bg='informe',
   html='<div class="ov center"><div class="h3 in" data-cue="un informe para himmler">El informe Stroop</div>'
        '<div class="q in" data-cue="ya no existe" style="margin-top:30px">«Ya no existe un barrio judío<br>en Varsovia»</div><div class="h3 amber in" data-cue="como prueba" style="margin-top:30px">Prueba en Núremberg</div></div>', shade=True)
sc("En ese informe está una de las fotos más conocidas del Holocausto: un niño pequeño, con gorra y abrigo, con las manos en alto, delante de soldados armados. "
   "Nunca se ha sabido con certeza quién era ni qué fue de él.", M,
   bg='nino',
   html='<div class="ov center"><div class="h3 in" data-cue="un nino pequeno">Un niño con las manos en alto</div>'
        '<div class="h2 in tw" data-cue="nunca se ha sabido" style="margin-top:30px">Nunca se supo quién era</div></div>', shade=True)

# ======================= MILA 18 =======================
sc("El cuartel general de la resistencia estaba en un búnker de la calle Mila, número 18. El 8 de mayo, los alemanes lo descubrieron. "
   "Dentro estaban Anielewicz y decenas de combatientes. Antes de dejarse capturar, muchos de ellos se quitaron la vida.", M,
   bg='mila18',
   html='<div class="ov left"><div class="h2 in tw" data-cue="mila, numero 18">Mila 18</div><div class="date in" data-cue="el 8 de mayo">8 de mayo de 1943</div>'
        '<div class="h3 red in" data-cue="antes de dejarse capturar" style="margin-top:30px">No se dejaron capturar</div></div>', shade=True)
sc("Unos pocos escaparon por las alcantarillas, guiados por un chico de 18 años, Simja Rotem, Kazik. Salieron al otro lado del muro el 10 de mayo y siguieron luchando en los bosques. "
   "Entre ellos estaba Marek Edelman, uno de los jefes, que sobrevivió a la guerra.", I,
   bg='alcantarillas',
   html='<div class="ov left"><div class="h3 in" data-cue="por las alcantarillas">Huida por las alcantarillas</div><div class="h3 in" data-cue="simja rotem">Simja Rotem, «Kazik»</div>'
        '<div class="h2 in tw" data-cue="marek edelman" style="margin-top:20px">Marek Edelman</div><div class="h3 amber in" data-cue="sobrevivio">Sobrevivió</div></div>', shade=True)
sc("El 16 de mayo de 1943, Stroop dio por terminada la operación con un gesto simbólico: voló la Gran Sinagoga de Varsovia. "
   "El levantamiento había durado casi un mes. Más que la resistencia de algunos países enteros en 1939 y 1940.", T,
   bg='sinagoga',
   html='<div class="ov left"><div class="date in" data-cue="el 16 de mayo de 1943">16 de mayo de 1943</div><div class="h2 red in tw" data-cue="la gran sinagoga">Vuelan la Gran Sinagoga</div>'
        '<div class="h3 in" data-cue="casi un mes" style="margin-top:30px">Casi un mes de resistencia</div></div>', shade=True)
sc("Stroop informó de que había capturado a más de 56.000 judíos. Miles fueron fusilados en el acto. Los demás fueron enviados a Treblinka y a otros campos, "
   "donde casi todos murieron. Según el propio Stroop, los alemanes tuvieron solo 16 muertos, aunque probablemente fueron más.", M,
   bg='informe',
   html='<div class="ov center"><div class="big red in" data-cue="mas de 56.000">+56.000</div><div class="h3 in" data-cue="mas de 56.000">capturados</div>'
        '<div class="h3 in" data-cue="treblinka" style="margin-top:20px">Treblinka · Majdanek · otros campos</div></div>')
sc("Muchos de los supervivientes fueron enviados a campos de trabajo cerca de Lublin. En noviembre de 1943, en la llamada «Fiesta de la Cosecha», "
   "las SS fusilaron allí a unos 42.000 judíos en solo dos días. Fue una de las mayores matanzas de todo el Holocausto.", M,
   bg='treblinka',
   html='<div class="ov center"><div class="date in" data-cue="en noviembre de 1943">Noviembre de 1943</div><div class="q in" data-cue="fiesta de la cosecha">«Fiesta de la Cosecha»</div>'
        '<div class="big red in" data-cue="unos 42.000" style="margin-top:20px">≈ 42.000</div><div class="h3 in" data-cue="en solo dos dias">en dos días</div></div>')

# ======================= FUERA DEL MURO =======================
sc("¿Y al otro lado del muro? Hubo de todo. Hubo quien denunciaba a los judíos escondidos para cobrar una recompensa, o los chantajeaba. "
   "Y hubo quien arriesgaba la vida por ellos. En Polonia, esconder a un judío se castigaba con la muerte para toda la familia.", I,
   bg='ciudad',
   html='<div class="ov left"><div class="h3 in" data-cue="denunciaba">Denunciantes y chantajistas</div><div class="h3 in" data-cue="arriesgaba la vida">Y quien arriesgaba la vida</div>'
        '<div class="h3 red in" data-cue="se castigaba con la muerte" style="margin-top:30px">Esconder a un judío: pena de muerte</div></div>', shade=True)
sc("En diciembre de 1942 se creó Zegota, una organización clandestina polaca para ayudar a los judíos. Una de sus miembros, la trabajadora social Irena Sendler, "
   "ayudó a sacar del gueto a cientos de niños, escondidos en ambulancias, sacos o cajas, y les dio nombres falsos.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en diciembre de 1942">Diciembre de 1942 · Zegota</div><div class="h2 in tw" data-cue="irena sendler" style="margin-top:20px">Irena Sendler</div>'
        '<div class="h3 amber in" data-cue="cientos de ninos" style="margin-top:20px">Cientos de niños salvados</div></div>')
sc("Apuntó sus nombres verdaderos en tiras de papel y las enterró en tarros en un jardín, para que algún día pudieran recuperar su identidad. "
   "La Gestapo la detuvo y la torturó, pero no habló. Yad Vashem la reconoció como Justa entre las Naciones.", M,
   bg='ciudad',
   html='<div class="ov center"><div class="h3 in" data-cue="sus nombres verdaderos">Los nombres verdaderos, en tarros</div><div class="h3 in" data-cue="no hablo">Torturada · no habló</div>'
        '<div class="h3 amber in" data-cue="justa entre las naciones" style="margin-top:30px">Justa entre las Naciones</div></div>', shade=True)

# ======================= DESPUÉS =======================
sc("Un año después, en agosto de 1944, fue la propia Varsovia la que se levantó contra los alemanes. Entre los insurgentes polacos luchaban también algunos supervivientes del gueto. "
   "Tras dos meses de combates, los alemanes arrasaron la ciudad casi por completo.", I,
   bg='ruinas',
   html='<div class="ov left"><div class="date in" data-cue="en agosto de 1944">Agosto de 1944</div><div class="h2 in tw" data-cue="se levanto">Varsovia se levanta</div>'
        '<div class="h3 red in" data-cue="arrasaron la ciudad" style="margin-top:30px">La ciudad, arrasada</div></div>', shade=True)
sc("Emanuel Ringelblum no vio el final. Escapó del gueto y se escondió con su familia y decenas de judíos en un búnker bajo una casa, en la parte aria de la ciudad. "
   "En marzo de 1944 fueron descubiertos. Los alemanes los fusilaron a todos, junto a los polacos que los habían escondido.", M,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="emanuel ringelblum">Emanuel Ringelblum</div><div class="h3 in" data-cue="un bunker">Escondido en un búnker</div>'
        '<div class="date in" data-cue="en marzo de 1944" style="margin-top:20px">Marzo de 1944</div><div class="h3 red in" data-cue="los fusilaron a todos">Fusilados, con quienes los escondían</div></div>')
sc("Jürgen Stroop fue juzgado dos veces: por los estadounidenses, por matar a pilotos aliados, y por los polacos, por la destrucción del gueto. "
   "Fue ahorcado en Varsovia en marzo de 1952.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="jurgen stroop">Jürgen Stroop</div><div class="h3 in" data-cue="juzgado dos veces">Juzgado dos veces</div>'
        '<div class="h3 red in" data-cue="fue ahorcado" style="margin-top:30px">Ahorcado en 1952</div></div>')
sc("Marek Edelman se quedó a vivir en Polonia y fue cardiólogo durante décadas. Cuando le preguntaban por el levantamiento, respondía que no se trataba de salvar la vida, "
   "sino de elegir cómo morir. Murió en 2009.", M,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="marek edelman">Marek Edelman</div><div class="h3 in" data-cue="cardiologo">Cardiólogo</div>'
        '<div class="q in" data-cue="elegir como morir" style="margin-top:30px">«Elegir cómo morir»</div></div>')
sc("El 7 de diciembre de 1970, el canciller de Alemania Occidental, Willy Brandt, visitó el monumento a los héroes del gueto. Dejó una corona de flores. "
   "Y, sin que nadie lo esperara, se arrodilló en silencio. La foto dio la vuelta al mundo.", M,
   bg='monumento',
   html='<div class="ov left"><div class="date in" data-cue="el 7 de diciembre de 1970">7 de diciembre de 1970</div><div class="h2 in tw" data-cue="willy brandt">Willy Brandt</div>'
        '<div class="h3 amber in" data-cue="se arrodillo" style="margin-top:30px">Se arrodilla</div></div>', shade=True)
sc("Hoy, donde estaba el gueto, hay un barrio de edificios de posguerra. Quedan algunos trozos del muro, unas líneas en el suelo que marcan su trazado, "
   "y el Museo de la Historia de los Judíos Polacos, frente al monumento a los héroes.", M,
   bg='hoy',
   html='<div class="ov left"><div class="h3 in" data-cue="trozos del muro">Restos del muro</div><div class="h3 in" data-cue="lineas en el suelo">Líneas en el suelo</div>'
        '<div class="h3 amber in" data-cue="museo de la historia" style="margin-top:30px">Museo POLIN</div></div>', shade=True)

# ======================= CIERRE =======================
sc("Los combatientes del gueto no podían ganar, y lo sabían. Pero no lucharon para ganar. Lucharon para que no se dijera que habían ido a la muerte sin resistirse. "
   "Para elegir, al menos, cómo terminaba su historia.", M,
   bg='uprising',
   html='<div class="ov center"><div class="h3 in" data-cue="no podian ganar">No podían ganar</div><div class="h2 red in tw" data-cue="elegir, al menos" style="margin-top:30px">Eligieron cómo terminar</div></div>')
sc("Porque a veces la dignidad es lo único que nadie te puede quitar. Ni siquiera detrás de un muro.", M,
   bg='muro',
   html='<div class="ov center"><div class="q in" data-cue="la dignidad">A veces la dignidad es lo único<br>que nadie te puede quitar.</div></div>')
sc("En el próximo capítulo viajamos al este, al verano de 1943, a la mayor batalla de carros de combate de la historia: Kursk. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿conocías la historia de Janusz Korczak?", M,
   bg='monumento',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Kursk</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: USHMM, Yad Vashem, Museo POLIN, Instituto Histórico Judío (archivo Ringelblum), Instituto de la Memoria Nacional (IPN), Britannica. '
        'Imágenes: Bundesarchiv, NARA y Wikimedia Commons (créditos en la descripción).</div></div>')

def mv(what, after):
    a = next(x for x in S if x['say'].startswith(what)); S.remove(a)
    j = next(i for i, x in enumerate(S) if x['say'].startswith(after)); S.insert(j + 1, a)
mv('Emanuel Ringelblum no vio el final', 'Irena Sendler'[:0] or 'Apuntó sus nombres verdaderos')

spec = dict(title='El gueto de Varsovia', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/uprising.jpg', 'fy': 0.5, 'l1': '700 jóvenes', 'l2': 'contra las SS'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
