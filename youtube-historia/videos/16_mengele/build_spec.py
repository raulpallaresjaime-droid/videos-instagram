# Genera spec.json del episodio 16 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada explícito. Los experimentos se cuentan sin detalles morbosos y siempre desde las víctimas.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'rampa'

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
sc("7 de febrero de 1979. En una playa de Brasil, un anciano alemán se mete en el mar y sufre un derrame cerebral. Se ahoga. Lo entierran con el nombre de Wolfgang Gerhard. "
   "Nadie sabe que acaba de morir el criminal nazi más buscado del mundo.", T,
   bg='playa', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">7 de febrero de 1979 · Brasil</div><div class="big in" data-t="0.3" style="font-size:150px">«Wolfgang Gerhard»</div>'
        '<div class="h2 red in tw" data-cue="el criminal nazi mas buscado" style="margin-top:20px">El nazi más buscado del mundo</div></div>')
sc("Su verdadero nombre era Josef Mengele. En Auschwitz lo llamaban el «ángel de la muerte». Esta es la historia del médico que decidía quién vivía y quién moría en la rampa, "
   "y de cómo consiguió escapar durante 34 años.", M,
   bg='rampa', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 16</div>'
        '<div class="h1 in" data-cue="josef mengele">Mengele</div>'
        '<div class="date in" data-cue="escapar durante 34 anos" style="margin-top:30px">34 años sin ser juzgado</div></div>')

# ======================= ORÍGENES =======================
sc("Josef Mengele nació en 1911 en Günzburg, un pueblo de Baviera, en una familia rica. Su padre tenía una fábrica de maquinaria agrícola que daba trabajo a buena parte del pueblo. "
   "Era el hijo mayor, buen estudiante, educado, ambicioso.", I,
   bg='gunzburg',
   html='<div class="ov left"><div class="date in" data-cue="en 1911">1911 · Günzburg (Baviera)</div><div class="h3 in" data-cue="una familia rica">Familia rica · fábrica de maquinaria</div>'
        '<div class="h3 in" data-cue="ambicioso" style="margin-top:20px">Buen estudiante · ambicioso</div></div>', shade=True)
sc("Estudió medicina y antropología en Múnich, Bonn, Viena y Frankfurt, y consiguió dos doctorados. Pero no le interesaba curar pacientes. "
   "Le fascinaba una ciencia de moda en la Alemania de entonces: la herencia y la «higiene racial».", I,
   bg='universidad',
   html='<div class="ov left"><div class="h3 in" data-cue="estudio medicina">Medicina · antropología</div><div class="h2 in tw" data-cue="dos doctorados" style="margin-top:20px">Dos doctorados</div>'
        '<div class="h3 red in" data-cue="higiene racial" style="margin-top:20px">«Higiene racial»</div></div>', shade=True)
sc("En Frankfurt trabajó como ayudante de un profesor famoso, Otmar von Verschuer, que estudiaba a gemelos para averiguar qué rasgos se heredaban. "
   "Verschuer sería su mentor. Y luego, el destinatario de lo que Mengele enviaría desde Auschwitz.", T,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="otmar von verschuer">Otmar von Verschuer</div><div class="h3 in" data-cue="estudiaba a gemelos">Estudiaba gemelos</div>'
        '<div class="h3 red in" data-cue="el destinatario" style="margin-top:30px">El destinatario</div></div>')
sc("Mengele se afilió al partido nazi en 1937 y a las SS en 1938. Cuando empezó la guerra, sirvió como médico en una división de las Waffen-SS en el frente del este. "
   "Allí fue condecorado y herido en 1942.", I,
   bg='frente',
   html=timeline([('1937', 'Partido nazi', 'partido nazi'), ('1938', 'SS', 'a las ss en 1938'), ('1942', 'Herido en el este', 'herido en 1942')], title='Su carrera'))

# ======================= AUSCHWITZ =======================
sc("El 30 de mayo de 1943, con 32 años, llegó a Auschwitz como médico de las SS. Parece que pidió él mismo el destino. "
   "Para alguien obsesionado con la herencia y la raza, el campo era un laboratorio sin límites.", T,
   bg='rampa',
   html='<div class="ov left"><div class="date in" data-cue="el 30 de mayo de 1943">30 de mayo de 1943</div><div class="h2 in tw" data-cue="llego a auschwitz">Llega a Auschwitz</div>'
        '<div class="h3 red in" data-cue="un laboratorio sin limites" style="margin-top:30px">«Un laboratorio sin límites»</div></div>', shade=True)
