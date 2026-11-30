# Genera spec.json del episodio 23 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: NUNCA fotos de los cuerpos de los ejecutados ni de cadáveres. Lo de los cuerpos se cuenta con palabras, lugares y documentos.
# Fuentes: USHMM, Memorium Nürnberger Prozesse, Harvard Law (IMT), Britannica, Avalon Project (actas).
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'sala'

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
sc("16 de octubre de 1946, la una de la madrugada. En el gimnasio de la prisión de Núremberg hay tres horcas. Uno a uno, diez de los jefes nazis más importantes suben los trece escalones. "
   "Y antes del amanecer, sus cuerpos desaparecerán para siempre.", T,
   bg='palacio', shade=True,
   html=H('center', ('date', 0, '16 de octubre de 1946 · 1:00'), ('big', 0.3, 'Núremberg'),
          ('h2 red tw', 'desapareceran para siempre', 'Sus cuerpos desaparecerán', 'margin-top:20px')))
sc("Esta es la historia de los juicios de Núremberg: cómo se juzgó por primera vez a los dirigentes de un Estado por sus crímenes, qué se dijo en aquella sala, y qué se hizo con los cuerpos de los condenados para que nadie pudiera venerarlos.", M,
   bg='sala', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 23'), ('h1', 'los juicios de nuremberg', 'Núremberg'),
          ('date', 'nadie pudiera venerarlos', 'Juicio, sentencia… y los cuerpos', G)))

# ======================= QUÉ HACER CON ELLOS =======================
sc("En 1945, con la guerra terminada, los aliados tenían que decidir qué hacer con los jefes nazis capturados. Churchill, al principio, era partidario de fusilarlos sin juicio en cuanto se identificaran. "
   "Stalin llegó a bromear con ejecutar a 50.000 oficiales alemanes.", T,
   bg='potsdam',
   html=H('left', ('h3', 'que hacer con los jefes nazis', '¿Qué hacer con ellos?'), ('h3', 'fusilarlos sin juicio', 'Churchill: fusilarlos sin juicio'),
          ('h2 red tw', '50.000 oficiales', 'Stalin: «50.000 oficiales»', G)))
sc("Fueron sobre todo los estadounidenses quienes defendieron otra idea: un juicio de verdad, con pruebas, abogados defensores y derecho a hablar. "
   "Querían demostrar al mundo, y a los propios alemanes, lo que había hecho el nazismo, con sus propios documentos.", I,
   bg='documentos',
   html=H('left', ('h2 tw', 'un juicio de verdad', 'Un juicio de verdad'), ('h3', 'pruebas, abogados', 'Pruebas · abogados · defensa'),
          ('h3 amber', 'sus propios documentos', 'Con sus propios documentos', G)))
sc("En agosto de 1945, Estados Unidos, Gran Bretaña, Francia y la Unión Soviética firmaron en Londres el estatuto del Tribunal Militar Internacional. "
   "Por primera vez se definían como delitos los crímenes contra la paz, los crímenes de guerra y los crímenes contra la humanidad.", I,
   bg='documentos',
   html=H('left', ('date', 'en agosto de 1945', 'Londres, agosto de 1945'), ('h3', 'crimenes contra la paz', 'Crímenes contra la paz'),
          ('h3', 'crimenes de guerra', 'Crímenes de guerra'), ('h2 red tw', 'crimenes contra la humanidad', 'Crímenes contra la humanidad', G)))
sc("Eligieron Núremberg por dos razones. Su Palacio de Justicia había sobrevivido a los bombardeos y tenía una cárcel al lado. "
   "Y era la ciudad de los grandes congresos del partido nazi, donde se habían aprobado en 1935 las leyes raciales contra los judíos.", I,
   bg='palacio',
   html=H('left', ('h3', 'palacio de justicia', 'Un Palacio de Justicia intacto'), ('h3', 'una carcel al lado', 'Con cárcel al lado'),
          ('h2 tw', 'los grandes congresos', 'La ciudad de los congresos nazis', G)))

