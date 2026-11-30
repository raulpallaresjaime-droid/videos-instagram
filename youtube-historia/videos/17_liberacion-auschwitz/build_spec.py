# Genera spec.json del episodio 17 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada explícito. Ni cadáveres ni fosas: se cuenta con los supervivientes, los objetos y los testigos.
# Cifras: Memorial de Auschwitz (auschwitz.org), USHMM, Franciszek Piper (1992). Las discutidas van con «unos», «casi».
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'puerta'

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
sc("27 de enero de 1945. Hace un frío terrible en el sur de Polonia. Unos soldados soviéticos con capas blancas de camuflaje avanzan entre la nieve hacia unas alambradas. "
   "No saben qué hay al otro lado. Nadie les ha dicho que están a punto de entrar en el mayor lugar de asesinato de la historia.", T,
   bg='nieve', shade=True,
   html=H('center', ('date', 0, '27 de enero de 1945'), ('big', 0.3, 'Auschwitz'),
          ('h2 red tw', 'el mayor lugar de asesinato', 'No sabían lo que iban a encontrar', 'margin-top:20px')))
sc("Esta es la historia de la liberación de Auschwitz. De lo que encontraron aquellos soldados, de los que seguían vivos dentro, y de los que nunca llegaron a ese día.", M,
   bg='puerta', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 17'), ('h1', 'la liberacion de auschwitz', 'La liberación'),
          ('date', 'nunca llegaron', 'Lo que encontraron los soldados', G)))

# ======================= ENERO DE 1945 =======================
sc("A principios de 1945, la guerra estaba perdida para Alemania. El 12 de enero, el Ejército Rojo lanzó una enorme ofensiva desde el río Vístula. "
   "En pocos días, sus carros avanzaban hacia el oeste a toda velocidad, y Auschwitz quedaba de pronto en su camino.", I,
   bg='frente',
   html=H('left', ('date', 'el 12 de enero', '12 de enero de 1945'), ('h2 tw', 'una enorme ofensiva', 'Ofensiva soviética del Vístula'),
          ('h3 red', 'auschwitz quedaba', 'Auschwitz, en su camino', G)))
sc("Auschwitz no era un solo campo. Era un complejo enorme: Auschwitz I, el campo principal; Birkenau, el gran centro de exterminio; Monowitz, junto a una fábrica de la empresa IG Farben; "
   "y decenas de subcampos repartidos por la región.", I,
   bg='aereo',
   html=H('left', ('h3', 'auschwitz i', 'Auschwitz I · campo principal'), ('h3 red', 'birkenau', 'Birkenau · exterminio'),
          ('h3', 'monowitz', 'Monowitz · IG Farben'), ('h3 dim', 'decenas de subcampos', '+ decenas de subcampos', G)))
sc("Desde 1940, los nazis habían deportado allí a unos 1,3 millones de personas. Al menos 1,1 millones fueron asesinadas, casi un millón de ellas judías. "
   "También murieron allí polacos, gitanos, prisioneros de guerra soviéticos y presos de toda Europa.", M,
   bg='rampa',
   html=H('center', ('h3 dim', 'unos 1,3 millones', '≈ 1.300.000 deportados'), ('big red', 'al menos 1,1 millones', '1.100.000'),
          ('h3', 'casi un millon', 'asesinados · casi un millón, judíos', G)))

# ======================= BORRAR LAS HUELLAS =======================
sc("Pero cuando llegaron los soviéticos, las cámaras de gas ya no funcionaban. Desde el otoño de 1944, las SS sabían que la guerra estaba perdida, "
   "y empezaron a borrar las huellas de lo que habían hecho.", T,
   bg='birkenau',
   html=H('left', ('date', 'otono de 1944', 'Otoño de 1944'), ('h2 tw', 'borrar las huellas', 'Borrar las huellas')))
sc("En noviembre dejaron de gasear a los presos. Empezaron a desmontar los crematorios para que no quedara rastro. Quemaron montañas de documentos: "
   "listas de deportados, registros, fichas. Querían que el mundo no pudiera saber nunca cuántos habían muerto.", T,
   bg='documentos',
   html=H('left', ('date', 'en noviembre', 'Noviembre de 1944'), ('h3', 'desmontar los crematorios', 'Desmontan los crematorios'),
          ('h3', 'quemaron montanas', 'Queman los archivos'), ('h3 red', 'cuantos habian muerto', 'Que nadie sepa cuántos', G)))