sc("Auschwitz era entonces el mayor centro de exterminio de la Alemania nazi. Allí murieron al menos 1,1 millones de personas, casi todas judías. "
   "Mengele llegó cuando el campo funcionaba a pleno rendimiento.", M,
   bg='rampa',
   html='<div class="ov center"><div class="big red in" data-cue="al menos 1,1 millones">1.100.000</div><div class="h3 in" data-cue="casi todas judias">asesinados en Auschwitz</div></div>', shade=True)
sc("Los supervivientes lo recordaban siempre igual: impecable, con el uniforme planchado, las botas brillantes y guantes blancos. Silbaba melodías de ópera. "
   "Sonreía. Y esa calma era lo que más miedo daba.", I,
   bg='rampa',
   html='<div class="ov center"><div class="h3 in" data-cue="impecable">Impecable · guantes blancos</div><div class="h3 in" data-cue="silbaba">Silbaba ópera</div>'
        '<div class="h2 red in tw" data-cue="mas miedo daba" style="margin-top:30px">Su calma daba miedo</div></div>')

# ======================= LA RAMPA =======================
sc("Su tarea más conocida era la selección. Cuando llegaba un tren, los médicos de las SS decidían en segundos, con un gesto de la mano, el destino de cada persona: "
   "a la derecha, a trabajar; a la izquierda, a las cámaras de gas.", T,
   bg='rampa',
   html='<div class="ov center"><div class="h2 in tw" data-cue="la seleccion">La selección</div><div class="h3 in" data-cue="a la derecha" style="margin-top:20px">→ trabajar</div>'
        '<div class="h3 red in" data-cue="a la izquierda">← cámaras de gas</div></div>', shade=True)
sc("Los niños pequeños, sus madres, los ancianos, los enfermos, casi siempre iban a la izquierda. Mengele no era el único que hacía selecciones: todos los médicos del campo las hacían por turnos. "
   "Pero muchos supervivientes lo recuerdan a él en la rampa, porque a veces acudía aunque no le tocara.", M,
   bg='rampa',
   html='<div class="ov center"><div class="h3 in" data-cue="los ninos pequenos">Niños · madres · ancianos · enfermos</div>'
        '<div class="h3 in" data-cue="por turnos" style="margin-top:20px">Todos los médicos seleccionaban</div><div class="h3 red in" data-cue="aunque no le tocara">Él acudía aunque no le tocara</div></div>', shade=True)
sc("En la primavera y el verano de 1944, la rampa no paraba. En menos de dos meses llegaron a Auschwitz unos 430.000 judíos de Hungría. "
   "La gran mayoría fue directamente a las cámaras de gas. Los médicos de las SS seleccionaban día y noche.", T,
   bg='rampa',
   html='<div class="ov center"><div class="date in" data-cue="en la primavera y el verano de 1944">Mayo-julio de 1944</div><div class="big red in" data-cue="unos 430.000" style="margin-top:20px">≈ 430.000</div>'
        '<div class="h3 in" data-cue="unos 430.000">judíos de Hungría</div></div>', shade=True)
sc("En la rampa buscaba algo concreto. Gritaba una palabra en alemán: «Zwillinge», gemelos. Los guardias separaban a los gemelos de sus familias "
   "y se los llevaban a él.", T,
   bg='rampa',
   html='<div class="ov center"><div class="q red in" data-cue="zwillinge">«Zwillinge!»</div><div class="h2 in tw" data-cue="gemelos" style="margin-top:20px">«¡Gemelos!»</div></div>')

# ======================= LOS GEMELOS =======================
sc("Por sus manos pasaron cientos de parejas de gemelos, la mayoría niños. A cambio de servirle de material de investigación, al principio los trataban algo mejor que a otros presos: "
   "comían un poco más y no les rapaban el pelo. Algunos lo llamaban «tío Mengele». Les daba caramelos.", T,
   bg='ninos',
   html='<div class="ov left"><div class="h2 in tw" data-cue="cientos de parejas de gemelos">Cientos de parejas de gemelos</div><div class="h3 in" data-cue="la mayoria ninos">La mayoría, niños</div>'
        '<div class="q red in" data-cue="tio mengele" style="margin-top:30px">«Tío Mengele»</div></div>', shade=True)
