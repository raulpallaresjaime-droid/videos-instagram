# Genera spec.json del episodio 13 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Enfoque crítico (norma de Raúl): explicar cómo funcionaba la SS para entender cómo se fabricaban verdugos, nunca glorificarla.
# Nada de propaganda sin contexto: las imágenes de desfiles salen de «Why We Fight» (EE. UU.) y siempre con la explicación.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'dachau'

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
sc("Lüneburg, Alemania, julio de 2015. Un anciano de 94 años escucha la sentencia. Se llama Oskar Gröning y en 1942, con 21 años, fue destinado a Auschwitz. "
   "Nunca mató a nadie con sus manos. Contaba el dinero que se robaba a los deportados. El tribunal lo condena como cómplice de 300.000 asesinatos.", T,
   bg='juicio', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">Lüneburg · 15 de julio de 2015</div><div class="big in" data-t="0.3" style="font-size:180px">94 años</div>'
        '<div class="h2 red in tw" data-cue="300.000" style="margin-top:20px">Cómplice de 300.000 asesinatos</div></div>')
sc("¿Cómo un chico normal, que trabajaba en un banco, acaba siendo una pieza de Auschwitz? Esta es la historia de las SS por dentro. "
   "Cómo una organización convertía a jóvenes corrientes en verdugos.", M,
   bg='juicio', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 13</div>'
        '<div class="h1 in" data-cue="las ss por dentro">Las SS por dentro</div>'
        '<div class="date in" data-cue="jovenes corrientes" style="margin-top:30px">Cómo se fabricaba un verdugo</div></div>')

# ======================= ORIGEN =======================
sc("Las SS nacieron en 1925 como algo pequeño: un grupo de guardaespaldas para proteger a Hitler en los mítines. Su nombre lo dice: Schutzstaffel, escuadrón de protección. "
   "En enero de 1929, cuando Hitler puso al frente a Heinrich Himmler, tenían unos 280 miembros.", I,
   bg='origen',
   html='<div class="ov left"><div class="date in" data-cue="en 1925">1925</div><div class="h2 in tw" data-cue="guardaespaldas">Guardaespaldas de Hitler</div>'
        '<div class="h3 in" data-cue="schutzstaffel">Schutzstaffel · «escuadrón de protección»</div><div class="big in" data-cue="unos 280" style="margin-top:20px">280</div></div>', shade=True)
sc("Himmler era un ingeniero agrónomo que había tenido una granja de pollos. Tímido, con gafas, nada parecido al guerrero que admiraba. "
   "Pero tenía una obsesión: la raza. Y quería convertir a las SS en la élite racial de Alemania.", I,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="himmler">Heinrich<br>Himmler</div><div class="h3 in" data-cue="ingeniero agronomo">Agrónomo · granja de pollos</div>'
        '<div class="h2 red in tw" data-cue="la raza" style="margin-top:30px">Obsesión: la raza</div></div>')
sc("Creció muy deprisa. Cuando los nazis llegaron al poder, en 1933, las SS ya tenían más de 52.000 miembros. Al empezar la guerra, en 1939, eran más de 200.000. "
   "Y se habían quedado con la policía, la Gestapo y los campos de concentración.", T,
   bg='origen',
   html=timeline([('1929', '280', 'unos 280'), ('1933', '+52.000', 'mas de 52.000'), ('1939', '+200.000', 'mas de 200.000')], title='Miembros de las SS').replace('data-cue="unos 280"', 'data-t="0.4"'))
sc("El momento clave llegó la noche del 30 de junio de 1934, la llamada Noche de los Cuchillos Largos. Hitler ordenó eliminar a los jefes de las SA, la otra milicia del partido, "
   "que se había vuelto demasiado poderosa. Los encargados de detenerlos y fusilarlos fueron, sobre todo, hombres de las SS.", T,
   bg='origen',
   html='<div class="ov left"><div class="date in" data-cue="la noche del 30 de junio de 1934">30 de junio de 1934</div><div class="h2 in tw" data-cue="cuchillos largos">La Noche de los Cuchillos Largos</div>'
        '<div class="h3 red in" data-cue="hombres de las ss" style="margin-top:30px">Los verdugos: las SS</div></div>', shade=True)