sc("Un mes antes, en octubre, los presos del Sonderkommando, los que eran obligados a trabajar en los crematorios, se habían rebelado. "
   "Sabían que las SS acabarían matándolos como testigos. Incendiaron el crematorio IV. Casi todos murieron en la revuelta o fueron ejecutados.", T,
   bg='birkenau',
   html=H('left', ('date', 'en octubre', '7 de octubre de 1944'), ('h2 tw', 'se habian rebelado', 'La revuelta del Sonderkommando'),
          ('h3 red', 'incendiaron el crematorio iv', 'Crematorio IV en llamas', G)))
sc("Algunos de aquellos hombres enterraron cerca de los crematorios botellas y latas con notas escritas a escondidas. Contaban lo que habían visto, para que alguien lo encontrara algún día. "
   "Varios de esos manuscritos aparecieron después de la guerra.", M,
   bg='documentos',
   html=H('center', ('h3', 'botellas y latas', 'Notas enterradas en latas'), ('h2 amber tw', 'para que alguien lo encontrara', '«Para que alguien lo encuentre»', G)))

# ======================= LA ÚLTIMA LISTA =======================
sc("El 17 de enero de 1945 se pasó en Auschwitz la última lista. Ese día había en el complejo y sus subcampos unos 67.000 presos. "
   "Esa misma noche empezó la evacuación.", T,
   bg='barracones',
   html=H('center', ('date', 'el 17 de enero', '17 de enero de 1945 · última lista'), ('big', 'unos 67.000', '67.000'),
          ('h3 red', 'empezo la evacuacion', 'Empieza la evacuación', G)))
sc("Las SS no querían que ningún preso capaz de caminar cayera en manos de los soviéticos. Podían seguir trabajando para Alemania. Y podían contar lo que habían visto. "
   "Así que los sacaron a pie, en columnas, en pleno invierno.", T,
   bg='nieve',
   html=H('left', ('h3', 'capaz de caminar', 'Todos los que podían andar'), ('h3', 'seguir trabajando', 'Mano de obra'),
          ('h3 red', 'podian contar', 'Testigos', G)))
sc("Entre el 17 y el 21 de enero salieron unos 56.000 presos. Muchos llevaban solo el uniforme de rayas, unos zuecos de madera y una manta. "
   "Caminaron decenas de kilómetros sobre la nieve, a veces a veinte grados bajo cero, hacia las estaciones de Gliwice y Wodzislaw.", M,
   bg='marcha',
   html=H('center', ('date', 'entre el 17 y el 21', '17-21 de enero'), ('big red', 'unos 56.000', '56.000'),
          ('h3', 'a veinte grados bajo cero', 'A pie · en la nieve · −20 °C', G)))
sc("Las SS disparaban a quien se quedaba atrás. Los supervivientes contaban que, durante días, el camino quedó marcado por los que caían. "
   "Por eso aquellas columnas se recuerdan con un nombre terrible: las marchas de la muerte.", M,
   bg='marcha',
   html=H('center', ('h3', 'disparaban', 'Quien se quedaba atrás…'), ('h1 red', 'las marchas de la muerte', 'Las marchas de la muerte', G)))
sc("En las estaciones los subieron a vagones de mercancías abiertos, sin comida, bajo la nieve, rumbo a otros campos: Gross-Rosen, Buchenwald, Mauthausen, Bergen-Belsen. "
   "Se calcula que en la evacuación de Auschwitz murieron hasta 15.000 personas.", M,
   bg='tren',
   html=H('left', ('h3', 'vagones de mercancias abiertos', 'Vagones abiertos'), ('h3 dim', 'gross-rosen', 'Gross-Rosen · Buchenwald · Mauthausen · Bergen-Belsen'),
          ('h2 red tw', 'hasta 15.000', 'Hasta 15.000 muertos', G)))

# ======================= LOS QUE SE QUEDARON =======================
sc("En el campo se quedaron los que no podían andar: unos 9.000 enfermos, agotados, niños. Las SS los dejaron atrás pensando que morirían solos. "
   "Hubo órdenes de matarlos, y en algunos lugares los guardias asesinaron a cientos antes de huir. Pero no hubo tiempo para acabar con todos.", T,
   bg='barracones',
   html=H('left', ('h2 tw', 'se quedaron', 'Los que se quedaron'), ('h3', 'unos 9.000', '≈ 9.000 enfermos y niños'),
          ('h3 red', 'no hubo tiempo', 'No hubo tiempo de matarlos a todos', G)))