# ======================= LOS ACUSADOS =======================
sc("Se acusó a 24 dirigentes. Hitler, Himmler y Goebbels ya estaban muertos. El jefe del Frente del Trabajo, Robert Ley, se ahorcó en su celda antes del juicio. "
   "El industrial Gustav Krupp estaba demasiado enfermo. Martin Bormann, desaparecido, fue juzgado en ausencia.", I,
   bg='acusados',
   html=H('left', ('big', 'a 24 dirigentes', '24'), ('h3 dim', 'hitler, himmler y goebbels', 'Hitler, Himmler, Goebbels: muertos'),
          ('h3', 'juzgado en ausencia', 'Bormann, juzgado en ausencia', G)))
sc("En el banquillo se sentaron 21 hombres. Entre ellos, Hermann Göring, el número dos del régimen; Rudolf Hess, que había volado a Escocia en 1941; el ministro de Exteriores, Joachim von Ribbentrop; "
   "los jefes militares Keitel y Jodl, y el arquitecto Albert Speer.", I,
   bg='acusados',
   html=H('left', ('h2 tw', 'hermann goring', 'Hermann Göring'), ('h3', 'rudolf hess', 'Rudolf Hess · Ribbentrop'),
          ('h3 dim', 'keitel y jodl', 'Keitel · Jodl · Speer…', G)))
sc("Antes del juicio, un psicólogo estadounidense, Gustave Gilbert, les hizo test de inteligencia. Casi todos dieron resultados por encima de la media. Göring sacó uno de los más altos. "
   "No eran monstruos ignorantes: eran hombres preparados que habían elegido el crimen.", T,
   bg='celdas',
   html=H('left', ('h3', 'gustave gilbert', 'El psicólogo Gustave Gilbert'), ('h3', 'por encima de la media', 'Inteligencia por encima de la media'),
          ('h2 red tw', 'habian elegido el crimen', 'Eligieron el crimen', G)))

sc("Tras el suicidio de Ley, los estadounidenses vigilaron a los presos día y noche. Un guardia miraba cada celda por una ventanilla, sin descanso. "
   "Las luces no se apagaban del todo, y los presos tenían que dormir con las manos fuera de la manta.", I,
   bg='celdas',
   html=H('left', ('h3', 'dia y noche', 'Vigilados día y noche'), ('h3', 'por una ventanilla', 'Un guardia por celda'),
          ('h2 amber tw', 'con las manos fuera', 'Las manos, fuera de la manta', G)))
sc("Rudolf Hess dijo que había perdido la memoria. No reconocía a sus antiguos compañeros. Pero el 30 de noviembre de 1945, cuando el tribunal estudiaba si podía ser juzgado, "
   "se levantó y confesó que la amnesia había sido una táctica. El tribunal lo declaró apto para el juicio.", I,
   bg='acusados',
   html=H('left', ('h2 tw', 'rudolf hess', 'Rudolf Hess'), ('h3', 'perdido la memoria', '«He perdido la memoria»'),
          ('h3 amber', 'una tactica', 'Era una táctica', G)))

# ======================= EL JUICIO =======================
sc("El juicio empezó el 20 de noviembre de 1945, en la sala 600 del Palacio de Justicia. Cuatro jueces principales, uno por cada potencia vencedora. "
   "Todo se traducía simultáneamente a cuatro idiomas con auriculares: fue la primera vez que se usó la traducción simultánea en un gran juicio.", I,
   bg='sala',
   html=H('left', ('date', 'el 20 de noviembre de 1945', '20 de noviembre de 1945'), ('h2 tw', 'la sala 600', 'Sala 600'),
          ('h3 amber', 'traduccion simultanea', 'Primera traducción simultánea', G)))
sc("El fiscal jefe estadounidense, Robert Jackson, abrió la acusación con un discurso histórico. Dijo que las cuatro potencias, vencedoras y heridas, renunciaban a la venganza "
   "y entregaban voluntariamente a sus enemigos al juicio de la ley.", I,
   side='right',
   html=H('left', ('h2 tw', 'robert jackson', 'Robert Jackson'), ('q', 'renunciaban a la venganza', '«Renunciamos a la venganza…»', G)))
sc("Todos los acusados se declararon no culpables. La mayoría se defendió igual: no sabían nada, o solo cumplían órdenes. Pero los fiscales tenían algo que los acusados no esperaban: "
   "toneladas de documentos firmados por ellos mismos.", T,
   bg='documentos',
   html=H('left', ('h3', 'no culpables', 'Todos: «no culpable»'), ('h3 dim', 'solo cumplian ordenes', '«Solo cumplía órdenes»'),
          ('h2 red tw', 'toneladas de documentos', 'Toneladas de documentos suyos', G)))