sc("Murieron al menos 85 personas, entre ellas Ernst Röhm, jefe de las SA y antiguo amigo de Hitler. Como premio, las SS dejaron de depender de las SA. "
   "Habían demostrado lo que Hitler más valoraba: que matarían a quien él señalara, incluso a sus propios camaradas.", T,
   bg='origen',
   html='<div class="ov center"><div class="big red in" data-cue="al menos 85">+85</div><div class="h3 in" data-cue="ernst rohm">Entre ellos, Ernst Röhm</div>'
        '<div class="h2 in tw" data-cue="matarian a quien el senalara" style="margin-top:30px">Matarían a quien él señalara</div></div>')

# ======================= LA SELECCIÓN =======================
sc("Para entrar no bastaba con querer. Había que demostrar con documentos que no tenías antepasados judíos desde el año 1800. Los oficiales, desde 1750. "
   "Himmler quería una «sangre limpia» de siglos, como si fueran caballos de raza.", I,
   bg='documentos',
   html='<div class="ov left"><div class="h3 in" data-cue="demostrar con documentos">Prueba de ascendencia</div><div class="big in" data-cue="desde el ano 1800">1800</div>'
        '<div class="h3 in" data-cue="desde 1750">Oficiales: desde 1750</div><div class="h3 red in" data-cue="sangre limpia" style="margin-top:20px">«Sangre limpia»</div></div>', shade=True)
sc("Había también requisitos físicos: estatura, aspecto, salud. En la práctica se cumplían a medias. Según los estudios sobre las SS, más de la mitad de sus miembros no los cumplía. "
   "Lo importante no era el cuerpo, sino la idea: sentirse parte de algo superior.", I,
   bg='documentos',
   html='<div class="ov center"><div class="h3 in" data-cue="estatura">Estatura · aspecto · salud</div><div class="h3 dim in" data-cue="a medias">Se cumplían a medias</div>'
        '<div class="h2 red in tw" data-cue="algo superior" style="margin-top:30px">Sentirse superior</div></div>')
sc("Incluso la vida privada era de las SS. Para casarse, un miembro necesitaba permiso de una oficina racial, que examinaba a la novia y a su familia. "
   "Y en 1935 Himmler creó el Lebensborn, unas casas para que nacieran hijos «racialmente valiosos», también de madres solteras.", I,
   bg='documentos',
   html='<div class="ov left"><div class="h3 in" data-cue="para casarse">Para casarse: permiso racial</div><div class="date in" data-cue="en 1935" style="margin-top:20px">1935</div>'
        '<div class="h2 in tw" data-cue="lebensborn">Lebensborn</div><div class="h3 red in" data-cue="racialmente valiosos">«Hijos racialmente valiosos»</div></div>', shade=True)

# ======================= QUIÉNES ENTRABAN =======================
sc("¿Y quién quería entrar? Aquí está la primera sorpresa. Muchos no eran matones sin estudios. Había abogados, médicos, economistas, hijos de familias de clase media. "
   "Las SS ofrecían prestigio, un uniforme impecable y, sobre todo, una carrera.", I,
   bg='origen',
   html='<div class="ov center"><div class="h3 dim in" data-cue="quien queria entrar">¿Quién entraba?</div><div class="h3 in" data-cue="abogados">Abogados · médicos · economistas</div>'
        '<div class="h2 in tw" data-cue="prestigio" style="margin-top:30px">Prestigio · uniforme · carrera</div></div>')
sc("En una Alemania golpeada por la crisis y el paro, ser de las SS abría puertas. Muchos jóvenes entraron por ambición, por sentirse importantes o porque sus amigos ya estaban dentro. "
   "No hacía falta odiar para entrar. El odio llegaba después.", T,
   bg='origen',
   html='<div class="ov left"><div class="h3 in" data-cue="la crisis y el paro">Crisis · paro</div><div class="h3 in" data-cue="por ambicion">Ambición · importancia · amigos</div>'
        '<div class="h2 red in tw" data-cue="el odio llegaba despues" style="margin-top:30px">El odio llegaba después</div></div>', shade=True)
sc("Oskar Gröning es un buen ejemplo. Era empleado de banca. En 1940, con 19 años, se presentó voluntario a la Waffen-SS, la rama militar. "
   "Le atraía la disciplina y el uniforme. Contó después que creía estar uniéndose a lo mejor de Alemania.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="oskar groning">Oskar Gröning</div><div class="h3 in" data-cue="empleado de banca">Empleado de banca</div>'
        '<div class="date in" data-cue="en 1940" style="margin-top:20px">1940 · 19 años · voluntario</div></div>')