sc("Durante diez días, Auschwitz quedó en un extraño vacío. Los guardias iban y venían, cada vez menos. No había comida ni calefacción. "
   "Los presos rebuscaban algo que comer, derretían nieve para beber y se ayudaban unos a otros como podían.", M,
   bg='nieve',
   html=H('center', ('h2 tw', 'durante diez dias', 'Diez días de vacío'), ('h3', 'no habia comida', 'Sin comida · sin calefacción'),
          ('h3 amber', 'se ayudaban', 'Se ayudaban como podían', G)))
sc("El 20 de enero, las SS volaron con explosivos los crematorios II y III, que ya estaban medio desmontados. Unos días después prendieron fuego a los almacenes donde guardaban lo que robaban a los deportados. "
   "El 26 de enero, la víspera de la liberación, volaron el último crematorio.", T,
   bg='ruinas',
   html=timeline([('20 ene', 'Vuelan los crematorios II y III', 'el 20 de enero'), ('23 ene', 'Arden los almacenes', 'prendieron fuego'),
                  ('26 ene', 'Vuelan el último crematorio', 'el 26 de enero')], title='Destruir las pruebas'))

# ======================= PRIMO LEVI =======================
sc("Uno de los presos que se quedaron era un químico italiano de 25 años: Primo Levi. Estaba en la enfermería de Monowitz, enfermo de escarlatina. "
   "Esa enfermedad le salvó la vida: muchos de los que se fueron en la marcha murieron, entre ellos su mejor amigo, Alberto.", M,
   side='right',
   html=H('left', ('h2 tw', 'primo levi', 'Primo Levi'), ('h3', 'un quimico italiano', 'Químico italiano · 25 años'),
          ('h3 amber', 'escarlatina', 'La escarlatina le salvó', G), ('h3 dim', 'alberto', 'Su amigo Alberto murió en la marcha')))
sc("Años después lo contó en sus libros. Describió aquellos diez días en la enfermería, entre enfermos que morían en las literas de al lado, "
   "y cómo él y otros dos presos consiguieron una estufa y unas patatas para sobrevivir hasta el final.", M,
   bg='barracones',
   html=H('center', ('h3', 'aquellos diez dias', 'Diez días en la enfermería'), ('h2 amber tw', 'para sobrevivir', 'Una estufa y unas patatas', G)))

# ======================= 27 DE ENERO =======================
sc("Mientras tanto, el 60.º Ejército soviético combatía alrededor de la ciudad de Oswiecim, el nombre polaco de Auschwitz. Los alemanes se defendían en las carreteras y los bosques. "
   "En los combates de aquellos días murieron 231 soldados soviéticos, según el Memorial de Auschwitz.", T,
   bg='frente',
   html=H('left', ('date', 'el 60.', '60.º Ejército soviético'), ('h3', 'oswiecim', 'Oświęcim = Auschwitz'),
          ('h2 red tw', '231 soldados', '231 soldados soviéticos muertos', G)))
sc("La mañana del 27 de enero, los primeros soldados llegaron a Monowitz. Por la tarde, a Birkenau y al campo principal. "
   "No era una operación para liberar un campo: para ellos, era un punto más en el mapa de su avance.", T,
   bg='nieve',
   html=timeline([('Mañana', 'Monowitz', 'la manana del 27'), ('Tarde', 'Birkenau y Auschwitz I', 'por la tarde')], title='27 de enero de 1945'))
sc("Uno de aquellos soldados era el teniente Iván Martyniushkin, de 21 años. Muchos años después recordaba que, al ver a los presos detrás de las alambradas, "
   "al principio no entendió qué era aquel lugar. Después vio sus caras: estaban agotados, consumidos por el hambre.", M,
   side='right',
   html=H('left', ('h2 tw', 'ivan martyniushkin', 'Iván Martyniushkin'), ('h3', 'de 21 anos', 'Teniente · 21 años'),
          ('h3 red', 'consumidos por el hambre', '«Consumidos por el hambre»', G)))
sc("Otro oficial, el comandante Anatoli Shapiro, un judío ucraniano, contó que su batallón fue de los primeros en entrar y que él mismo abrió una de las puertas. "
   "Recordaba el olor, el silencio y a unos presos que no creían que aquellos soldados fueran de verdad.", M,
   bg='puerta',
   html=H('left', ('h2 tw', 'anatoli shapiro', 'Anatoli Shapiro'), ('h3', 'un judio ucraniano', 'Comandante · judío ucraniano'),
          ('h3 amber', 'abrio una de las puertas', 'Abrió una de las puertas', G)))
