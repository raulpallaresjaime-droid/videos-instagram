# Genera spec.json del episodio 11 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'villa'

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
sc("Martes 20 de enero de 1942, mediodía. En una elegante villa junto a un lago de Berlín, quince hombres con traje y uniforme se sientan alrededor de una mesa. "
   "Hay café. Hay coñac. Y durante unos noventa minutos hablan de cómo hacer desaparecer a 11 millones de personas.", T,
   bg='villa', shade=True,
   html='<div class="ov center"><div class="date in" data-t="0">20 de enero de 1942 · Berlín</div><div class="big in" data-t="0.3" style="font-size:190px">90 min</div>'
        '<div class="h2 red in tw" data-cue="11 millones" style="margin-top:20px">11.000.000 de personas</div></div>')
sc("No disparan ni dan órdenes a gritos. Toman notas, discuten competencias y se reparten el trabajo. Esta es la historia de la conferencia de Wannsee. "
   "La reunión de oficina que organizó el Holocausto.", M,
   bg='villa', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.4">Capítulo 11</div>'
        '<div class="h1 in" data-cue="la conferencia de wannsee">Wannsee</div>'
        '<div class="date in" data-cue="organizo el holocausto" style="margin-top:30px">La reunión que organizó el Holocausto</div></div>')

# ======================= LA VILLA =======================
sc("La villa se construyó en 1914 para un rico fabricante de medicamentos, Ernst Marlier. Tiene jardines que bajan hasta el agua, terrazas y un gran salón con vistas al lago. "
   "En 1940 la compró una fundación creada por las SS para usarla como casa de descanso de sus oficiales.", I,
   bg='villa',
   html='<div class="ov left"><div class="date in" data-cue="en 1914">1914 · Villa Marlier</div><div class="h2 in tw" data-cue="jardines">Jardines hasta el lago</div>'
        '<div class="h3 red in" data-cue="en 1940" style="margin-top:30px">1940: casa de huéspedes de las SS</div></div>', shade=True)
sc("Es importante entender una cosa desde el principio. En Wannsee no se decidió matar a los judíos de Europa. Cuando aquellos hombres se sentaron a la mesa, "
   "el asesinato en masa ya había empezado. Lo que se hizo en la villa fue organizarlo.", I,
   bg='villa',
   html='<div class="ov center"><div class="h3 dim in" data-cue="no se decidio">No se decidió allí</div>'
        '<div class="h1 in tw" data-cue="ya habia empezado" style="margin-top:20px">Ya había empezado</div><div class="h2 red in" data-cue="organizarlo" style="margin-top:30px">Se organizó</div></div>')
sc("Durante años, el régimen había intentado otra cosa: echar a los judíos. Quitarles los derechos, los trabajos y el dinero, y empujarlos a emigrar. "
   "En 1940 llegó a planear enviar a millones de judíos a la isla de Madagascar, en África. El plan se abandonó: Gran Bretaña dominaba el mar y la guerra no terminaba.", I,
   bg='este',
   html='<div class="ov left"><div class="h3 in" data-cue="echar a los judios">Primero: expulsar</div><div class="date in" data-cue="en 1940">1940</div>'
        '<div class="h2 in tw" data-cue="madagascar">Plan Madagascar</div><div class="h3 red in" data-cue="se abandono" style="margin-top:30px">Abandonado</div></div>', shade=True)

# ======================= LO QUE YA ESTABA PASANDO =======================
sc("Desde el verano de 1941, detrás del ejército que invadía la Unión Soviética avanzaban unas unidades especiales de las SS y la policía, los Einsatzgruppen. "
   "Su misión: fusilar a judíos, comisarios comunistas y otros «enemigos». En pocos meses asesinaron a cientos de miles de personas.", T,
   bg='este',
   html='<div class="ov left"><div class="date in" data-cue="desde el verano de 1941">Verano de 1941</div><div class="h2 in tw" data-cue="einsatzgruppen">Einsatzgruppen</div>'
        '<div class="h3 red in" data-cue="cientos de miles" style="margin-top:30px">Cientos de miles de asesinados</div></div>', shade=True)