# ======================= EL ADOCTRINAMIENTO =======================
sc("Una vez dentro empezaba el adoctrinamiento. Las SS tenían clases de lo que llamaban «formación ideológica». Se repetía siempre la misma idea: "
   "el mundo era una lucha a muerte entre razas, y los judíos eran un enemigo mortal, no personas.", T,
   bg='aula',
   html='<div class="ov center"><div class="h3 in" data-cue="formacion ideologica">«Formación ideológica»</div><div class="h2 in tw" data-cue="una lucha a muerte" style="margin-top:20px">Una lucha a muerte entre razas</div>'
        '<div class="h3 red in" data-cue="no personas" style="margin-top:20px">El enemigo «no era persona»</div></div>')
sc("Las palabras importaban. Al enemigo se le llamaba parásito, plaga, infección. Si alguien es una plaga, eliminarlo no parece un crimen, sino una limpieza. "
   "Ese lenguaje preparaba la mente antes que las manos.", T,
   bg='aula',
   html='<div class="ov center"><div class="h3 in" data-cue="parasito">«Parásito» · «plaga» · «infección»</div>'
        '<div class="h2 red in tw" data-cue="preparaba la mente" style="margin-top:30px">Primero la mente, después las manos</div></div>')
sc("Cada miembro juraba obediencia personal a Hitler. Y el lema de las SS hablaba de honor y lealtad. Pero en la práctica, lealtad significaba una cosa: "
   "obedecer sin preguntar. La conciencia propia quedaba sustituida por las órdenes.", I,
   bg='aula',
   html='<div class="ov left"><div class="h3 in" data-cue="juraba obediencia">Juramento personal a Hitler</div><div class="h2 in tw" data-cue="obedecer sin preguntar" style="margin-top:20px">Obedecer sin preguntar</div>'
        '<div class="h3 red in" data-cue="la conciencia" style="margin-top:20px">La conciencia, sustituida</div></div>', shade=True)
sc("Y se cultivaba un valor por encima de todos: la «dureza». Ser duro con uno mismo y, sobre todo, con los demás. La compasión se presentaba como debilidad. "
   "Un buen hombre de las SS no dudaba.", T,
   bg='aula',
   html='<div class="ov center"><div class="h1 red in tw" data-cue="dureza">«Dureza»</div><div class="h3 in" data-cue="la compasion" style="margin-top:30px">La compasión, como debilidad</div></div>')

# ======================= LA ESCUELA DE DACHAU =======================
sc("¿Dónde se aprendía la dureza de verdad? En Dachau, el primer campo de concentración, abierto en 1933. Allí un comandante llamado Theodor Eicke "
   "creó un sistema de normas y castigos que se copió en todos los demás campos.", T,
   bg='dachau',
   html='<div class="ov left"><div class="h2 in tw" data-cue="en dachau">Dachau · 1933</div><div class="h3 in" data-cue="theodor eicke">Theodor Eicke</div>'
        '<div class="h3 red in" data-cue="se copio en todos" style="margin-top:30px">El modelo de todos los campos</div></div>', shade=True)
sc("Desde 1935, Dachau fue también el centro de formación de los guardias. Los vigilantes aprendían a ver a los presos como enemigos peligrosos. "
   "Cualquier gesto de humanidad con un preso podía costarle a un guardia el desprecio de sus compañeros o el castigo.", T,
   bg='dachau',
   html='<div class="ov center"><div class="date in" data-cue="desde 1935">Desde 1935</div><div class="h2 in tw" data-cue="centro de formacion">Escuela de guardias</div>'
        '<div class="h3 red in" data-cue="gesto de humanidad" style="margin-top:30px">La humanidad, castigada</div></div>', shade=True)
sc("De esa escuela salió mucha gente que luego dirigió el horror. Rudolf Höss, el futuro comandante de Auschwitz, empezó como guardia en Dachau en 1934. "
   "En sus memorias contó que allí aprendió que la compasión con los presos se veía como debilidad.", T,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="rudolf hoss">Rudolf Höss</div><div class="date in" data-cue="en 1934">Dachau · 1934</div>'
        '<div class="h3 red in" data-cue="se veia como debilidad" style="margin-top:30px">Compasión = debilidad</div></div>')
sc("Las unidades de guardia de los campos se llamaron desde 1936 «unidades de la calavera», por el símbolo de su gorra. "
   "Muchos de sus hombres pasaron después a otras unidades de las SS, y llevaron consigo lo aprendido en los campos.", I,
   bg='dachau',
   html='<div class="ov left"><div class="date in" data-cue="desde 1936">1936</div><div class="h2 in tw" data-cue="unidades de la calavera">Unidades de la calavera</div>'
        '<div class="h3 in" data-cue="lo aprendido" style="margin-top:30px">Lo aprendido en los campos viajó con ellos</div></div>', shade=True)