sc("Primo Levi describió así la llegada: cuatro jóvenes soldados a caballo, que se acercaron despacio a las alambradas. No saludaban. No sonreían. "
   "Parecían aplastados, escribió, por una vergüenza que no era la suya: la vergüenza de ver lo que otros seres humanos habían hecho.", M,
   bg='nieve',
   html=H('center', ('h3', 'cuatro jovenes soldados', 'Cuatro soldados a caballo'), ('h3 dim', 'no saludaban', 'No saludaban. No sonreían.'),
          ('q', 'una verguenza', '«Una vergüenza que no era la suya»', G)))

# ======================= LO QUE ENCONTRARON =======================
sc("En los tres campos principales encontraron con vida a unas 7.000 personas, y a unas 500 más en los subcampos. "
   "Muchos estaban tan débiles que no podían levantarse de las literas.", M,
   bg='supervivientes',
   html=H('center', ('big', 'unas 7.000 personas', '7.000'), ('h3', 'con vida', 'supervivientes'),
          ('h3 dim', 'no podian levantarse', 'Muchos no podían levantarse', G)))
sc("Entre ellos había más de 500 niños. Algunos eran gemelos que habían sobrevivido a los experimentos de Mengele. Y más de 60 habían nacido en el propio campo.", M,
   bg='ninos',
   html=H('center', ('big amber', 'mas de 500 ninos', '500 niños'), ('h3', 'gemelos', 'Gemelos de Mengele'),
          ('h3', 'mas de 60', '+60 nacidos en el campo', G)))
sc("También encontraron cientos de muertos: presos asesinados por las SS en los últimos días, o que no habían resistido el hambre y el frío. "
   "Los soldados, endurecidos por cuatro años de guerra, se quedaron en silencio.", M,
   bg='alambrada',
   html=H('center', ('h3 dim', 'cientos de muertos', 'Cientos de muertos'), ('h2 tw', 'se quedaron en silencio', 'Silencio', G)))
sc("Y encontraron los almacenes que las SS no habían llegado a quemar. Los presos los llamaban «Canadá», porque para ellos Canadá era un país lleno de riquezas. "
   "Allí se amontonaba todo lo que les habían quitado a los deportados al llegar.", I,
   bg='ropa',
   html=H('left', ('h2 tw', 'canada', '«Canadá»'), ('h3', 'lleno de riquezas', 'El país de la abundancia'),
          ('h3 red', 'todo lo que les habian quitado', 'Todo lo robado a los deportados', G)))
sc("En los pocos barracones que quedaban en pie contaron unos 370.000 trajes de hombre y más de 800.000 prendas de mujer. Miles de zapatos, gafas, cepillos, maletas con el nombre de su dueño escrito a mano.", M,
   bg='ropa',
   html=H('center', ('h2', 'unos 370.000', '≈ 370.000 trajes de hombre'), ('h2', 'mas de 800.000', '+800.000 prendas de mujer'),
          ('h3 dim', 'maletas con el nombre', 'Zapatos · gafas · maletas con nombre', G)))
sc("Y encontraron unas siete toneladas de pelo humano, cortado a las mujeres antes de matarlas, empaquetado para venderlo a fábricas textiles alemanas. "
   "Cada uno de esos objetos había sido de una persona.", M,
   bg='pelo',
   html=H('center', ('big red', 'unas siete toneladas', '7 toneladas'), ('h3', 'pelo humano', 'de pelo humano'),
          ('h2 amber tw', 'habia sido de una persona', 'Cada objeto era una persona', G)))

# ======================= LOS SUPERVIVIENTES =======================
sc("Entre los liberados del campo principal estaba un holandés de 55 años, Otto Frank. Había llegado en septiembre de 1944 con su mujer y sus dos hijas. "
   "Las había perdido de vista en la rampa.", M,
   side='right',
   html=H('left', ('h2 tw', 'otto frank', 'Otto Frank'), ('h3', 'con su mujer y sus dos hijas', 'Con su mujer y sus dos hijas'),
          ('h3 red', 'en la rampa', 'Separados en la rampa', G)))