sc("Pero los fusilamientos eran lentos, ruidosos y afectaban a los propios verdugos. Así que las SS buscaron otros métodos. "
   "El 8 de diciembre de 1941 empezó a funcionar en Chelmno, en la Polonia ocupada, el primer campo de exterminio. Allí se mataba con camiones convertidos en cámaras de gas.", T,
   bg='este',
   html='<div class="ov center"><div class="h3 dim in" data-cue="eran lentos">«Demasiado lentos»</div><div class="date in" data-cue="el 8 de diciembre de 1941" style="margin-top:30px">8 de diciembre de 1941</div>'
        '<div class="h1 red in tw" data-cue="chelmno">Chelmno</div><div class="h3 in" data-cue="camiones">Camiones de gas</div></div>')
sc("Y en Alemania, desde octubre de 1941, salían trenes con judíos alemanes, austriacos y checos hacia los guetos del este: Lodz, Riga, Kaunas, Minsk. "
   "Algunos de esos trenes llegaban y sus pasajeros eran fusilados casi al bajar.", M,
   bg='deportacion',
   html='<div class="ov left"><div class="date in" data-cue="desde octubre de 1941">Desde octubre de 1941</div><div class="h2 in tw" data-cue="salian trenes">Trenes hacia el este</div>'
        '<div class="h3 in" data-cue="lodz">Lodz · Riga · Kaunas · Minsk</div></div>', shade=True)
sc("El caso más conocido ocurrió junto a Kiev, en un barranco llamado Babi Yar. El 29 y el 30 de septiembre de 1941, en solo dos días, "
   "las SS y la policía alemana fusilaron allí a 33.771 judíos, según sus propios informes. Hombres, mujeres, ancianos y niños.", M,
   bg='este',
   html='<div class="ov center"><div class="date in" data-cue="el 29 y el 30">29-30 de septiembre de 1941</div><div class="h2 in tw" data-cue="babi yar">Babi Yar · Kiev</div>'
        '<div class="big red in" data-cue="33.771" style="margin-top:20px">33.771</div><div class="h3 in" data-cue="en solo dos dias">en dos días</div></div>')

# ======================= LA ORDEN =======================
sc("¿Por qué hacía falta entonces una reunión? Porque las SS no podían hacerlo solas. Necesitaban los trenes del ministerio de Transportes, las leyes del de Justicia, "
   "los censos del de Interior y la colaboración de los diplomáticos en los países ocupados y aliados.", I,
   bg='villa',
   html='<div class="ov center"><div class="h3 dim in" data-t="0.2">¿Por qué una reunión?</div><div class="h3 in" data-cue="los trenes">Trenes</div>'
        '<div class="h3 in" data-cue="las leyes">Leyes</div><div class="h3 in" data-cue="los censos">Censos</div><div class="h3 in" data-cue="los diplomaticos">Diplomáticos</div></div>')
sc("El 31 de julio de 1941, Hermann Göring, el número dos del régimen, había firmado una carta que encargaba a un hombre preparar lo que llamaba la «solución total de la cuestión judía» en toda la Europa bajo influencia alemana. "
   "Ese hombre era Reinhard Heydrich.", T,
   bg='carta',
   html='<div class="ov left"><div class="date in" data-cue="el 31 de julio de 1941">31 de julio de 1941</div><div class="h3 in" data-cue="hermann goring">Hermann Göring</div>'
        '<div class="q in" data-cue="solucion total" style="margin-top:20px">«Solución total de la cuestión judía»</div><div class="h2 red in" data-cue="reinhard heydrich">→ Heydrich</div></div>', shade=True)

# ======================= HEYDRICH =======================
sc("Heydrich tenía 37 años. Era el jefe de la Oficina Central de Seguridad del Reich, que controlaba la Gestapo y los servicios de seguridad de las SS. "
   "Además gobernaba la Bohemia y Moravia ocupadas. Inteligente, frío y ambicioso, era uno de los hombres más temidos de Alemania.", T,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-t="0.2">Reinhard<br>Heydrich</div><div class="h3 in" data-cue="tenia 37 anos">37 años</div>'
        '<div class="h3 in" data-cue="gestapo">Gestapo · SD · policía</div><div class="h3 red in" data-cue="mas temidos" style="margin-top:30px">Uno de los más temidos</div></div>')
sc("A finales de noviembre de 1941 envió las invitaciones. La reunión estaba prevista para el 9 de diciembre. Pero se aplazó en el último momento. "
   "Dos días antes, Japón había atacado Pearl Harbor, y Alemania estaba a punto de declarar la guerra a Estados Unidos.", I,
   bg='invitacion',
   html='<div class="ov left"><div class="h3 in" data-cue="envio las invitaciones">Invitaciones</div><div class="date in" data-cue="el 9 de diciembre">9 de diciembre de 1941</div>'
        '<div class="h2 red in tw" data-cue="se aplazo">Aplazada</div><div class="h3 in" data-cue="pearl harbor">Pearl Harbor</div></div>', shade=True)