sc("Pero aquellos niños eran para él cobayas. Los medía durante horas, les sacaba sangre, les hacía pruebas dolorosas, les inyectaba sustancias para observar qué pasaba. "
   "Muchos murieron por los experimentos o fueron asesinados para poder estudiar sus cuerpos.", M,
   bg='ninos',
   html='<div class="ov center"><div class="h2 red in tw" data-cue="cobayas">Cobayas</div><div class="h3 in" data-cue="los media durante horas" style="margin-top:20px">Mediciones · sangre · inyecciones</div>'
        '<div class="h3 in" data-cue="muchos murieron">Muchos murieron</div></div>')
sc("Sus experimentos no tenían valor científico real. Eran brutales, desordenados y partían de una idea falsa: la de que existían razas superiores e inferiores. "
   "Enviaba muestras, informes y restos humanos al instituto de Verschuer en Berlín, que recibía dinero público para esa investigación.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="no tenian valor cientifico">Sin valor científico</div><div class="h3 in" data-cue="una idea falsa">Basados en una idea falsa</div>'
        '<div class="h2 red in tw" data-cue="al instituto de verschuer" style="margin-top:30px">Envíos a Berlín</div></div>')
sc("También estudiaba a personas con enanismo, a gemelos adultos, a presos con heterocromía, es decir, con un ojo de cada color. "
   "Para él, las personas eran casos interesantes. Nada más.", M,
   bg='barracones',
   html='<div class="ov center"><div class="h3 in" data-cue="enanismo">Personas con enanismo</div><div class="h3 in" data-cue="un ojo de cada color">Ojos de distinto color</div>'
        '<div class="h2 red in tw" data-cue="casos interesantes" style="margin-top:30px">«Casos interesantes»</div></div>', shade=True)
sc("Mengele no estaba solo. En Auschwitz otros médicos de las SS hacían experimentos de esterilización con mujeres presas, como Carl Clauberg y Horst Schumann. "
   "Las víctimas quedaron marcadas para siempre, si sobrevivían.", M,
   bg='barracones',
   html='<div class="ov center"><div class="h3 in" data-cue="no estaba solo">No estaba solo</div><div class="h2 in tw" data-cue="carl clauberg" style="margin-top:20px">Clauberg · Schumann</div>'
        '<div class="h3 red in" data-cue="esterilizacion">Esterilizaciones forzadas</div></div>', shade=True)
sc("Para su trabajo obligaba a ayudarle a médicos que también eran presos. Uno de ellos, el patólogo judío húngaro Miklós Nyiszli, tuvo que hacer autopsias para él. "
   "Sobrevivió y escribió un libro estremecedor sobre lo que vio. Fue uno de los primeros testimonios sobre Mengele.", I,
   bg='barracones',
   html='<div class="ov left"><div class="h3 in" data-cue="medicos que tambien eran presos">Médicos presos, obligados</div><div class="h2 in tw" data-cue="miklos nyiszli" style="margin-top:20px">Miklós Nyiszli</div>'
        '<div class="h3 amber in" data-cue="escribio un libro" style="margin-top:20px">Su libro, uno de los primeros testimonios</div></div>', shade=True)

# ======================= EL CAMPO GITANO =======================
sc("Mengele era además el médico jefe del llamado «campo familiar gitano» de Birkenau, donde estaban encerradas familias enteras de gitanos sinti y romaníes de toda Europa. "
   "Allí vivían niños, que morían en masa por el hambre y las enfermedades.", I,
   bg='barracones',
   html='<div class="ov left"><div class="h2 in tw" data-cue="campo familiar gitano">El «campo gitano»</div><div class="h3 in" data-cue="sinti y romanies">Familias sinti y romaníes</div>'
        '<div class="h3 red in" data-cue="morian en masa" style="margin-top:30px">Niños que morían en masa</div></div>', shade=True)