sc("Al volver a Ámsterdam supo que ninguna había sobrevivido. Su mujer, Edith, murió en Birkenau. Sus hijas, Margot y Ana, fueron llevadas a Bergen-Belsen y murieron allí de tifus semanas antes del final de la guerra. "
   "Miep Gies, una de las personas que los habían escondido, le entregó el diario que Ana había escrito escondida. Otto lo publicó en 1947.", M,
   bg='amsterdam',
   html=H('left', ('h3', 'edith', 'Edith · Birkenau'), ('h3', 'margot y ana', 'Margot y Ana · Bergen-Belsen'),
          ('h2 amber tw', 'el diario', 'El diario de Ana Frank', G)))
sc("En Birkenau seguían también las gemelas Eva y Miriam Mozes, de diez años, de las que hablamos en el capítulo anterior. "
   "Habían sobrevivido a Mengele. Ahora tenían que sobrevivir a la libertad.", M,
   bg='ninos',
   html=H('center', ('h2 tw', 'eva y miriam', 'Eva y Miriam Mozes'), ('h3 amber', 'sobrevivir a la libertad', 'Sobrevivir a la libertad', G)))

# ======================= DESPUÉS =======================
sc("Porque la liberación no fue el final del sufrimiento. Muchos supervivientes estaban tan enfermos que ya no podían salvarse. "
   "Otros comieron demasiado de golpe después de meses de hambre, y sus cuerpos no lo soportaron.", M,
   bg='hospital',
   html=H('center', ('h2 tw', 'no fue el final', 'La liberación no fue el final'), ('h3 red', 'no lo soportaron', 'Muchos no lo soportaron', G)))
sc("El ejército soviético montó hospitales de campaña en el mismo campo. Voluntarios de la Cruz Roja Polaca llegaron desde Cracovia: médicos, enfermeras y vecinos de Oswiecim que se ofrecieron a ayudar. "
   "Atendieron a unos 4.500 enfermos.", I,
   bg='hospital',
   html=H('left', ('h3', 'hospitales de campana', 'Hospitales de campaña'), ('h3', 'cruz roja polaca', 'Cruz Roja Polaca'),
          ('h2 amber tw', 'unos 4.500', '≈ 4.500 enfermos atendidos', G)))
sc("Aun así, cientos de liberados murieron en las semanas siguientes. Habían llegado vivos al día de la liberación, pero Auschwitz los mató igual.", M,
   bg='hospital',
   html=H('center', ('h3 dim', 'cientos de liberados', 'Cientos murieron después'), ('h2 red tw', 'los mato igual', 'Auschwitz los mató igual', G)))
sc("Primo Levi tardó nueve meses en volver a casa, en Turín. Viajó en trenes y campamentos por media Europa, una odisea que contó en su libro «La tregua». "
   "Otros supervivientes no tenían adónde volver: sus casas estaban ocupadas y sus familias, asesinadas.", M,
   bg='tren',
   html=H('left', ('h3', 'nueve meses', '9 meses para volver a Turín'), ('h2 tw', 'la tregua', '«La tregua»'),
          ('h3 red', 'no tenian adonde volver', 'Sin casa · sin familia', G)))

# ======================= LA PELÍCULA =======================
sc("En los días siguientes llegaron los cámaras del ejército soviético. Filmaron el campo, los barracones, los almacenes, a los supervivientes. "
   "Uno de ellos, Alexander Vorontsov, contó después que algunas escenas se repitieron para la cámara, días o semanas más tarde.", I,
   bg='camara',
   html=H('left', ('h2 tw', 'los camaras', 'Los cámaras soviéticos'), ('h3', 'alexander vorontsov', 'Alexander Vorontsov'),
          ('h3 amber', 'se repitieron para la camara', 'Escenas repetidas para la cámara', G)))
sc("Es el caso de una de las imágenes más famosas: un grupo de niños detrás de una alambrada, con uniformes de rayas que les quedan grandes, enseñando los números tatuados en el brazo. "
   "Se rodó después de la liberación. Pero los niños, y sus números, eran reales.", M,
   bg='ninos',
   html=H('center', ('h3', 'un grupo de ninos', 'Los niños de la alambrada'), ('h3 dim', 'se rodo despues', 'Rodado después de la liberación'),
          ('h2 amber tw', 'eran reales', 'Pero los niños eran reales', G)))