sc("Algunos historiadores creen que el retraso cambió también el contenido. El 12 de diciembre, Hitler habló ante los jefes del partido. Según el diario de Goebbels, "
   "dijo que la destrucción de los judíos sería la consecuencia necesaria de la guerra mundial. Cuando la reunión se celebró por fin, el objetivo era toda Europa.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 12 de diciembre">12 de diciembre de 1941</div><div class="h2 in tw" data-cue="hitler hablo">Hitler habla</div>'
        '<div class="h3 red in" data-cue="toda europa" style="margin-top:30px">Objetivo: toda Europa</div></div>')
sc("Su carrera había empezado con un fracaso. En 1931 lo expulsaron de la Marina alemana por un asunto de honor con una mujer. Sin trabajo, se afilió al partido nazi "
   "y Heinrich Himmler le encargó crear el servicio de espionaje de las SS. Diez años después, controlaba la policía de todo el Reich.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="en 1931">1931</div><div class="h3 in" data-cue="lo expulsaron">Expulsado de la Marina</div>'
        '<div class="h3 in" data-cue="heinrich himmler">Himmler lo recluta</div><div class="h2 red in tw" data-cue="controlaba la policia" style="margin-top:30px">Jefe de la policía del Reich</div></div>')

# ======================= LOS QUINCE =======================
sc("Llegó el 20 de enero. Sentados a la mesa había quince hombres. Ocho eran altos cargos del Estado: secretarios de Estado de los ministerios de Interior, Justicia, Exteriores, "
   "del Plan Cuatrienal y de los territorios ocupados del este, más representantes de la Cancillería y del partido.", I,
   bg='mesa',
   html='<div class="ov center"><div class="date in" data-t="0.2">20 de enero de 1942</div><div class="big in" data-cue="quince hombres">15</div>'
        '<div class="h3 in" data-cue="ocho eran altos cargos">Ministerios · partido · Cancillería</div></div>')
sc("Los otros eran de las SS y la policía, como Heinrich Müller, el jefe de la Gestapo. No eran fanáticos sacados de la calle. Varios eran doctores en Derecho, "
   "funcionarios con carrera, padres de familia. Gente que firmaba papeles.", I,
   bg='mesa',
   html='<div class="ov left"><div class="h3 in" data-cue="heinrich muller">Heinrich Müller · Gestapo</div><div class="h2 in tw" data-cue="doctores en derecho" style="margin-top:20px">Doctores en Derecho</div>'
        '<div class="h3 red in" data-cue="gente que firmaba papeles" style="margin-top:30px">Gente que firmaba papeles</div></div>', shade=True)
sc("Y en un extremo de la mesa, tomando notas, estaba un teniente coronel de las SS de 35 años: Adolf Eichmann. Era el encargado de organizar las deportaciones. "
   "Él redactó el acta de la reunión.", T,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-cue="adolf eichmann">Adolf<br>Eichmann</div><div class="h3 in" data-cue="las deportaciones">Organizador de las deportaciones</div>'
        '<div class="h3 amber in" data-cue="redacto el acta" style="margin-top:30px">Él redactó el acta</div></div>')
sc("Eichmann no era un ideólogo brillante. Había crecido en Austria y había sido vendedor de una compañía de petróleo. Entró en las SS en 1932 "
   "y se especializó en la «cuestión judía». En 1938, en Viena, dirigió la oficina que obligaba a los judíos a emigrar dejando atrás casi todo lo que tenían.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="vendedor">Antes: vendedor</div><div class="date in" data-cue="en 1932">1932 · entra en las SS</div>'
        '<div class="h2 in tw" data-cue="en 1938, en viena" style="margin-top:20px">Viena, 1938</div><div class="h3 red in" data-cue="dejando atras">Expulsar y despojar</div></div>')