sc("Al empezar la guerra, con esos guardias de los campos se formó una división de combate, la Totenkopf, mandada por el propio Eicke. "
   "En mayo de 1940, en Francia, hombres de esa división asesinaron a 97 soldados británicos que se habían rendido, en la aldea de Le Paradis.", T,
   bg='guerra',
   html='<div class="ov left"><div class="h2 in tw" data-cue="la totenkopf">División Totenkopf</div><div class="date in" data-cue="en mayo de 1940">Mayo de 1940 · Le Paradis</div>'
        '<div class="big red in" data-cue="97 soldados britanicos" style="margin-top:20px">97</div><div class="h3 in" data-cue="se habian rendido">prisioneros británicos asesinados</div></div>', shade=True)

# ======================= ESCUELAS DE OFICIALES =======================
sc("Los futuros oficiales iban a escuelas especiales, como las de Bad Tölz y Brunswick. Allí aprendían táctica y mando, pero también ideología. "
   "Salían convencidos de que formaban una nueva aristocracia.", I,
   bg='escuela',
   html='<div class="ov left"><div class="h3 in" data-cue="bad tolz">Bad Tölz · Brunswick</div><div class="h3 in" data-cue="tactica y mando">Táctica · mando · ideología</div>'
        '<div class="h2 red in tw" data-cue="una nueva aristocracia" style="margin-top:30px">«Una nueva aristocracia»</div></div>', shade=True)
sc("Y el centro simbólico de todo era el castillo de Wewelsburg, que Himmler quería convertir en el corazón espiritual de las SS. "
   "Para reformarlo usó a presos de un campo de concentración construido al lado. Más de mil murieron.", M,
   bg='wewelsburg',
   html='<div class="ov left"><div class="h2 in tw" data-cue="wewelsburg">Wewelsburg</div><div class="h3 in" data-cue="presos de un campo">Reformado por presos</div>'
        '<div class="h3 red in" data-cue="mas de mil murieron" style="margin-top:30px">Más de mil muertos</div></div>', shade=True)
sc("Las SS eran también una gran empresa. Tenían canteras, fábricas de ladrillos y talleres, y alquilaban a los presos de los campos a empresas privadas. "
   "Para ellas, una persona encerrada era mano de obra gratuita, y su muerte, un simple dato en un registro.", I,
   bg='dachau',
   html='<div class="ov left"><div class="h3 in" data-cue="una gran empresa">Una gran empresa</div><div class="h3 in" data-cue="canteras">Canteras · ladrillos · talleres</div>'
        '<div class="h2 red in tw" data-cue="mano de obra gratuita" style="margin-top:30px">Mano de obra esclava</div></div>', shade=True)
sc("Y no solo hubo hombres. En los campos trabajaron como vigilantes unas 3.500 mujeres, formadas en el campo de Ravensbrück. "
   "Muchas eran jóvenes obreras que buscaban un sueldo mejor. Varias fueron después tan crueles como sus compañeros.", I,
   bg='dachau',
   html='<div class="ov left"><div class="big in" data-cue="unas 3.500 mujeres">≈ 3.500</div><div class="h3 in" data-cue="unas 3.500 mujeres">vigilantes mujeres</div>'
        '<div class="h3 in" data-cue="ravensbruck" style="margin-top:20px">Formadas en Ravensbrück</div><div class="h3 red in" data-cue="un sueldo mejor">Buscaban un sueldo mejor</div></div>', shade=True)

# ======================= LA GUERRA =======================
sc("Con la guerra, las SS se multiplicaron. Su rama militar, la Waffen-SS, pasó de unos pocos regimientos a decenas de divisiones. "
   "Al final eran cientos de miles de hombres, muchos ya reclutados a la fuerza o extranjeros.", T,
   bg='guerra',
   html='<div class="ov left"><div class="h2 in tw" data-cue="waffen-ss">Waffen-SS</div><div class="h3 in" data-cue="decenas de divisiones">De regimientos a divisiones</div>'
        '<div class="h3 red in" data-cue="cientos de miles" style="margin-top:30px">Cientos de miles de hombres</div></div>', shade=True)