sc("El 29 de noviembre, el tribunal proyectó una película filmada por los aliados en los campos de concentración liberados. Las luces se apagaron. "
   "Algunos acusados miraron la pantalla; otros apartaron la vista. Hans Frank, el gobernador de Polonia, lloró.", M,
   bg='sala',
   html=H('left', ('date', 'el 29 de noviembre', '29 de noviembre de 1945'), ('h2 tw', 'proyecto una pelicula', 'La película de los campos'),
          ('h3 red', 'apartaron la vista', 'Algunos apartaron la vista', G)))
sc("Pasaron por la sala decenas de testigos. Uno de ellos era español: Francisco Boix, un fotógrafo catalán deportado a Mauthausen, que había escondido negativos de las SS con ayuda de otros presos. "
   "Sus fotos sirvieron como prueba contra los acusados.", I,
   bg='boix',
   html=H('left', ('h2 tw', 'francisco boix', 'Francisco Boix'), ('h3', 'mauthausen', 'Fotógrafo, preso en Mauthausen'),
          ('h3 amber', 'sirvieron como prueba', 'Sus fotos, prueba en Núremberg', G)))
sc("En enero de 1946 declaró una superviviente francesa de Auschwitz, Marie-Claude Vaillant-Couturier, miembro de la Resistencia. Contó las selecciones, el hambre y cómo llegaban los trenes. "
   "Al terminar, pasó por delante del banquillo y miró a los acusados a la cara.", T,
   bg='sala',
   html=H('left', ('h2 tw', 'marie-claude vaillant-couturier', 'Marie-Claude Vaillant-Couturier'), ('h3', 'superviviente francesa', 'Superviviente de Auschwitz'),
          ('h3 amber', 'a la cara', 'Los miró a la cara', G)))
sc("También declaró Otto Ohlendorf, jefe de uno de los Einsatzgruppen, las unidades que mataban detrás del frente. Cuando le preguntaron cuántas personas había asesinado su grupo en un año, "
   "respondió con calma: unas 90.000.", T,
   bg='documentos',
   html=H('left', ('h2 tw', 'otto ohlendorf', 'Otto Ohlendorf'), ('h3', 'einsatzgruppen', 'Jefe de un Einsatzgruppe'),
          ('h2 red tw', 'unas 90.000', '«Unas 90.000»', G)))
sc("Otro testimonio estremeció a la sala: el del excomandante de Auschwitz, Rudolf Höss, llamado como testigo de la defensa. Describió con frialdad, casi como un trámite administrativo, "
   "cómo se organizaba el asesinato en masa en el campo.", T,
   bg='sala',
   html=H('left', ('h2 tw', 'rudolf hoss', 'Rudolf Höss'), ('h3', 'testigo de la defensa', 'Testigo de la defensa'), ('h3 red', 'con frialdad', 'Con frialdad administrativa', G)))
sc("Hans Frank, el gobernador de la Polonia ocupada, fue el único que pareció arrepentirse en la sala. En abril de 1946 dijo una frase que se haría famosa: "
   "«Pasarán mil años y esta culpa de Alemania no se habrá borrado». Más tarde, al final del juicio, matizó sus palabras.", I,
   bg='acusados',
   html=H('left', ('h2 tw', 'hans frank', 'Hans Frank'), ('q', 'pasaran mil años', '«Pasarán mil años y esta culpa<br>no se habrá borrado»', G)))
sc("El almirante Karl Dönitz, sucesor de Hitler durante unos días, fue acusado de ordenar una guerra submarina sin límites. Su abogado presentó una declaración del almirante estadounidense Chester Nimitz: "
   "Estados Unidos había hecho lo mismo en el Pacífico. Ese cargo no se tuvo en cuenta en su condena.", I,
   bg='acusados',
   html=H('left', ('h2 tw', 'karl donitz', 'Karl Dönitz'), ('h3', 'chester nimitz', 'La declaración de Nimitz'),
          ('h3 amber', 'estados unidos habia hecho lo mismo', '«EE. UU. hizo lo mismo»', G)))