# ======================= LA VERDAD Y LA PROPAGANDA =======================
sc("Lo sorprendente es que, en aquel momento, la noticia apenas tuvo eco. El 2 de febrero, el periodista Boris Polevoi publicó en el diario soviético Pravda el primer reportaje. "
   "Pero la prensa soviética casi no mencionaba que la mayoría de las víctimas eran judías.", I,
   bg='prensa',
   html=H('left', ('date', 'el 2 de febrero', '2 de febrero de 1945 · Pravda'), ('h3', 'boris polevoi', 'Boris Polevoi'),
          ('h3 red', 'la mayoria de las victimas eran judias', 'Silencio sobre las víctimas judías', G)))
sc("En mayo de 1945, una comisión soviética anunció que en Auschwitz habían muerto 4 millones de personas. Esa cifra estuvo durante décadas en las placas del campo. "
   "Era falsa: un número de propaganda, sin base en documentos.", T,
   bg='memorial',
   html=H('center', ('h3 dim', 'una comision sovietica', 'Comisión soviética, mayo de 1945'), ('big', '4 millones', '4.000.000'),
          ('h2 red tw', 'era falsa', 'Falso', G)))
sc("Tras la caída del comunismo, los historiadores del Museo de Auschwitz, con Franciszek Piper al frente, revisaron todas las fuentes: listas de transportes, registros, testimonios. "
   "Llegaron a la cifra que hoy se acepta: al menos 1,1 millones de muertos.", I,
   bg='documentos',
   html=H('center', ('h3', 'franciszek piper', 'Franciszek Piper · Museo de Auschwitz'), ('big red', 'al menos 1,1 millones', '1.100.000'),
          ('h3 dim', 'listas de transportes', 'Transportes · registros · testimonios', G)))
sc("Algunos negacionistas usan aquella cifra falsa de 4 millones para decir que todo es mentira. Es al revés: la corrección se hizo con documentos, "
   "y lo que confirman los documentos es igual de terrible. Más de un millón de personas asesinadas en un solo lugar.", T,
   bg='documentos',
   html=H('center', ('h3 dim', 'algunos negacionistas', 'Los negacionistas…'), ('h2 tw', 'es al reves', 'Es al revés'),
          ('h3 red', 'en un solo lugar', 'Más de un millón en un solo lugar', G)))

# ======================= LAS MARCHAS SIGUEN =======================
sc("Y mientras Auschwitz quedaba libre, la pesadilla seguía para los que habían salido en las marchas. En los campos de Alemania, llenos hasta reventar, morían de hambre y de tifus.", M,
   bg='marcha',
   html=H('center', ('h2 tw', 'la pesadilla seguia', 'La pesadilla seguía'), ('h3 red', 'de hambre y de tifus', 'Hambre · tifus', G)))
sc("Muchos fueron liberados meses después, en abril y mayo de 1945, por los soldados británicos y estadounidenses que entraron en Bergen-Belsen, Buchenwald o Dachau. "
   "Las imágenes que filmaron allí conmocionaron al mundo.", I,
   bg='liberacion_oeste',
   html=H('left', ('date', 'abril y mayo de 1945', 'Abril-mayo de 1945'), ('h3', 'bergen-belsen', 'Bergen-Belsen · Buchenwald · Dachau'),
          ('h3 amber', 'conmocionaron al mundo', 'El mundo lo ve', G)))
sc("El general estadounidense Dwight Eisenhower visitó uno de esos campos en abril de 1945. Ordenó que se filmara y fotografiara todo, y que lo vieran periodistas y políticos. "
   "Dijo que lo hacía porque algún día alguien diría que aquello nunca había pasado.", T,
   side='right',
   html=H('left', ('h2 tw', 'dwight eisenhower', 'Dwight Eisenhower'), ('h3', 'que se filmara y fotografiara todo', '«Filmadlo todo»'),
          ('h3 red', 'nunca habia pasado', '«Alguien dirá que nunca pasó»', G)))

# ======================= MEMORIA =======================
sc("En 1947, Polonia convirtió Auschwitz y Birkenau en un museo. Muchos de los primeros trabajadores eran antiguos presos, que guiaban a los visitantes por los lugares donde habían sufrido.", I,
   bg='museo',
   html=H('left', ('date', 'en 1947', '1947'), ('h2 tw', 'en un museo', 'Museo de Auschwitz'), ('h3 amber', 'antiguos presos', 'Guiado por antiguos presos', G)))