# ======================= LA REUNIÓN =======================
sc("Heydrich abrió la sesión dejando claro quién mandaba: Göring le había encargado la solución final y todos los ministerios debían coordinarse con él. "
   "Después hizo balance. Hasta octubre de 1941, unos 537.000 judíos habían emigrado o habían sido expulsados del Reich.", I,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="quien mandaba">Heydrich toma el mando</div><div class="big in" data-cue="unos 537.000" style="margin-top:30px">537.000</div>'
        '<div class="h3 in" data-cue="unos 537.000">judíos emigrados o expulsados</div></div>')
sc("Pero la emigración se había prohibido. A partir de ahora, dijo Heydrich, la «solución» sería otra: la «evacuación» de los judíos hacia el este. "
   "Era una palabra técnica, aséptica. Todos los presentes sabían lo que significaba.", T,
   bg='documento',
   html='<div class="ov center"><div class="h3 dim in" data-cue="se habia prohibido">Emigración: prohibida</div>'
        '<div class="h1 red in tw" data-cue="evacuacion">«Evacuación»</div><div class="h3 in" data-cue="todos los presentes" style="margin-top:30px">Todos sabían qué significaba</div></div>')
sc("Heydrich explicó el método. Europa sería «peinada de oeste a este». Los judíos irían primero a guetos de tránsito y, desde allí, más hacia el este. "
   "Empezarían por el propio Reich, por Bohemia y Moravia, porque allí había problemas de vivienda y otras «necesidades sociales y políticas».", T,
   bg='este',
   html='<div class="ov center"><div class="q in" data-cue="peinada de oeste a este">«Peinada de oeste a este»</div>'
        '<div class="h3 in" data-cue="guetos de transito" style="margin-top:30px">Guetos de tránsito → el este</div><div class="h3 red in" data-cue="por el propio reich">Primero: el Reich</div></div>')

# ======================= LA LISTA =======================
sc("Entonces apareció una lista. País por país, el número de judíos de Europa que debían incluirse en la solución final. "
   "Al pie, el total: más de 11 millones de personas.", T,
   bg='lista',
   html='<div class="ov center"><div class="h3 dim in" data-cue="aparecio una lista">La lista</div><div class="big red in" data-cue="mas de 11 millones" style="margin-top:20px">+11.000.000</div></div>')
sc("La lista no se limitaba a los países ocupados. Incluía los aliados de Alemania, los neutrales e incluso sus enemigos. Gran Bretaña, con 330.000 judíos. Irlanda, con 4.000. "
   "Suiza, Suecia, Portugal. Y España, con 6.000. El plan era para cuando Alemania ganara la guerra.", I,
   bg='lista',
   html='<div class="ov center"><div class="h3 in" data-cue="gran bretana">Gran Bretaña · 330.000</div><div class="h3 in" data-cue="irlanda">Irlanda · 4.000</div>'
        '<div class="h3 in" data-cue="suiza">Suiza · Suecia · Portugal</div><div class="h1 red in tw" data-cue="y espana" style="margin-top:30px">España · 6.000</div></div>')
sc("Había un detalle aún más frío. Junto a Estonia, en lugar de un número, la lista decía: «libre de judíos». "
   "Los Einsatzgruppen ya habían asesinado allí a casi todos los que no habían podido huir. La lista era también un parte de lo que ya se había hecho.", T,
   bg='lista',
   html='<div class="ov center"><div class="h2 in" data-cue="junto a estonia">Estonia</div><div class="q red in" data-cue="libre de judios" style="margin-top:20px">«Libre de judíos»</div>'
        '<div class="h3 in" data-cue="un parte" style="margin-top:30px">Un parte de lo ya hecho</div></div>')
sc("Los judíos españoles tampoco se libraron. En Salónica, en Grecia, vivía una gran comunidad sefardí que todavía hablaba una forma del castellano antiguo, el judeoespañol. "
   "Entre marzo y agosto de 1943, los alemanes deportaron a más de 45.000 judíos de la ciudad a Auschwitz. La mayoría fueron asesinados nada más llegar.", M,
   bg='deportacion',
   html='<div class="ov left"><div class="h2 in tw" data-cue="en salonica">Salónica</div><div class="h3 in" data-cue="judeoespanol">Sefardíes · judeoespañol</div>'
        '<div class="date in" data-cue="entre marzo y agosto de 1943">Marzo-agosto de 1943</div><div class="big red in" data-cue="mas de 45.000">+45.000</div></div>', shade=True)