sc("Tras la guerra, sus veteranos repitieron que eran soldados como los demás. Los hechos dicen otra cosa. Unidades de la Waffen-SS cometieron algunas de las peores matanzas de civiles "
   "y prisioneros de toda la guerra en el oeste.", I,
   bg='guerra',
   html='<div class="ov center"><div class="h3 dim in" data-cue="soldados como los demas">«Soldados como los demás»</div>'
        '<div class="h2 red in tw" data-cue="los hechos dicen otra cosa" style="margin-top:30px">Los hechos dicen otra cosa</div></div>')
sc("El 10 de junio de 1944, una compañía de la división Das Reich entró en el pueblo francés de Oradour-sur-Glane. Mató a 643 personas: "
   "los hombres en graneros, las mujeres y los niños en la iglesia. El pueblo sigue hoy en ruinas, tal como quedó.", M,
   bg='oradour',
   html='<div class="ov left"><div class="date in" data-cue="el 10 de junio de 1944">10 de junio de 1944</div><div class="h2 in tw" data-cue="oradour-sur-glane">Oradour-sur-Glane</div>'
        '<div class="big red in" data-cue="643 personas" style="margin-top:20px">643</div><div class="h3 in" data-cue="sigue hoy en ruinas">El pueblo, aún en ruinas</div></div>', shade=True)
sc("Y en diciembre de 1944, en Bélgica, cerca de Malmedy, una unidad de las SS ametralló en un campo nevado a más de 80 soldados estadounidenses que se habían rendido.", M,
   bg='malmedy',
   html='<div class="ov left"><div class="date in" data-cue="en diciembre de 1944">Diciembre de 1944</div><div class="h2 in tw" data-cue="malmedy">Malmedy</div>'
        '<div class="h3 red in" data-cue="mas de 80 soldados" style="margin-top:30px">+80 prisioneros asesinados</div></div>', shade=True)

# ======================= LOS EINSATZGRUPPEN =======================
sc("Pero el crimen más grande no se cometió en batalla. Detrás del frente del este iban los Einsatzgruppen, las unidades de matanza de las SS y la policía. "
   "Eran unos 3.000 hombres al principio, y asesinaron a cientos de miles de judíos en fosas junto a los pueblos.", T,
   bg='este',
   html='<div class="ov left"><div class="h2 in tw" data-cue="einsatzgruppen">Einsatzgruppen</div><div class="big in" data-cue="unos 3.000" style="margin-top:20px">≈ 3.000</div>'
        '<div class="h3 in" data-cue="unos 3.000">hombres al principio</div><div class="h3 red in" data-cue="cientos de miles">Cientos de miles de asesinados</div></div>', shade=True)
sc("¿Quién los mandaba? Muchos de sus jefes eran universitarios. Otto Ohlendorf, que dirigió una de las cuatro unidades, era economista. "
   "En su juicio, en 1947, reconoció tranquilamente que su grupo había matado a unas 90.000 personas.", T,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="otto ohlendorf">Otto Ohlendorf</div><div class="h3 in" data-cue="era economista">Economista</div>'
        '<div class="big red in" data-cue="unas 90.000" style="margin-top:20px">≈ 90.000</div><div class="h3 in" data-cue="unas 90.000">asesinados por su grupo</div></div>')
sc("En aquel juicio se sentaron 24 jefes de los Einsatzgruppen. Hubo 14 condenas a muerte. Pero solo cuatro se cumplieron, en 1951. "
   "Los demás vieron sus penas reducidas y casi todos estaban libres a finales de los años cincuenta.", I,
   bg='juicio',
   html='<div class="ov center"><div class="big in" data-cue="24 jefes">24</div><div class="h3 in" data-cue="24 jefes">acusados</div>'
        '<div class="h3 in" data-cue="14 condenas" style="margin-top:20px">14 condenas a muerte · 4 ejecutadas</div><div class="h3 red in" data-cue="casi todos estaban libres">Casi todos, libres en los años 50</div></div>', shade=True)
sc("Incluso Himmler sintió el peso de lo que ordenaba. En agosto de 1941, en Minsk, quiso ver un fusilamiento en persona. Según testigos, se mareó y tuvo que apartar la vista. "
   "Pero no paró la matanza. Pidió buscar métodos que fueran más llevaderos… para los que disparaban.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en agosto de 1941">Agosto de 1941 · Minsk</div><div class="h3 in" data-cue="se mareo">Himmler se marea</div>'
        '<div class="h2 red in tw" data-cue="para los que disparaban" style="margin-top:30px">«Más llevadero» para los verdugos</div></div>')