sc("La noche del 2 al 3 de agosto de 1944, las SS vaciaron ese campo. Unas 4.300 personas, sobre todo mujeres, niños y ancianos, fueron asesinadas en las cámaras de gas. "
   "Según varios testimonios, Mengele participó en la operación. Hoy el 2 de agosto es el día de recuerdo del genocidio del pueblo gitano.", M,
   bg='barracones',
   html='<div class="ov center"><div class="date in" data-cue="la noche del 2 al 3 de agosto">2-3 de agosto de 1944</div><div class="big red in" data-cue="unas 4.300" style="margin-top:20px">≈ 4.300</div>'
        '<div class="h3 in" data-cue="unas 4.300">sinti y romaníes asesinados</div><div class="h3 amber in" data-cue="dia de recuerdo" style="margin-top:20px">2 de agosto: día de recuerdo</div></div>', shade=True)

# ======================= LA HUIDA =======================
sc("En enero de 1945, el Ejército Rojo se acercaba. El 17 de enero, diez días antes de la liberación de Auschwitz, Mengele se marchó. "
   "Se llevó consigo sus notas y sus informes.", T,
   bg='nieve',
   html='<div class="ov left"><div class="date in" data-cue="el 17 de enero">17 de enero de 1945</div><div class="h2 in tw" data-cue="se marcho">Mengele huye</div>'
        '<div class="h3 red in" data-cue="sus notas" style="margin-top:30px">Se lleva sus notas</div></div>', shade=True)
sc("Al final de la guerra lo capturaron los estadounidenses. Estuvo en un campo de prisioneros… y lo dejaron ir. No sabían quién era: estaba registrado con su nombre real, "
   "pero las listas de criminales buscados todavía no circulaban bien, y no tenía el tatuaje con el grupo sanguíneo que llevaban muchos hombres de las SS.", I,
   bg='prisioneros',
   html='<div class="ov left"><div class="h3 in" data-cue="lo capturaron los estadounidenses">Capturado por EE. UU.</div><div class="h2 red in tw" data-cue="lo dejaron ir" style="margin-top:20px">Y lo dejaron ir</div>'
        '<div class="h3 in" data-cue="el tatuaje" style="margin-top:20px">Sin el tatuaje de las SS</div></div>', shade=True)
sc("Durante casi cuatro años vivió escondido en una granja de Baviera, trabajando como mozo con un nombre falso, Fritz Hollmann. "
   "Mientras tanto, en Núremberg, otros médicos nazis eran juzgados. Su nombre apareció varias veces en los testimonios.", I,
   bg='granja',
   html='<div class="ov left"><div class="h3 in" data-cue="una granja de baviera">Una granja en Baviera</div><div class="q in" data-cue="fritz hollmann" style="margin-top:20px">«Fritz Hollmann»</div>'
        '<div class="h3 red in" data-cue="otros medicos nazis" style="margin-top:30px">Mientras, en Núremberg…</div></div>', shade=True)

# ======================= EL JUICIO DE LOS MÉDICOS =======================
sc("Entre 1946 y 1947, en Núremberg, los estadounidenses juzgaron a 23 acusados por los crímenes médicos nazis: experimentos con presos, eutanasia de discapacitados, esterilizaciones forzosas. "
   "Siete de ellos fueron condenados a muerte y ahorcados.", T,
   bg='juicio',
   html='<div class="ov left"><div class="date in" data-cue="entre 1946 y 1947">1946-1947 · Núremberg</div><div class="h2 in tw" data-cue="23 acusados">El juicio de los médicos</div>'
        '<div class="h3 in" data-cue="experimentos con presos" style="margin-top:20px">Experimentos · eutanasia · esterilizaciones</div><div class="h3 red in" data-cue="siete de ellos">7 ahorcados</div></div>', shade=True)
sc("De aquel juicio salió el Código de Núremberg: diez principios que todavía hoy rigen la investigación con personas. El primero dice que el consentimiento voluntario del sujeto "
   "es absolutamente esencial. Nació de los crímenes de hombres como Mengele.", I,
   bg='juicio',
   html='<div class="ov center"><div class="h2 in tw" data-cue="el codigo de nuremberg">El Código de Núremberg</div><div class="h3 in" data-cue="diez principios" style="margin-top:20px">10 principios</div>'
        '<div class="q amber in" data-cue="consentimiento voluntario" style="margin-top:20px">«El consentimiento voluntario es esencial»</div></div>')