sc("Hubo también quien se arriesgó por ellos. En Budapest, en 1944, el diplomático español Ángel Sanz Briz dio pasaportes y cartas de protección y alquiló casas a nombre de la embajada. "
   "Salvó a unos 5.000 judíos. Hoy Israel lo honra como Justo entre las Naciones.", M,
   bg='deportacion',
   html='<div class="ov left"><div class="date in" data-cue="en budapest">Budapest · 1944</div><div class="h2 in tw" data-cue="angel sanz briz">Ángel Sanz Briz</div>'
        '<div class="big in" data-cue="unos 5.000">≈ 5.000</div><div class="h3 amber in" data-cue="justo entre las naciones">Justo entre las Naciones</div></div>', shade=True)

# ======================= EL LENGUAJE =======================
sc("Luego llegó la parte más escalofriante del acta. Los judíos capaces de trabajar serían llevados en grandes columnas al este para construir carreteras. "
   "Y, según el acta, «una gran parte desaparecerá sin duda por disminución natural».", T,
   bg='documento',
   html='<div class="ov center"><div class="h3 in" data-cue="construir carreteras">Columnas de trabajo hacia el este</div>'
        '<div class="q in" data-cue="una gran parte desaparecera" style="margin-top:30px">«Una gran parte desaparecerá<br>sin duda por disminución natural»</div></div>')
sc("¿Y los que sobrevivieran? El acta lo decía así: tendrían que ser «tratados en consecuencia», porque eran los más resistentes y podrían dar origen a una nueva comunidad judía. "
   "Nadie escribió la palabra matar. No hacía falta.", T,
   bg='documento',
   html='<div class="ov center"><div class="q in" data-cue="tratados en consecuencia">«Tratados en consecuencia»</div>'
        '<div class="h2 red in tw" data-cue="nadie escribio" style="margin-top:40px">Nadie escribió «matar»</div></div>')
sc("Veinte años después, en su juicio en Jerusalén, Eichmann contó que en la reunión se habló sin rodeos de los métodos para matar, "
   "y que el acta se redactó y se corrigió varias veces para que sonara a lenguaje de oficina.", I,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="veinte anos despues">1961 · Jerusalén</div><div class="h2 in tw" data-cue="sin rodeos">«Se habló sin rodeos»</div>'
        '<div class="h3 in" data-cue="lenguaje de oficina" style="margin-top:30px">El acta, en lenguaje de oficina</div></div>')
sc("El acta también preveía una excepción. Los judíos alemanes de más de 65 años y los veteranos condecorados de la Primera Guerra Mundial no serían «evacuados», "
   "sino enviados a un «gueto para ancianos»: Theresienstadt, en la actual República Checa. Servía para tranquilizar a los alemanes que preguntaran.", I,
   bg='deportacion',
   html='<div class="ov left"><div class="h3 in" data-cue="mas de 65 anos">Mayores de 65</div><div class="h3 in" data-cue="veteranos condecorados">Veteranos condecorados</div>'
        '<div class="h2 in tw" data-cue="theresienstadt" style="margin-top:20px">Theresienstadt</div><div class="h3 dim in" data-cue="gueto para ancianos">«Gueto para ancianos»</div></div>', shade=True)
sc("Pero Theresienstadt no fue un refugio. Unas 35.000 personas murieron allí de hambre y enfermedades. "
   "Y unas 88.000 fueron deportadas desde allí a otros guetos y a campos de exterminio. Solo unos pocos miles de ellas sobrevivieron.", M,
   bg='deportacion',
   html='<div class="ov center"><div class="big in" data-cue="unas 35.000">≈ 35.000</div><div class="h3 in" data-cue="murieron alli">muertos en el gueto</div>'
        '<div class="big red in" data-cue="unas 88.000" style="margin-top:20px">≈ 88.000</div><div class="h3 in" data-cue="deportadas desde alli">deportados al este</div></div>')

# ======================= LA DISCUSIÓN =======================
sc("Lo que más tiempo ocupó no fue el asesinato en sí, sino un detalle burocrático: qué hacer con los «mestizos», los hijos de matrimonios entre judíos y no judíos, "
   "y con los judíos casados con alemanes. Se discutió cuántos abuelos judíos hacían falta para ser deportado.", I,
   bg='mesa',
   html='<div class="ov center"><div class="h2 in tw" data-cue="mestizos">Los «mestizos»</div>'
        '<div class="h3 in" data-cue="matrimonios" style="margin-top:20px">Matrimonios mixtos</div><div class="h3 red in" data-cue="cuantos abuelos judios">¿Cuántos abuelos judíos?</div></div>')