sc("Göring fue el acusado más combativo. Discutía con los fiscales, se burlaba de los testigos y durante días pareció dominar la sala. "
   "Pero el fiscal británico, David Maxwell Fyfe, lo arrinconó con documentos que demostraban que conocía los asesinatos.", T,
   bg='acusados',
   html=H('left', ('h3', 'el acusado mas combativo', 'Göring, el más combativo'), ('h3', 'david maxwell fyfe', 'El fiscal Maxwell Fyfe'),
          ('h2 red tw', 'lo arrincono', 'Acorralado por sus documentos', G)))
sc("Albert Speer eligió otra estrategia: reconoció una responsabilidad general por haber formado parte del régimen, pero negó conocer el Holocausto. "
   "Esa actitud le salvó la vida. Décadas después, los historiadores demostrarían que sabía mucho más de lo que admitió.", I,
   bg='acusados',
   html=H('left', ('h2 tw', 'albert speer', 'Albert Speer'), ('h3', 'una responsabilidad general', '«Responsabilidad general»'),
          ('h3 red', 'sabia mucho mas', 'Sabía mucho más', G)))

# ======================= LA SENTENCIA =======================
sc("Después de casi once meses, el 30 de septiembre y el 1 de octubre de 1946, el tribunal leyó la sentencia. Doce acusados fueron condenados a muerte, incluido Bormann en ausencia. "
   "Siete recibieron penas de cárcel. Y tres fueron absueltos.", T,
   bg='sala',
   html=H('center', ('h3', 'casi once meses', 'Casi once meses de juicio'), ('h2 red', 'doce acusados', '12 condenas a muerte'),
          ('h3', 'siete recibieron penas', '7 cárcel · 3 absueltos', G)))
sc("Fueron condenados a la horca: Göring, Ribbentrop, Keitel, Kaltenbrunner, Rosenberg, Frank, Frick, Streicher, Sauckel, Jodl y Seyss-Inquart. "
   "Hess, Funk y Raeder, a cadena perpetua. Speer y Schirach, a veinte años. Neurath, a quince. Dönitz, a diez.", I,
   bg='acusados',
   html=H('left', ('h3 red', 'condenados a la horca', 'Horca: 11 presentes + Bormann'), ('h3', 'cadena perpetua', 'Perpetua: Hess · Funk · Raeder'),
          ('h3 dim', 'speer y schirach', 'Speer · Schirach 20 · Neurath 15 · Dönitz 10', G)))
sc("Los absueltos fueron el banquero Hjalmar Schacht, el político Franz von Papen y el locutor de radio Hans Fritzsche. Muchos alemanes y soviéticos no entendieron esas absoluciones. "
   "El juez soviético firmó un voto en contra.", I,
   bg='sala',
   html=H('left', ('h3', 'hjalmar schacht', 'Absueltos: Schacht · Papen · Fritzsche'), ('h2 tw', 'voto en contra', 'El juez soviético, en contra', G)))
sc("Keitel y Jodl pidieron que los fusilaran, como a soldados, en lugar de ahorcarlos. Göring pidió lo mismo. El tribunal se negó: la horca era la pena para los criminales comunes.", T,
   bg='celdas',
   html=H('left', ('h3', 'que los fusilaran', 'Pidieron ser fusilados'), ('h2 red tw', 'el tribunal se nego', 'Denegado: la horca', G)))

# ======================= LA NOCHE DEL 15 =======================
sc("La ejecución se fijó para la madrugada del 16 de octubre. Pero la noche anterior, dos horas antes, un guardia oyó ruidos en la celda de Göring. Cuando entraron, se estaba muriendo: "
   "había mordido una cápsula de cianuro.", T,
   bg='celdas',
   html=H('left', ('date', 'la noche anterior', '15 de octubre, noche'), ('h3', 'la celda de goring', 'La celda de Göring'),
          ('h2 red tw', 'una capsula de cianuro', 'Una cápsula de cianuro', G)))
sc("Nunca se ha sabido con certeza cómo consiguió el veneno. Pudo tenerlo escondido desde su captura. En 2005, un antiguo guardia estadounidense, Herbert Lee Stivers, contó que él le había pasado sin saberlo una pluma con algo dentro, "
   "a petición de una joven alemana.", I,
   bg='celdas',
   html=H('left', ('h3', 'nunca se ha sabido', '¿Cómo lo consiguió?'), ('h3', 'herbert lee stivers', 'Herbert Lee Stivers (2005)'),
          ('h2 amber tw', 'una pluma con algo dentro', '«Una pluma con algo dentro»', G)))