# ======================= ARGENTINA =======================
sc("En 1949, con ayuda de una red que ayudaba a huir a los nazis, Mengele cruzó los Alpes hasta Italia. En Génova consiguió un pasaporte de la Cruz Roja con un nombre falso, Helmut Gregor, "
   "y embarcó hacia Argentina.", T,
   bg='barco',
   html='<div class="ov left"><div class="date in" data-cue="en 1949">1949</div><div class="h3 in" data-cue="cruzo los alpes">Los Alpes → Italia</div>'
        '<div class="q in" data-cue="helmut gregor" style="margin-top:20px">«Helmut Gregor»</div><div class="h2 in tw" data-cue="hacia argentina">Rumbo a Argentina</div></div>', shade=True)
sc("La Argentina de Perón acogió a miles de alemanes, y entre ellos a decenas de criminales nazis. Mengele vivió en Buenos Aires con bastante comodidad. "
   "Su familia le enviaba dinero y llegó a ser socio de una empresa farmacéutica.", I,
   bg='buenosaires',
   html='<div class="ov left"><div class="h2 in tw" data-cue="la argentina de peron">La Argentina de Perón</div><div class="h3 in" data-cue="decenas de criminales nazis">Decenas de criminales nazis</div>'
        '<div class="h3 in" data-cue="su familia le enviaba dinero" style="margin-top:20px">Dinero de la familia · negocios</div></div>', shade=True)
sc("Se sentía tan seguro que en 1956 recuperó su nombre verdadero. Viajó a Europa, se encontró con su hijo Rolf, al que presentaron como un «tío», y se casó con la viuda de su hermano. "
   "Nadie lo molestó.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en 1956">1956</div><div class="h2 in tw" data-cue="su nombre verdadero">Recupera su nombre</div>'
        '<div class="h3 in" data-cue="su hijo rolf" style="margin-top:20px">Ve a su hijo Rolf</div><div class="h3 red in" data-cue="nadie lo molesto">Nadie lo molesta</div></div>')

# ======================= LA CAZA =======================
sc("Todo cambió a finales de los años cincuenta. En Alemania, un fiscal se empeñó en buscarlo y en 1959 se dictó una orden de detención. "
   "Mengele huyó a Paraguay, gobernado por el dictador Alfredo Stroessner, de origen alemán, y consiguió la nacionalidad paraguaya.", T,
   bg='mapa',
   html='<div class="ov left"><div class="date in" data-cue="en 1959">1959</div><div class="h3 in" data-cue="una orden de detencion">Orden de detención</div>'
        '<div class="h2 in tw" data-cue="huyo a paraguay" style="margin-top:20px">Huye a Paraguay</div><div class="h3 in" data-cue="alfredo stroessner">Stroessner</div></div>', shade=True)
sc("En mayo de 1960, agentes israelíes secuestraron en Buenos Aires a Adolf Eichmann y lo llevaron a juicio en Jerusalén. Mengele estaba en la lista. "
   "Según contaron después los propios agentes, llegaron a buscarlo en Buenos Aires durante esa misma operación, pero ya se había ido.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en mayo de 1960">Mayo de 1960</div><div class="h3 in" data-cue="adolf eichmann">Capturan a Eichmann</div>'
        '<div class="h2 red in tw" data-cue="ya se habia ido" style="margin-top:30px">Mengele ya se había ido</div></div>')
sc("Aterrorizado, Mengele se escondió en Brasil. Vivió en granjas del interior con un matrimonio de inmigrantes húngaros, y después en las afueras de São Paulo. "
   "Se volvió paranoico: tenía perros, una torre de vigilancia y miedo de cada desconocido.", I,
   bg='brasil',
   html='<div class="ov left"><div class="h2 in tw" data-cue="se escondio en brasil">Brasil</div><div class="h3 in" data-cue="granjas del interior">Granjas · afueras de São Paulo</div>'
        '<div class="h3 red in" data-cue="paranoico" style="margin-top:30px">Paranoico</div></div>', shade=True)
sc("Mientras tanto, el mundo creía que vivía en Paraguay, protegido por el régimen, rodeado de guardaespaldas. Los cazadores de nazis, como Simon Wiesenthal, "
   "lo situaban una y otra vez en la selva paraguaya. Pero se equivocaban.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="vivia en paraguay">«Vive en Paraguay»</div><div class="h2 in tw" data-cue="simon wiesenthal" style="margin-top:20px">Simon Wiesenthal</div>'
        '<div class="h3 red in" data-cue="se equivocaban" style="margin-top:20px">Se equivocaban</div></div>')