sc("El secretario de Estado de Interior, Wilhelm Stuckart, uno de los autores de las leyes de Núremberg, propuso una alternativa: esterilizarlos a la fuerza. "
   "La cuestión quedó sin cerrar. Hubo más reuniones sobre ella en los meses siguientes.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="wilhelm stuckart">Wilhelm Stuckart · Interior</div><div class="h2 red in tw" data-cue="esterilizarlos">«Esterilizarlos»</div></div>')
sc("El representante de la Polonia ocupada, Josef Bühler, pidió que se empezara por su territorio, donde vivían más de dos millones de judíos según la lista. "
   "Allí, dijo, el transporte no era un problema y la mayoría no podía trabajar. Quería que se los llevaran cuanto antes.", T,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="josef buhler">Josef Bühler · Gobierno General</div><div class="big in" data-cue="mas de dos millones">+2.000.000</div>'
        '<div class="h2 red in tw" data-cue="cuanto antes" style="margin-top:20px">«Cuanto antes»</div></div>')
sc("Y eso fue todo. Unos noventa minutos. Según contó Eichmann, al final Heydrich, satisfecho, se sentó junto a la chimenea con él y con Müller, "
   "y se sirvió coñac. Era, dijo, la primera vez que lo veía beber en horas de trabajo.", M,
   bg='villa',
   html='<div class="ov center"><div class="h2 in tw" data-cue="y eso fue todo">Unos 90 minutos</div><div class="h3 in" data-cue="coñac" style="margin-top:30px">Coñac junto a la chimenea</div></div>')

# ======================= EL ACTA =======================
sc("Eichmann redactó el acta, quince páginas, y se hicieron treinta copias numeradas, con el sello de «asunto secreto del Reich». "
   "Se enviaron a los ministerios. Casi todas se destruyeron al final de la guerra.", I,
   bg='documento',
   html='<div class="ov left"><div class="h2 in tw" data-cue="redacto el acta">El acta</div><div class="h3 in" data-cue="treinta copias">30 copias · «Asunto secreto del Reich»</div>'
        '<div class="h3 red in" data-cue="se destruyeron" style="margin-top:30px">Casi todas, destruidas</div></div>', shade=True)
sc("Pero una sobrevivió: la copia número 16, la que había recibido el Ministerio de Asuntos Exteriores. En 1947, investigadores estadounidenses la encontraron entre los archivos del ministerio. "
   "Desde entonces es una de las pruebas más importantes del Holocausto.", I,
   bg='documento',
   html='<div class="ov center"><div class="big in" data-cue="la copia numero 16">Copia n.º 16</div><div class="date in" data-cue="en 1947">1947 · encontrada</div>'
        '<div class="h3 amber in" data-cue="una de las pruebas" style="margin-top:30px">Prueba clave del Holocausto</div></div>')
sc("Quien la reconoció fue Robert Kempner, un abogado judío alemán que había huido del nazismo y volvía como fiscal estadounidense. "
   "Al año siguiente, en 1948, el acta fue una prueba central en el juicio de Núremberg contra los altos cargos de los ministerios.", I,
   bg='documento',
   html='<div class="ov left"><div class="h2 in tw" data-cue="robert kempner">Robert Kempner</div><div class="h3 in" data-cue="habia huido">Huyó del nazismo · vuelve como fiscal</div>'
        '<div class="date in" data-cue="en 1948" style="margin-top:20px">1948 · Núremberg</div><div class="h3 red in" data-cue="los altos cargos">Juicio a los ministerios</div></div>', shade=True)

# ======================= DESPUÉS =======================
sc("Lo que siguió a Wannsee fue la fase más mortífera del Holocausto. En la primavera de 1942 empezaron a funcionar tres campos de exterminio en Polonia: Belzec, Sobibor y Treblinka. "
   "Solo en ellos fueron asesinadas cerca de 1,7 millones de personas, casi todas judías.", T,
   bg='este',
   html=timeline([('Mar. 1942', 'Belzec', 'belzec'), ('May. 1942', 'Sobibor', 'sobibor'), ('Jul. 1942', 'Treblinka', 'treblinka')], title='Operación Reinhard'))
sc("Al mismo tiempo, Auschwitz se convirtió en el mayor centro de exterminio. Los trenes llegaban de toda Europa: Francia, Países Bajos, Bélgica, Grecia, Italia, Hungría. "
   "Los horarios los cuadraba la oficina de Eichmann con los ferrocarriles alemanes, como si fueran mercancías.", M,
   bg='deportacion',
   html='<div class="ov left"><div class="h2 in tw" data-cue="auschwitz">Auschwitz</div><div class="h3 in" data-cue="francia">Francia · Países Bajos · Bélgica</div>'
        '<div class="h3 in" data-cue="grecia">Grecia · Italia · Hungría</div><div class="h3 red in" data-cue="como si fueran mercancias" style="margin-top:20px">Como mercancías</div></div>', shade=True)
sc("Al final de la guerra, unos seis millones de judíos habían sido asesinados. Dos de cada tres judíos que vivían en Europa antes de la guerra. "
   "Aquella lista de 11 millones no se completó solo porque Alemania perdió.", M,
   bg='deportacion',
   html='<div class="ov center"><div class="big red in" data-cue="unos seis millones">≈ 6.000.000</div><div class="h3 in" data-cue="dos de cada tres">2 de cada 3 judíos de Europa</div></div>')
sc("Y los ferrocarriles cobraban por cada viaje. Las SS pagaban a la compañía estatal de trenes una tarifa de grupo, como si fuera una excursión, "
   "con descuento para los niños. Muchas veces el dinero salía de los bienes robados a los propios deportados.", T,
   bg='deportacion',
   html='<div class="ov center"><div class="h2 in tw" data-cue="cobraban por cada viaje">Se cobraba el billete</div><div class="h3 in" data-cue="tarifa de grupo">Tarifa de grupo</div>'
        '<div class="h3 red in" data-cue="bienes robados" style="margin-top:30px">Pagado con lo robado</div></div>')

# ======================= LOS QUINCE, DESPUÉS =======================
sc("¿Y los hombres de la mesa? Heydrich no vio el resultado. El 27 de mayo de 1942, dos paracaidistas checoslovacos entrenados en Gran Bretaña atacaron su coche en Praga. "
   "Murió de las heridas el 4 de junio.", T,
   side='right',
   html='<div class="ov left"><div class="date in" data-cue="el 27 de mayo de 1942">27 de mayo de 1942 · Praga</div><div class="h2 in tw" data-cue="atacaron su coche">Atentado</div>'
        '<div class="h3 red in" data-cue="el 4 de junio">Muere el 4 de junio</div></div>')
sc("La venganza nazi fue terrible. El pueblo checo de Lidice fue arrasado: fusilaron a todos los hombres y deportaron a las mujeres y a los niños, la mayoría de los cuales fueron asesinados. "
   "Y el nombre de Heydrich se dio a la operación que puso en marcha los campos de exterminio: Operación Reinhard.", M,
   bg='lidice',
   html='<div class="ov left"><div class="h2 in tw" data-cue="lidice">Lidice</div><div class="h3 in" data-cue="fusilaron">Pueblo arrasado</div>'
        '<div class="h3 red in" data-cue="operacion reinhard" style="margin-top:30px">«Operación Reinhard»</div></div>', shade=True)
sc("Roland Freisler, el representante de Justicia, se convirtió en el juez más temido de Alemania y murió en un bombardeo en 1945. Heinrich Müller, el jefe de la Gestapo, desapareció en Berlín y nunca se supo de él. "
   "Alfred Meyer, del ministerio del este, se suicidó en 1945. Y Josef Bühler fue juzgado en Polonia y ahorcado en 1948.", I,
   bg='mesa',
   html='<div class="ov left"><div class="h3 in" data-cue="roland freisler">Freisler · muere en 1945</div><div class="h3 in" data-cue="heinrich muller">Müller · desaparecido</div>'
        '<div class="h3 in" data-cue="alfred meyer">Meyer · suicidio en 1945</div><div class="h3 in" data-cue="josef buhler">Bühler · ahorcado en 1948</div></div>', shade=True)
sc("Pero otros vivieron tranquilos. Wilhelm Stuckart salió de prisión en 1949. Gerhard Klopfer, el representante del partido, fue liberado por falta de pruebas, "
   "trabajó como asesor fiscal y murió en 1987, a los 81 años. Fue el último de los quince en morir.", I,
   bg='mesa',
   html='<div class="ov left"><div class="h3 in" data-cue="wilhelm stuckart">Stuckart · libre en 1949</div><div class="h2 in tw" data-cue="gerhard klopfer">Gerhard Klopfer</div>'
        '<div class="h3 red in" data-cue="murio en 1987">Asesor fiscal · muere en 1987</div></div>', shade=True)
sc("Adolf Eichmann huyó a Argentina con documentos falsos y vivió años en Buenos Aires con otro nombre. En mayo de 1960, agentes israelíes lo capturaron y lo llevaron a Israel. "
   "Fue juzgado en Jerusalén y ahorcado en 1962.", T,
   side='right',
   html='<div class="ov left"><div class="h1 in" data-t="0.2">Eichmann</div><div class="h3 in" data-cue="huyo a argentina">Huye a Argentina</div>'
        '<div class="date in" data-cue="en mayo de 1960">Mayo de 1960 · capturado</div><div class="h2 red in" data-cue="ahorcado en 1962">Ahorcado en 1962</div></div>')
sc("En su juicio repitió una y otra vez la misma idea: que él solo era un funcionario que cumplía órdenes. La filósofa Hannah Arendt, que siguió el juicio, "
   "acuñó una expresión para describirlo que todavía usamos: la banalidad del mal.", M,
   side='right',
   html='<div class="ov left"><div class="h3 in" data-cue="cumplia ordenes">«Solo cumplía órdenes»</div><div class="h3 in" data-cue="hannah arendt" style="margin-top:20px">Hannah Arendt</div>'
        '<div class="h1 red in tw" data-cue="la banalidad del mal">La banalidad<br>del mal</div></div>')

# ======================= HOY =======================
sc("La villa sigue allí, a orillas del lago. Desde el 20 de enero de 1992, cincuenta años después de la reunión, es un museo y un lugar de memoria. "
   "En el salón donde se sentaron aquellos quince hombres hay hoy una exposición sobre las víctimas.", M,
   bg='villa_hoy',
   html='<div class="ov center"><div class="date in" data-cue="desde el 20 de enero de 1992">20 de enero de 1992</div><div class="h2 in tw" data-cue="un museo">Museo y lugar de memoria</div></div>')

# ======================= CIERRE =======================
sc("Wannsee nos recuerda algo incómodo. El Holocausto no lo hicieron solo los que disparaban o los que cerraban las puertas de las cámaras de gas. "
   "También lo hicieron hombres en despachos, que se aseguraron de que los trenes salieran a su hora y de que los papeles estuvieran en orden.", M,
   bg='documento',
   html='<div class="ov center"><div class="h3 in" data-cue="los que disparaban">Los que disparaban</div><div class="h3 in" data-cue="hombres en despachos">Los que firmaban</div>'
        '<div class="h3 red in tw" data-cue="los trenes salieran" style="margin-top:30px">Los trenes, a su hora</div></div>')
sc("Porque los peores crímenes de la historia no siempre empiezan con gritos. A veces empiezan con una reunión tranquila, un café y un acta bien redactada.", M,
   bg='villa',
   html='<div class="ov center"><div class="q in" data-cue="los peores crimenes">Los peores crímenes no siempre empiezan con gritos.<br>A veces empiezan con una reunión tranquila<br>y un acta bien redactada.</div></div>')
sc("En el próximo capítulo volvemos al Pacífico, seis meses después de Pearl Harbor: Midway, los cinco minutos que cambiaron la guerra. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿sabías que España aparecía en la lista de Wannsee?", M,
   bg='villa_hoy',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Midway</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Haus der Wannsee-Konferenz, USHMM, Yad Vashem, German History in Documents (GHI), Deutsches Historisches Museum. '
        'Imágenes: Bundesarchiv y Wikimedia Commons (créditos en la descripción).</div></div>')

def mv(what, after):
    a = next(x for x in S if x['say'].startswith(what)); S.remove(a)
    j = next(i for i, x in enumerate(S) if x['say'].startswith(after)); S.insert(j + 1, a)
mv('El caso más conocido', 'Desde el verano de 1941')
mv('Su carrera había empezado', 'Heydrich tenía 37 años')
mv('Y los ferrocarriles cobraban', 'Al mismo tiempo, Auschwitz')

spec = dict(title='Wannsee', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/villa.jpg', 'fy': 0.5, 'face': {'img': 'personas/heydrich.jpg', 'fx': 0.52, 'fy': 0.26, 'zoom': 2.2, 'w': 40}, 'l1': 'Café<br>y coñac', 'l2': '11.000.000'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