# ======================= LAS EJECUCIONES =======================
sc("A la una y once minutos de la madrugada del 16 de octubre, el primero en subir fue Ribbentrop. Después Keitel, Kaltenbrunner, Rosenberg, Frank, Frick, Streicher, Sauckel, Jodl y Seyss-Inquart. "
   "El verdugo era un sargento estadounidense, John C. Woods.", T,
   bg='palacio',
   html=H('left', ('date', 'a la una y once minutos', '16 de octubre · 1:11'), ('h3', 'ribbentrop', 'El primero: Ribbentrop'),
          ('h2 tw', 'john c. woods', 'El verdugo: John C. Woods', G)))
sc("Las ejecuciones no fueron limpias. Por cómo se prepararon las cuerdas y las trampillas, algunos condenados tardaron varios minutos en morir. "
   "Julius Streicher, el editor del periódico antisemita «Der Stürmer», subió gritando «Heil Hitler».", M,
   bg='palacio',
   html=H('left', ('h3', 'no fueron limpias', 'No fueron limpias'), ('h3 red', 'varios minutos', 'Varios minutos de agonía'),
          ('h2 tw', 'julius streicher', 'Streicher: «Heil Hitler»', G)))
sc("Hacia las tres menos cuarto todo había terminado. Los militares fotografiaron los cuerpos para que quedara constancia de las muertes, y también el de Göring. "
   "Esas fotos se publicaron. Aquí no las vamos a mostrar.", M,
   bg='palacio',
   html=H('center', ('h3', 'fotografiaron los cuerpos', 'Fotografiados para dar constancia'), ('h2 tw', 'no las vamos a mostrar', 'Aquí no las mostraremos', G)))

sc("Al ahorcamiento asistieron unas pocas personas: oficiales de las cuatro potencias, un médico, dos capellanes y ocho periodistas, dos por cada país vencedor. "
   "Nadie más. Fuera, la ciudad dormía entre ruinas.", I,
   bg='palacio',
   html=H('left', ('h3', 'las cuatro potencias', 'Oficiales de las cuatro potencias'), ('h3', 'ocho periodistas', 'Ocho periodistas'),
          ('h3 dim', 'la ciudad dormia', 'La ciudad dormía', G)))

# ======================= LOS CUERPOS =======================
sc("Y ahora, la pregunta que pocos conocen: ¿qué se hizo con aquellos once cuerpos? Los aliados tenían un miedo muy concreto: que sus tumbas se convirtieran en lugares de peregrinación para los nazis que quedaban.", T,
   bg='documentos',
   html=H('center', ('h3', 'que se hizo', '¿Qué se hizo con los cuerpos?'), ('h2 red tw', 'lugares de peregrinacion', 'Que no hubiera tumbas que venerar', G)))
sc("Esa misma mañana, los once ataúdes se cargaron en camiones del ejército estadounidense y salieron de Núremberg con escolta, sin decir adónde iban. "
   "Su destino era Múnich, a unos 170 kilómetros.", T,
   bg='camiones',
   html=H('left', ('h3', 'los once ataudes', 'Once ataúdes'), ('h3', 'sin decir adonde', 'Destino secreto'), ('h2 tw', 'munich', 'Múnich', G)))
sc("Allí los llevaron al crematorio del Cementerio del Este, el Ostfriedhof. Al personal se le dijo que eran cuerpos de soldados estadounidenses. "
   "Los incineraron en secreto, vigilados por oficiales de las cuatro potencias, para que nadie pudiera quedarse con un resto.", I,
   bg='munich',
   html=H('left', ('h3', 'el ostfriedhof', 'Crematorio del Ostfriedhof'), ('h3', 'soldados estadounidenses', '«Soldados estadounidenses»'),
          ('h2 amber tw', 'las cuatro potencias', 'Vigilados por las cuatro potencias', G)))
sc("Después, de noche, sus cenizas se arrojaron a un pequeño arroyo que desemboca en el río Isar, que atraviesa Múnich, la ciudad donde Hitler había empezado su carrera política. "
   "No quedó ninguna tumba, ninguna lápida, ningún resto que pudiera visitarse.", M,
   bg='isar',
   html=H('center', ('h2 tw', 'el rio isar', 'El río Isar'), ('h3 dim', 'la ciudad donde hitler', 'La ciudad donde empezó Hitler'),
          ('h2 red tw', 'ninguna tumba', 'Ninguna tumba · ninguna lápida', G)))