sc("De ahí salieron los camiones de gas y, después, las cámaras de gas de los campos de exterminio. A los tiradores se les daba además alcohol en abundancia. "
   "Todo el sistema estaba pensado para que los verdugos no se derrumbaran. Las víctimas nunca importaron.", M,
   bg='este',
   html='<div class="ov center"><div class="h3 in" data-cue="los camiones de gas">Camiones de gas → cámaras de gas</div><div class="h3 in" data-cue="alcohol en abundancia">Alcohol para los tiradores</div>'
        '<div class="h2 red in tw" data-cue="las victimas nunca importaron" style="margin-top:30px">Las víctimas nunca importaron</div></div>', shade=True)

# ======================= HOMBRES CORRIENTES =======================
sc("La pregunta más inquietante es otra. ¿Hacía falta ser de las SS, haber pasado años de adoctrinamiento, para matar? "
   "El historiador Christopher Browning estudió un caso que da una respuesta terrible.", I,
   bg='aula',
   html='<div class="ov center"><div class="h2 in tw" data-cue="hacia falta ser de las ss">¿Hacía falta ser de las SS?</div>'
        '<div class="h3 in" data-cue="christopher browning" style="margin-top:30px">Christopher Browning · «Aquellos hombres grises»</div></div>')
sc("El Batallón 101 de la Policía de Reserva no era de las SS. Eran unos 500 policías de Hamburgo, la mayoría padres de familia de mediana edad: obreros, oficinistas, comerciantes. "
   "Demasiado mayores para el ejército. Gente corriente.", I,
   bg='batallon',
   html='<div class="ov left"><div class="h2 in tw" data-cue="batallon 101">Batallón 101</div><div class="h3 in" data-cue="unos 500 policias">≈ 500 policías de Hamburgo</div>'
        '<div class="h3 in" data-cue="padres de familia">Padres de familia · mediana edad</div><div class="h3 red in" data-cue="gente corriente" style="margin-top:20px">Gente corriente</div></div>', shade=True)
sc("El 13 de julio de 1942, en el pueblo polaco de Józefów, recibieron su primera orden de matar: fusilar a los judíos del pueblo. "
   "Su comandante, el mayor Trapp, estaba tan afectado que les hizo una oferta: quien no se sintiera capaz, podía apartarse sin castigo.", T,
   bg='batallon',
   html='<div class="ov left"><div class="date in" data-cue="el 13 de julio de 1942">13 de julio de 1942</div><div class="h2 in tw" data-cue="jozefow">Józefów</div>'
        '<div class="h3 red in" data-cue="podia apartarse" style="margin-top:30px">«Quien no pueda, que se aparte»</div></div>', shade=True)
sc("Solo una pequeña minoría dio un paso al frente. Los demás se quedaron. Ese día fueron asesinados entre 1.300 y 1.500 judíos, muchos de ellos mujeres, ancianos y niños. "
   "En los meses siguientes, aquel batallón participó en el asesinato de decenas de miles de personas.", M,
   bg='batallon',
   html='<div class="ov center"><div class="h3 in" data-cue="una pequena minoria">Solo una pequeña minoría se apartó</div>'
        '<div class="big red in" data-cue="entre 1.300 y 1.500" style="margin-top:20px">1.300-1.500</div><div class="h3 in" data-cue="decenas de miles">Después: decenas de miles</div></div>')
sc("¿Por qué no se negaron? Browning encontró razones muy humanas. No querer parecer débiles delante de los compañeros. No dejarles el trabajo sucio a los demás. "
   "La costumbre: la primera vez cuesta, la décima ya no. Y la idea de que, si no lo hacían ellos, lo haría otro.", I,
   bg='aula',
   html='<div class="ov left"><div class="h3 in" data-cue="parecer debiles">No parecer débil</div><div class="h3 in" data-cue="no dejarles el trabajo sucio">No dejar el trabajo a otros</div>'
        '<div class="h3 in" data-cue="la costumbre">La costumbre</div><div class="h3 red in" data-cue="lo haria otro">«Si no, lo haría otro»</div></div>', shade=True)
sc("Y aquí está lo más importante. Los historiadores que han estudiado miles de juicios de posguerra no han encontrado ningún caso demostrado de un alemán fusilado "
   "por negarse a matar civiles. Quien se negaba podía ser trasladado o humillado. Pero se podía decir que no.", T,
   bg='juicio',
   html='<div class="ov center"><div class="h3 in" data-cue="miles de juicios">Miles de juicios estudiados</div>'
        '<div class="h2 red in tw" data-cue="ningun caso demostrado" style="margin-top:20px">Ningún fusilado por negarse</div>'
        '<div class="h1 in" data-cue="se podia decir que no" style="margin-top:30px">Se podía decir que no</div></div>')