sc("En 1978, Hollywood estrenó «Los niños del Brasil», una película en la que un Mengele de ficción, escondido en Sudamérica, intentaba crear clones de Hitler. "
   "El verdadero Mengele vivía entonces a pocos kilómetros de São Paulo. Murió unos meses después del estreno.", I,
   bg='brasil',
   html='<div class="ov left"><div class="date in" data-cue="en 1978">1978</div><div class="h2 in tw" data-cue="los ninos del brasil">«Los niños del Brasil»</div>'
        '<div class="h3 red in" data-cue="el verdadero mengele" style="margin-top:30px">El verdadero, a pocos km de São Paulo</div></div>', shade=True)
sc("En Brasil vivió sus últimos años como un hombre solo y amargado, con el nombre de Wolfgang Gerhard, un austriaco que le había cedido su documentación. "
   "Su familia, en Alemania, seguía enviándole dinero y sabía perfectamente dónde estaba. Un viejo amigo de Günzburg hacía de intermediario con las cartas.", M,
   bg='brasil',
   html='<div class="ov left"><div class="q in" data-cue="wolfgang gerhard">«Wolfgang Gerhard»</div><div class="h3 in" data-cue="solo y amargado" style="margin-top:20px">Solo y amargado</div>'
        '<div class="h3 red in" data-cue="sabia perfectamente" style="margin-top:20px">Su familia lo sabía</div></div>', shade=True)

# ======================= EL HIJO =======================
sc("En 1977, su hijo Rolf viajó a Brasil para verlo y preguntarle por Auschwitz. Pasó unos días con él. Años después contó lo que encontró: "
   "un hombre que no se arrepentía de nada, que decía que no había hecho daño a nadie y que solo había cumplido su deber.", M,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en 1977">1977</div><div class="h2 in tw" data-cue="su hijo rolf">Su hijo Rolf</div>'
        '<div class="h3 red in" data-cue="no se arrepentia de nada" style="margin-top:30px">No se arrepentía de nada</div></div>')
sc("Rolf no lo denunció. Más tarde dijo que no fue capaz de entregar a su propio padre. Pero se cambió el apellido, y condenó públicamente lo que había hecho. "
   "Dos años después de aquella visita, Mengele murió en la playa de Bertioga.", M,
   bg='playa',
   html='<div class="ov left"><div class="h3 in" data-cue="no lo denuncio">No lo denunció</div><div class="h3 in" data-cue="se cambio el apellido">Se cambió el apellido</div>'
        '<div class="date in" data-cue="murio en la playa de bertioga" style="margin-top:30px">1979 · Bertioga</div></div>', shade=True)

# ======================= 1985 =======================
sc("Durante seis años, nadie fuera de su círculo supo que había muerto. En 1985, al cumplirse 40 años de la liberación de Auschwitz, la presión fue enorme. "
   "Estados Unidos, Israel y Alemania Occidental pusieron en marcha una búsqueda conjunta y se ofrecieron millones de dólares de recompensa.", I,
   bg='prensa',
   html='<div class="ov left"><div class="date in" data-cue="en 1985">1985</div><div class="h2 in tw" data-cue="una busqueda conjunta">Búsqueda conjunta</div>'
        '<div class="h3 in" data-cue="estados unidos, israel">EE. UU. · Israel · Alemania</div><div class="h3 amber in" data-cue="millones de dolares">Millones de recompensa</div></div>', shade=True)
sc("La pista llegó desde Alemania: la policía encontró cartas de Brasil en casa de un amigo de la familia. En junio de 1985 se exhumó en Embu, cerca de São Paulo, "
   "la tumba de Wolfgang Gerhard ante cámaras de todo el mundo.", T,
   bg='exhumacion',
   html='<div class="ov left"><div class="h3 in" data-cue="cartas de brasil">Cartas de Brasil</div><div class="date in" data-cue="en junio de 1985" style="margin-top:20px">Junio de 1985 · Embu</div>'
        '<div class="h2 in tw" data-cue="se exhumo">La exhumación</div></div>', shade=True)
sc("Los forenses estudiaron los huesos, los dientes, una antigua fractura. Todo encajaba con Mengele. En 1992, una prueba de ADN comparada con la sangre de su hijo lo confirmó sin dudas. "
   "El ángel de la muerte llevaba años muerto. Nunca fue juzgado.", M,
   bg='exhumacion',
   html='<div class="ov center"><div class="h3 in" data-cue="los forenses">Forenses</div><div class="date in" data-cue="en 1992" style="margin-top:20px">1992 · ADN</div>'
        '<div class="h1 red in tw" data-cue="nunca fue juzgado" style="margin-top:20px">Nunca fue juzgado</div></div>', shade=True)