sc("En 1979, la UNESCO lo declaró Patrimonio de la Humanidad: no por su belleza, sino como advertencia. "
   "Y en 2005, las Naciones Unidas eligieron el 27 de enero, el día de la liberación, como Día Internacional en Memoria de las Víctimas del Holocausto.", I,
   bg='memorial',
   html=timeline([('1979', 'Patrimonio de la Humanidad', 'en 1979'), ('2005', 'ONU: 27 de enero, Día de la Memoria del Holocausto', 'y en 2005')], title='Memoria'))
sc("Hoy lo visitan cada año más de un millón de personas. Caminan por la misma vía del tren, delante de los mismos barracones, junto a las ruinas de los crematorios que las SS volaron para esconder lo que habían hecho.", M,
   bg='birkenau',
   html=H('center', ('h2 tw', 'mas de un millon de personas', 'Más de un millón de visitantes al año'), ('h3 dim', 'la misma via del tren', 'La misma vía · los mismos barracones', G)))
sc("Las ruinas siguen ahí, tal como quedaron en enero de 1945. No se han reconstruido. Son la prueba de que intentaron borrarlo todo y no lo consiguieron.", M,
   bg='ruinas',
   html=H('center', ('h3', 'las ruinas siguen ahi', 'Las ruinas siguen ahí'), ('h2 amber tw', 'no lo consiguieron', 'No consiguieron borrarlo', G)))

# ======================= LOS ÚLTIMOS TESTIGOS =======================
sc("Iván Martyniushkin, aquel teniente de 21 años, fue durante años uno de los últimos liberadores vivos de Auschwitz. Murió en 2022, con 98 años.", M,
   bg='nieve',
   html=H('left', ('h2 tw', 'ivan martyniushkin', 'Iván Martyniushkin'), ('h3 dim', 'murio en 2022', '1923-2022', G)))
sc("Primo Levi escribió toda su vida sobre Auschwitz para que nadie pudiera decir que no lo sabía. Murió en 1987. "
   "Dejó una frase que se repite en todos los aniversarios: sucedió, y por lo tanto puede volver a suceder.", M,
   side='right',
   html=H('left', ('h2 tw', 'primo levi', 'Primo Levi'), ('q', 'sucedio, y por lo tanto', '«Sucedió, y por lo tanto puede volver a suceder»', G)))
sc("En 2020, en el 75 aniversario, unos 200 supervivientes volvieron a la puerta de Birkenau. En 2025, en el 80, quedaban apenas unas decenas. "
   "Muy pronto no quedará nadie que pueda decir: yo estuve allí.", M,
   bg='memorial',
   html=H('center', ('h3', 'en 2020', '2020 · ≈ 200 supervivientes'), ('h3', 'en 2025', '2025 · unas decenas'),
          ('h2 red tw', 'yo estuve alli', '«Yo estuve allí»', G)))

# ======================= CIERRE =======================
sc("El 27 de enero de 1945 se abrieron las puertas de Auschwitz. Pero para la mayoría ya era demasiado tarde. Por cada persona que los soldados encontraron con vida, "
   "más de cien habían sido asesinadas antes de que llegaran.", M,
   bg='puerta',
   html=H('center', ('date', 'el 27 de enero de 1945', '27 de enero de 1945'), ('h2 red tw', 'mas de cien', 'Por cada superviviente, más de cien asesinados', G)))
sc("Porque liberar un campo no es lo mismo que liberar a quienes estuvieron dentro. Muchos llevaron Auschwitz consigo el resto de su vida. Recordarlos es lo único que todavía podemos hacer por ellos.", M,
   bg='alambrada',
   html=H('center', ('q', 'liberar un campo', 'Liberar un campo no es lo mismo<br>que liberar a quienes estuvieron dentro.')))
sc("En el próximo capítulo cambiamos de frente: el 6 de junio de 1944, las playas de Normandía. El Día D, las 24 horas que decidieron el destino de Europa. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿has visitado Auschwitz, o te gustaría hacerlo algún día?", M,
   bg='nieve',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Día D</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Memorial y Museo de Auschwitz-Birkenau, USHMM, Yad Vashem, '
        'Franciszek Piper («Ilu ludzi zginęło w KL Auschwitz», 1992), Primo Levi («Si esto es un hombre», «La tregua»). '
        'Imágenes: Memorial de Auschwitz, USHMM, NARA y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='La liberación de Auschwitz', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/ninos.jpg', 'fy': 0.5, 'l1': '27 de enero', 'l2': '7.000 vivos'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