# ======================= LA OBEDIENCIA =======================
sc("Años después, en 1961, un psicólogo de la universidad de Yale, Stanley Milgram, quiso saber hasta dónde obedece una persona normal. "
   "Pidió a voluntarios que dieran descargas eléctricas cada vez más fuertes a otra persona, que en realidad era un actor.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en 1961">1961 · Yale</div><div class="h2 in tw" data-cue="stanley milgram">Stanley Milgram</div>'
        '<div class="h3 in" data-cue="descargas electricas" style="margin-top:20px">Descargas eléctricas… falsas</div></div>')
sc("El resultado asustó al mundo. En su experimento más famoso, unas dos de cada tres personas llegaron hasta la descarga máxima, solo porque un hombre con bata les decía que siguieran. "
   "La obediencia a la autoridad es mucho más fuerte de lo que creemos.", T,
   bg='aula',
   html='<div class="ov center"><div class="big red in" data-cue="dos de cada tres">2 de 3</div><div class="h3 in" data-cue="la descarga maxima">llegaron a la descarga máxima</div>'
        '<div class="h2 in tw" data-cue="la obediencia a la autoridad" style="margin-top:30px">El poder de la obediencia</div></div>')

# ======================= HIMMLER EN POSEN =======================
sc("Las SS sabían perfectamente lo que hacían. El 4 de octubre de 1943, en la ciudad polaca de Poznan, Himmler habló durante horas ante sus generales. "
   "El discurso se grabó y se conservó.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 4 de octubre de 1943">4 de octubre de 1943 · Poznan</div><div class="h2 in tw" data-cue="himmler hablo">Himmler habla a sus generales</div>'
        '<div class="h3 amber in" data-cue="se grabo" style="margin-top:30px">El discurso se grabó</div></div>')
sc("Habló abiertamente del exterminio de los judíos. Dijo que haber visto montones de cadáveres y haber seguido siendo «decentes» los había hecho duros. "
   "Y lo llamó una página gloriosa de su historia que nunca se escribiría.", T,
   bg='documentos',
   html='<div class="ov center"><div class="q in" data-cue="decentes">«Seguir siendo decentes»</div>'
        '<div class="q red in" data-cue="nunca se escribiria" style="margin-top:40px">«Una página gloriosa<br>que nunca se escribirá»</div></div>')
sc("Esa frase lo resume todo. Los verdugos no se veían como monstruos. Se veían como hombres que cumplían una tarea dura por su pueblo. "
   "Esa es la trampa más peligrosa: convencerse de que el mal es un deber.", M,
   bg='documentos',
   html='<div class="ov center"><div class="h3 in" data-cue="no se veian como monstruos">No se veían como monstruos</div>'
        '<div class="h2 red in tw" data-cue="el mal es un deber" style="margin-top:30px">El mal, como deber</div></div>')

# ======================= GRÖNING EN AUSCHWITZ =======================
sc("Volvamos a Oskar Gröning. En 1942 lo destinaron a Auschwitz, a la oficina que administraba el dinero y los objetos robados a los deportados. "
   "Contaba billetes de toda Europa y los enviaba a Berlín.", I,
   side='right',
   html='<div class="ov left"><div class="h2 in tw" data-cue="oskar groning">Oskar Gröning</div><div class="date in" data-cue="en 1942">Auschwitz · 1942</div>'
        '<div class="h3 in" data-cue="contaba billetes" style="margin-top:20px">Contaba el dinero robado</div></div>')
sc("Él mismo contó que vio llegar los trenes, las selecciones y, una noche, cómo se gaseaba a un grupo de personas. Pidió el traslado al frente varias veces. "
   "Se lo concedieron en 1944. Pero nunca denunció nada.", M,
   bg='auschwitz',
   html='<div class="ov left"><div class="h3 in" data-cue="vio llegar los trenes">Vio los trenes y las selecciones</div><div class="h3 in" data-cue="pidio el traslado">Pidió el traslado</div>'
        '<div class="h2 red in tw" data-cue="nunca denuncio nada" style="margin-top:30px">Nunca denunció nada</div></div>', shade=True)