# ======================= LAS VÍCTIMAS =======================
sc("Pero esta historia no es solo la de Mengele. Es sobre todo la de sus víctimas, que cargaron toda su vida con lo que él les hizo. Una de ellas era una niña rumana de diez años, Eva Mozes, "
   "que llegó a Auschwitz en 1944 con su hermana gemela, Miriam.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="sus victimas">Las víctimas</div><div class="h2 in tw" data-cue="eva mozes" style="margin-top:20px">Eva y Miriam Mozes</div>'
        '<div class="h3 in" data-cue="diez anos">10 años · gemelas</div></div>')
sc("En la rampa las separaron de sus padres y de sus dos hermanas mayores. Nunca volvieron a verlas. "
   "Eva enfermó gravemente tras una inyección. Mengele dijo, riéndose, que solo le quedaban dos semanas de vida. Ella se juró sobrevivir.", M,
   bg='ninos',
   html='<div class="ov center"><div class="h3 in" data-cue="las separaron">Separadas de su familia</div>'
        '<div class="q red in" data-cue="dos semanas de vida" style="margin-top:30px">«Dos semanas de vida»</div><div class="h3 in" data-cue="se juro sobrevivir">Se juró sobrevivir</div></div>')
sc("Las dos gemelas sobrevivieron hasta la liberación. Hay una película soviética de aquellos días en la que se ve a un grupo de niños supervivientes mostrando los números tatuados en el brazo. "
   "Entre ellos están Eva y Miriam.", I,
   bg='ninos',
   html='<div class="ov center"><div class="h2 in tw" data-cue="sobrevivieron">Sobrevivieron</div><div class="h3 in" data-cue="los numeros tatuados" style="margin-top:20px">Los números en el brazo</div></div>', shade=True)
sc("Hasta su muerte, Mengele siguió escribiendo cartas y diarios en los que defendía la «higiene racial» y se quejaba de su mala suerte. "
   "Nunca mostró compasión por nadie, ni por los niños de los que se había servido. Solo por sí mismo.", M,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="cartas y diarios">Cartas y diarios</div><div class="h3 in" data-cue="en los que defendia">Defendía la «higiene racial»</div>'
        '<div class="h2 red in tw" data-cue="solo por si mismo" style="margin-top:30px">Compasión solo por sí mismo</div></div>')
sc("Miriam murió en 1993 de una enfermedad de riñón que probablemente arrastraba desde los experimentos. Eva fundó en Estados Unidos un museo y una asociación para buscar a otros gemelos supervivientes, "
   "y dedicó su vida a contar lo que había pasado.", M,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="miriam murio en 1993">Miriam · muere en 1993</div><div class="h2 in tw" data-cue="eva fundo" style="margin-top:20px">Eva funda un museo</div>'
        '<div class="h3 in" data-cue="contar lo que habia pasado">Contar lo que pasó</div></div>')
sc("En 1995, en Auschwitz, Eva leyó una declaración en la que perdonaba a Mengele. Fue muy discutida, incluso entre otros supervivientes. "
   "Ella explicaba que perdonar no era olvidar ni justificar, sino dejar de ser una víctima. Murió en 2019, durante una visita a Auschwitz con estudiantes.", M,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en 1995">1995 · Auschwitz</div><div class="h2 in tw" data-cue="perdonaba a mengele">Perdona a Mengele</div>'
        '<div class="q in" data-cue="perdonar no era olvidar" style="margin-top:20px">«Perdonar no es olvidar»</div><div class="h3 dim in" data-cue="murio en 2019">Muere en 2019</div></div>')
sc("Aquel mismo día, en Auschwitz, la acompañaba un antiguo médico de las SS del campo, Hans Münch, que había sido absuelto tras la guerra. "
   "Münch firmó un documento en el que confirmaba la existencia de las cámaras de gas, para responder a quienes negaban el Holocausto.", I,
   bg='ninos',
   html='<div class="ov left"><div class="h2 in tw" data-cue="hans munch">Hans Münch</div><div class="h3 in" data-cue="absuelto">Médico de las SS · absuelto</div>'
        '<div class="h3 amber in" data-cue="confirmaba la existencia" style="margin-top:30px">Confirma las cámaras de gas</div></div>', shade=True)