sc("Los aliados aplicaron la misma idea a otros. Himmler, que se suicidó al ser capturado por los británicos en 1945, fue enterrado en una fosa sin marcar en un bosque cerca de Lüneburg. "
   "Nadie sabe dónde. Y las cenizas de Adolf Eichmann, ahorcado en Israel en 1962, se arrojaron al mar fuera de las aguas israelíes.", I,
   bg='mar',
   html=timeline([('1945', 'Himmler: fosa sin marcar', 'himmler'), ('1946', 'Núremberg: cenizas al Isar', 'los aliados aplicaron'), ('1962', 'Eichmann: cenizas al mar', 'adolf eichmann')], title='Sin tumbas'))

# ======================= HESS Y SPANDAU =======================
sc("Pero hubo una excepción, y demostró que el miedo estaba justificado. Rudolf Hess cumplió su cadena perpetua en la cárcel berlinesa de Spandau, adonde llegaron en 1947 los siete condenados a prisión. Los demás fueron saliendo. Desde 1966 fue su único preso. "
   "Murió allí en 1987, con 93 años: se ahorcó con un cable eléctrico.", I,
   bg='spandau',
   html=H('left', ('h2 tw', 'rudolf hess', 'Rudolf Hess'), ('h3', 'su unico preso', 'Único preso de Spandau desde 1966'),
          ('h3 dim', 'murio alli en 1987', 'Muere en 1987, con 93 años', G)))
sc("Para que no se convirtiera en un santuario, la cárcel de Spandau fue demolida poco después. Pero Hess fue enterrado en la tumba familiar de un pueblo bávaro, Wunsiedel. "
   "Y durante años, miles de neonazis de toda Europa peregrinaron allí cada aniversario de su muerte.", T,
   bg='spandau',
   html=H('left', ('h3', 'fue demolida', 'Spandau, demolida'), ('h3', 'wunsiedel', 'Tumba en Wunsiedel'),
          ('h2 red tw', 'miles de neonazis', 'Miles de neonazis cada año', G)))
sc("En 2011, con el acuerdo de la familia, su tumba se levantó. Sus restos fueron incinerados y las cenizas se esparcieron en el mar. La lápida, que decía «Lo he osado», fue destruida.", I,
   bg='mar',
   html=H('left', ('date', 'en 2011', '2011'), ('h3', 'su tumba se levanto', 'Se levanta la tumba'), ('h2 amber tw', 'en el mar', 'Cenizas al mar', G)))

sc("Quedaba un nombre: Martin Bormann, condenado a muerte en ausencia. Durante décadas se le buscó por medio mundo. En 1972, unas obras en Berlín sacaron a la luz unos restos cerca de la estación de Lehrter. "
   "En 1998, un análisis de ADN confirmó que eran suyos: había muerto en mayo de 1945, al huir del búnker.", I,
   bg='documentos',
   html=timeline([('1946', 'Condenado en ausencia', 'condenado a muerte'), ('1972', 'Restos en Berlín', 'en 1972'), ('1998', 'El ADN lo confirma', 'en 1998')], title='Martin Bormann'))
sc("Y se hizo con él lo mismo que con los demás. En 1999, sus restos fueron incinerados y las cenizas se esparcieron en el mar Báltico. Ninguno de los condenados de Núremberg tiene hoy una tumba.", M,
   bg='mar',
   html=H('center', ('date', 'en 1999', '1999'), ('h2 tw', 'el mar baltico', 'Cenizas al Báltico'), ('h3 red', 'una tumba', 'Ningún condenado tiene tumba', G)))
sc("¿Y el verdugo? John C. Woods presumió siempre de su trabajo en Núremberg. Murió en 1950, en las islas Marshall, electrocutado mientras reparaba un tendido eléctrico.", I,
   bg='palacio',
   html=H('left', ('h2 tw', 'john c. woods', 'John C. Woods'), ('h3', 'murio en 1950', 'Muere en 1950'), ('h3 dim', 'electrocutado', 'Electrocutado en las islas Marshall', G)))