sc("Por Auschwitz pasaron unos 8.000 hombres de las SS. Después de la guerra, solo unos 800 fueron juzgados. "
   "La gran mayoría volvió a casa, a su trabajo y a su familia, como si nada.", I,
   bg='auschwitz',
   html='<div class="ov center"><div class="big in" data-cue="unos 8.000">≈ 8.000</div><div class="h3 in" data-cue="unos 8.000">SS en Auschwitz</div>'
        '<div class="big red in" data-cue="unos 800" style="margin-top:20px">≈ 800</div><div class="h3 in" data-cue="unos 800">juzgados</div></div>', shade=True)
sc("Gröning fue uno de ellos durante décadas. Volvió a trabajar como contable en una fábrica de vidrio. Habló de Auschwitz por primera vez en los años ochenta, "
   "para desmentir a quienes negaban el Holocausto. Dijo que él lo había visto con sus propios ojos.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="como contable">Contable en una fábrica</div><div class="h3 in" data-cue="negaban el holocausto">Contra los negacionistas</div>'
        '<div class="q in" data-cue="con sus propios ojos" style="margin-top:30px">«Lo vi con mis propios ojos»</div></div>')
sc("En su juicio, en 2015, reconoció su culpa moral y pidió perdón. El tribunal fue claro: sin hombres como él, que hacían funcionar la maquinaria, no habría habido Auschwitz. "
   "Murió en 2018, antes de entrar en prisión.", M,
   bg='juicio',
   html='<div class="ov left"><div class="date in" data-cue="en 2015">2015</div><div class="h3 in" data-cue="pidio perdon">Reconoce su culpa · pide perdón</div>'
        '<div class="h2 red in tw" data-cue="hacian funcionar la maquinaria" style="margin-top:20px">Sin ellos, no habría Auschwitz</div><div class="h3 dim in" data-cue="murio en 2018">Muere en 2018</div></div>', shade=True)

# ======================= NÚREMBERG =======================
sc("En 1946, el tribunal internacional de Núremberg declaró a las SS organización criminal. No era solo un grupo de soldados con algunos excesos: "
   "toda la organización estaba al servicio del crimen.", I,
   bg='juicio',
   html='<div class="ov center"><div class="date in" data-cue="en 1946">Núremberg · 1946</div><div class="h1 red in tw" data-cue="organizacion criminal">Organización criminal</div></div>', shade=True)
sc("Himmler no llegó a ser juzgado. En mayo de 1945 intentó huir disfrazado, con un parche en el ojo y documentos falsos. Los británicos lo detuvieron "
   "y, al ser reconocido, se suicidó con una cápsula de cianuro.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en mayo de 1945">Mayo de 1945</div><div class="h3 in" data-cue="disfrazado">Huye disfrazado</div>'
        '<div class="h2 red in tw" data-cue="se suicido" style="margin-top:30px">Se suicida</div></div>')

# ======================= CIERRE =======================
sc("La historia de las SS no es la de unos monstruos de otro planeta. Es la de cómo una organización puede tomar a gente corriente "
   "y, paso a paso, con palabras, uniformes, presión del grupo y obediencia, llevarla a hacer lo impensable.", M,
   bg='aula',
   html='<div class="ov center"><div class="h3 in" data-cue="gente corriente">Gente corriente</div><div class="h3 in" data-cue="paso a paso">Paso a paso</div>'
        '<div class="h2 red in tw" data-cue="lo impensable" style="margin-top:30px">Lo impensable</div></div>')
sc("Y también nos recuerda lo contrario: que siempre hubo quien dio un paso al frente para no disparar. Que siempre, incluso allí, se podía decir que no.", M,
   bg='batallon',
   html='<div class="ov center"><div class="q in" data-cue="siempre hubo quien">Siempre hubo quien dio un paso al frente.<br>Siempre se podía decir que no.</div></div>')
sc("En el próximo capítulo entramos en el gueto de Varsovia, donde cientos de miles de personas fueron encerradas tras un muro, y donde un puñado de jóvenes decidió luchar sin ninguna esperanza de ganar. "
   "Si no quieres perdértelo, suscríbete. Y cuéntame en los comentarios: ¿qué crees que habrías hecho en Józefów?", M,
   bg='batallon',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">El gueto de Varsovia</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: USHMM, Memorial y Museo de Auschwitz, Christopher Browning («Aquellos hombres grises»), Nuremberg Trials Project (Harvard), National WWII Museum, DHM. '
        'Imágenes: Bundesarchiv, NARA y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Las SS por dentro', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/guardianas.jpg', 'fy': 0.35, 'l1': 'Gente<br>corriente', 'l2': '¿Cómo?'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