# ======================= LOS QUE QUEDARON IMPUNES =======================
sc("Mengele no fue una excepción. Su mentor, Otmar von Verschuer, nunca fue juzgado. Después de la guerra siguió siendo profesor universitario de genética en Alemania hasta su jubilación. "
   "Muchos médicos que habían participado en los crímenes siguieron ejerciendo como si nada.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="otmar von verschuer">Verschuer</div><div class="h3 in" data-cue="nunca fue juzgado">Nunca juzgado</div>'
        '<div class="h3 red in" data-cue="profesor universitario" style="margin-top:30px">Siguió de catedrático</div></div>')
sc("Entre 1963 y 1965 se celebró en Frankfurt el gran juicio de Auschwitz contra 22 acusados. Mengele estaba en la lista de buscados, pero su silla estuvo vacía. "
   "Su familia, mientras tanto, siguió dirigiendo la fábrica de Günzburg.", I,
   bg='juicio',
   html='<div class="ov left"><div class="date in" data-cue="entre 1963 y 1965">1963-1965 · Frankfurt</div><div class="h2 in tw" data-cue="el gran juicio de auschwitz">El juicio de Auschwitz</div>'
        '<div class="h3 red in" data-cue="su silla estuvo vacia" style="margin-top:30px">Su silla, vacía</div></div>', shade=True)
sc("Hoy, los huesos de Mengele no reposan en ninguna tumba. Nadie de su familia los reclamó. Durante años se guardaron en un instituto forense de São Paulo, "
   "donde se usan para enseñar a los estudiantes de medicina a identificar restos humanos.", M,
   bg='brasil',
   html='<div class="ov center"><div class="h3 in" data-cue="no reposan en ninguna tumba">Sin tumba</div><div class="h3 in" data-cue="nadie de su familia">Nadie los reclamó</div>'
        '<div class="h2 amber in tw" data-cue="ensenar a los estudiantes" style="margin-top:30px">Hoy enseñan a estudiantes de medicina</div></div>', shade=True)

# ======================= CIERRE =======================
sc("Mengele murió libre. Esa es la parte más amarga de esta historia. Pero su nombre quedó unido para siempre a lo peor de la medicina, "
   "y gracias a víctimas como Eva sabemos lo que hizo y por qué nunca debe repetirse.", M,
   bg='rampa',
   html='<div class="ov center"><div class="h2 red in tw" data-cue="murio libre">Murió libre</div>'
        '<div class="h3 in" data-cue="gracias a victimas como eva" style="margin-top:30px">Gracias a sus víctimas, sabemos</div></div>')
sc("Porque la ciencia sin conciencia no es progreso. Es solo otra forma de crueldad.", M,
   bg='rampa',
   html='<div class="ov center"><div class="q in" data-cue="la ciencia sin conciencia">La ciencia sin conciencia no es progreso.<br>Es solo otra forma de crueldad.</div></div>')
sc("En el próximo capítulo volvemos a Auschwitz, al 27 de enero de 1945: qué encontraron los soldados soviéticos cuando abrieron las puertas del campo. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿crees que se puede perdonar algo así?", M,
   bg='ninos',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">La liberación de Auschwitz</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: USHMM, Memorial y Museo de Auschwitz-Birkenau, CIA (archivos desclasificados), Departamento de Justicia de EE. UU. (informe de 1992), Museo CANDLES (Eva Mozes Kor). '
        'Imágenes: Memorial de Auschwitz, USHMM, NARA y Wikimedia Commons (créditos en la descripción).</div></div>')

def mv(what, after):
    a = next(x for x in S if x['say'].startswith(what)); S.remove(a)
    j = next(i for i, x in enumerate(S) if x['say'].startswith(after)); S.insert(j + 1, a)
mv('Hasta su muerte, Mengele siguió escribiendo', 'En Brasil vivió sus últimos años')

spec = dict(title='Mengele', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/rampa.jpg', 'fy': 0.5, 'face': {'img': 'personas/mengele.jpg', 'fx': 0.5, 'fy': 0.25, 'zoom': 1.8, 'w': 40}, 'l1': 'Murió', 'l2': 'libre'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