# ======================= DESPUÉS DE NÚREMBERG =======================
sc("El gran juicio de Núremberg fue solo el primero. Entre 1946 y 1949, los estadounidenses celebraron en la misma sala doce juicios más: contra médicos, jueces, industriales, generales y responsables de las SS. "
   "Uno de ellos fue el juicio de los médicos, del que hablamos en el capítulo de Mengele.", I,
   bg='sala',
   html=H('left', ('h3', 'doce juicios mas', '12 juicios más (1946-1949)'), ('h3 dim', 'medicos, jueces, industriales', 'Médicos · jueces · industriales · SS'),
          ('h2 tw', 'el juicio de los medicos', 'El juicio de los médicos', G)))
sc("Pero con la Guerra Fría, el interés por juzgar a los nazis se enfrió. Muchos condenados a largas penas salieron a principios de los años cincuenta. "
   "Miles de responsables nunca fueron juzgados y rehicieron su vida en la nueva Alemania.", T,
   bg='documentos',
   html=H('left', ('h3', 'la guerra fria', 'Llega la Guerra Fría'), ('h3', 'salieron a principios', 'Liberados en los años 50'),
          ('h2 red tw', 'nunca fueron juzgados', 'Miles, nunca juzgados', G)))
sc("Aun así, Núremberg cambió el derecho para siempre. Estableció que «cumplir órdenes» no libra de la culpa, y que un jefe de Estado puede ser juzgado por crímenes contra la humanidad. "
   "De aquella sala salió la idea que, en 2002, dio lugar a la Corte Penal Internacional de La Haya.", I,
   bg='sala',
   html=H('left', ('h3', 'cumplir ordenes', '«Cumplir órdenes» no excusa'), ('h3', 'un jefe de estado', 'Los jefes de Estado pueden ser juzgados'),
          ('h2 amber tw', 'la corte penal internacional', '2002: Corte Penal Internacional', G)))
sc("Hoy, la sala 600 forma parte de un museo, el Memorium de los Juicios de Núremberg. Hasta 2020 se seguían celebrando allí juicios ordinarios. "
   "Cada año la visitan decenas de miles de personas.", I,
   bg='sala',
   html=H('left', ('h2 tw', 'la sala 600', 'La sala 600, hoy'), ('h3', 'memorium', 'Memorium Nürnberger Prozesse'), ('h3 dim', 'hasta 2020', 'Juicios ordinarios hasta 2020', G)))

# ======================= CIERRE =======================
sc("Núremberg no fue perfecto. Fue un juicio de vencedores, y los crímenes de los aliados, como la matanza soviética de Katyn, que Moscú intentó atribuir a los alemanes, quedaron fuera. Pero por primera vez, en lugar de una venganza sin preguntas, hubo pruebas, defensa y sentencias razonadas.", M,
   bg='sala',
   html=H('center', ('h3', 'no fue perfecto', 'No fue perfecto…'), ('h3 dim', 'un juicio de vencedores', 'Un juicio de vencedores'),
          ('h2 amber tw', 'pruebas, defensa y sentencias', 'Pero con pruebas, defensa y sentencias', G)))
sc("Porque la mejor respuesta a la barbarie no fue la venganza, sino la ley. Y la mejor forma de que no tuvieran santuarios fue que no quedara de ellos nada que venerar.", M,
   bg='palacio',
   html=H('center', ('q', 'la mejor respuesta a la barbarie', 'La mejor respuesta a la barbarie no fue la venganza,<br>sino la ley.')))
sc("En el próximo capítulo saltamos al Pacífico: Iwo Jima, la isla de la foto más famosa de la guerra. Lo que hay detrás de aquella bandera. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿crees que fue justo el juicio de Núremberg?", M,
   bg='sala',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Iwo Jima</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: United States Holocaust Memorial Museum, Memorium Nürnberger Prozesse, Harvard Law School (Nuremberg Trials Project), '
        'actas del Tribunal Militar Internacional (Avalon Project), Encyclopaedia Britannica, Gustave M. Gilbert («Diario de Núremberg»). '
        'Imágenes: NARA, US Army, Bundesarchiv y Wikimedia Commons (créditos en la descripción). Sin fotos de los ejecutados.</div></div>')

spec = dict(title='Juicios de Núremberg', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/goring_hess2.jpg', 'fx': 0.62, 'fy': 0.5, 'zoom': 1.6, 'l2size': 112, 'l1': 'Sin tumba', 'l2': 'para siempre'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
