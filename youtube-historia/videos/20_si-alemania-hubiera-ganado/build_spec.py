# Genera spec.json del episodio 20 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: NADA INVENTADO. Solo planes y órdenes documentados; lo que es especulación se dice. Nada explícito.
# Fuentes: Generalplan Ost (memorando Wetzel, 1942), Plan del Hambre (2-5-1941), diario de Halder, protocolo de Wannsee, Speer, IWM (lista negra), USHMM, DHM.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'germania'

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
sc("Berlín, 1950. En el centro de la ciudad se levanta una cúpula de casi 300 metros de altura, donde caben 180.000 personas. Más allá de Polonia, millones de eslavos han desaparecido. "
   "No es ciencia ficción. Es lo que los nazis tenían planeado, por escrito.", T,
   bg='germania', shade=True,
   html=H('center', ('date', 0, 'Berlín, 1950 · lo que planearon'), ('big', 0.3, 'Germania'),
          ('h2 red tw', 'por escrito', 'Todo estaba por escrito', 'margin-top:20px')))
sc("Hoy nos hacemos una pregunta incómoda: ¿qué habría pasado si Alemania hubiera ganado la guerra? Sin inventar nada: solo con los planes, las órdenes y los documentos que dejaron escritos los propios nazis.", M,
   bg='documentos', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 20'), ('h1', 'si alemania hubiera ganado', '¿Y si hubieran ganado?'),
          ('date', 'los propios nazis', 'Solo con sus propios documentos', G)))
sc("Una advertencia antes de empezar. Nadie sabe cómo habría sido de verdad ese mundo: la historia no se puede repetir. Pero sí sabemos lo que querían hacer. "
   "Y en muchos lugares de Europa ya habían empezado a hacerlo.", I,
   bg='documentos',
   html=H('center', ('h3 dim', 'nadie sabe', 'Nadie sabe cómo habría sido…'), ('h2 amber tw', 'lo que querian hacer', '…pero sí lo que querían hacer', G)))

# ======================= ESPACIO VITAL =======================
sc("Todo partía de una idea que Hitler escribió en los años veinte, en su libro «Mi lucha»: Alemania necesitaba «espacio vital», tierras en el este para alimentar y expandir al pueblo alemán. "
   "Esas tierras no estaban vacías: eran Polonia, Ucrania, Bielorrusia, Rusia.", I,
   bg='mapa',
   html=H('left', ('h3', 'mi lucha', '«Mi lucha»'), ('h2 tw', 'espacio vital', '«Espacio vital»'), ('h3 red', 'no estaban vacias', 'Tierras habitadas', G)))
sc("Para los nazis, los pueblos eslavos eran «subhumanos». Su destino en el nuevo orden sería desaparecer, ser expulsados o servir como esclavos a los colonos alemanes. "
   "Hitler comparaba la conquista del este con la del Oeste americano. Llegó a decir que el Volga sería «nuestro Misisipi».", T,
   bg='mapa',
   html=H('left', ('h3 red', 'subhumanos', '«Subhumanos»'), ('h3', 'desaparecer, ser expulsados', 'Expulsión · esclavitud · muerte'),
          ('q', 'nuestro misisipi', '«El Volga será nuestro Misisipi»', G)))

sc("La orden de invasión de la Unión Soviética, de diciembre de 1940, ya marcaba el objetivo: una línea desde Arcángel, en el Ártico, hasta Astracán, en el mar Caspio. "
   "Todo lo que quedara al oeste sería alemán.", T,
   bg='mapa',
   html=H('left', ('h3', 'la orden de invasion', 'Orden de invasión, diciembre de 1940'), ('h2 tw', 'desde arcangel', 'Línea Arcángel-Astracán'),
          ('h3 red', 'todo lo que quedara al oeste', 'Al oeste, todo alemán', G)))
# ======================= GENERALPLAN OST =======================
sc("Para ese futuro, las SS encargaron un plan detallado a un equipo de expertos: agrónomos, geógrafos, urbanistas. Su director era un profesor universitario, Konrad Meyer. "
   "El plan se llamó Generalplan Ost: Plan General para el Este.", I,
   bg='generalplan',
   html=H('left', ('h2 tw', 'generalplan ost', 'Generalplan Ost'), ('h3', 'konrad meyer', 'Konrad Meyer, profesor universitario'),
          ('h3 dim', 'agronomos, geografos', 'Agrónomos · geógrafos · urbanistas', G)))
sc("Las versiones que se conservan hablan de expulsar hacia Siberia, en unos 25 o 30 años, a más de 30 millones de personas. Un funcionario del ministerio para el Este, Erhard Wetzel, "
   "calculó en un memorando de 1942 que en realidad serían entre 46 y 51 millones.", T,
   bg='generalplan',
   html=H('center', ('h3', '25 o 30 anos', 'En 25-30 años'), ('big red', 'mas de 30 millones', '+30.000.000'),
          ('h3 dim', 'erhard wetzel', 'Memorando Wetzel (1942): hasta 51 millones', G)))
sc("Para los polacos, el plan preveía expulsar a la gran mayoría, entre el 80 y el 85 %. Los que se quedaran, considerados «germanizables», trabajarían para los nuevos amos. "
   "Lo mismo, con otros porcentajes, para ucranianos, bielorrusos y checos.", T,
   bg='polonia',
   html=H('left', ('h3', 'los polacos', 'Polacos'), ('h2 red', 'entre el 80 y el 85', '80-85 % expulsados'),
          ('h3 dim', 'ucranianos, bielorrusos', 'Ucranianos · bielorrusos · checos', G)))
sc("Nadie se engañaba sobre lo que significaba «expulsar a Siberia» a decenas de millones de personas sin casas, sin comida, en uno de los climas más duros del mundo. "
   "Los historiadores calculan que, de haberse cumplido, el plan habría costado decenas de millones de vidas.", M,
   bg='nieve',
   html=H('center', ('h3', 'expulsar a siberia', '«Expulsar a Siberia»…'), ('h2 red tw', 'decenas de millones de vidas', 'Decenas de millones de muertos', G)))
sc("En su lugar llegarían colonos alemanes: unos 10 millones, según los planes, en granjas fortificadas. Los llamaban «campesinos soldado»: labrarían la tierra con el fusil al lado, "
   "en pueblos unidos por autopistas hasta los Urales.", I,
   bg='colonos',
   html=H('left', ('h3', 'colonos alemanes', 'Colonos alemanes'), ('h2 tw', 'campesinos soldado', '«Campesinos soldado»'),
          ('h3 dim', 'hasta los urales', 'Autopistas hasta los Urales', G)))
sc("Crimea se convertiría en una región alemana con un nombre nuevo, Gotengau, la tierra de los godos. Hitler quería llevar allí a los alemanes del Tirol del Sur, "
   "y unirla con Alemania por una autopista.", I,
   bg='crimea',
   html=H('left', ('h2 tw', 'gotengau', 'Crimea → «Gotengau»'), ('h3', 'tirol del sur', 'Colonos del Tirol del Sur'), ('h3 dim', 'por una autopista', 'Una autopista hasta Alemania', G)))

sc("¿Y los que se quedaran? En mayo de 1940, Himmler escribió un memorando para Hitler sobre los pueblos del este. Los niños solo aprenderían a contar hasta 500, "
   "a escribir su nombre y que obedecer a los alemanes era un mandato divino. Leer no lo consideraba necesario.", T,
   side='right',
   html=H('left', ('date', 'en mayo de 1940', 'Memorando de Himmler, 1940'), ('h3', 'contar hasta 500', 'Contar hasta 500'),
          ('h3 red', 'obedecer a los alemanes', 'Obedecer a los alemanes', G)))
sc("En 1942, Martin Bormann, el secretario de Hitler, resumió en una carta lo que el Führer quería para los territorios del este: que los eslavos tuvieran pocos hijos, "
   "nada de vacunas ni de higiene alemana, y solo la educación imprescindible para trabajar.", T,
   bg='documentos',
   html=H('left', ('h2 tw', 'martin bormann', 'Martin Bormann, 1942'), ('h3', 'pocos hijos', 'Pocos hijos'),
          ('h3 red', 'nada de vacunas', 'Sin vacunas · sin escuelas', G)))
sc("Lo más inquietante es quién hizo el plan. No fueron solo soldados: fueron científicos, financiados con dinero público para la investigación. "
   "En 2006, la propia Fundación Alemana para la Investigación, que lo había pagado, dedicó una exposición a reconocerlo.", I,
   bg='generalplan',
   html=H('left', ('h3', 'cientificos', 'Lo diseñaron científicos'), ('h3', 'dinero publico', 'Con dinero público'),
          ('h2 amber tw', 'en 2006', '2006: Alemania lo reconoce', G)))
# ======================= NO ERA TEORÍA =======================
sc("¿Eran solo papeles? No. En la región polaca de Zamosc, entre 1942 y 1943, los alemanes empezaron a aplicar el plan. Expulsaron de sus casas a unos 110.000 polacos "
   "para dejar sitio a colonos alemanes. Miles de niños fueron separados de sus familias.", M,
   bg='polonia',
   html=H('left', ('h3', 'zamosc', 'Zamosc, Polonia (1942-1943)'), ('h2 red', 'unos 110.000', '≈ 110.000 expulsados'),
          ('h3 dim', 'miles de ninos', 'Miles de niños separados', G)))
sc("Los niños de rasgos «arios» eran examinados por expertos raciales. Si los consideraban aptos, se los llevaban a Alemania para que familias alemanas los criaran con otro nombre. "
   "Muchos nunca supieron quiénes eran sus padres.", M,
   bg='ninos',
   html=H('left', ('h3', 'arios', 'Examen racial'), ('h3', 'con otro nombre', 'Criados en Alemania con otro nombre'),
          ('h2 red tw', 'nunca supieron', 'Nunca supieron quiénes eran', G)))

sc("En Ucrania, el comisario del Reich, Erich Koch, lo dijo en público en 1943: «Somos una raza de señores. El más humilde trabajador alemán vale mil veces más que la población de aquí». "
   "Bajo su mando, el país fue saqueado y cientos de miles de jóvenes fueron enviados a Alemania a trabajar.", T,
   bg='trigo',
   html=H('left', ('h2 tw', 'erich koch', 'Erich Koch, Ucrania'), ('q', 'somos una raza de senores', '«Somos una raza de señores»'),
          ('h3 red', 'saqueado', 'Saqueo y trabajo forzoso', G)))
sc("Ese era otro pilar del nuevo orden: el trabajo esclavo. Durante la guerra, más de 12 millones de extranjeros trabajaron a la fuerza en el Reich. "
   "Unos tres millones eran civiles soviéticos, obligados a llevar cosida una insignia con la palabra «OST», este.", M,
   bg='trabajo',
   html=H('center', ('big', 'mas de 12 millones', '12.000.000'), ('h3', 'trabajaron a la fuerza', 'trabajadores forzosos'),
          ('h3 red', 'ost', 'La insignia «OST»', G)))
sc("En la parte de Polonia anexionada al Reich, los habitantes fueron clasificados en una lista racial. Según su origen y su «valor racial», podían quedarse, "
   "perder sus casas o acabar en un campo. Un papel decidía el futuro de cada familia.", T,
   bg='polonia',
   html=H('left', ('h2 tw', 'una lista racial', 'La lista racial'), ('h3', 'valor racial', 'Según su «valor racial»'),
          ('h3 red', 'un papel decidia', 'Un papel decidía su futuro', G)))
# ======================= EL PLAN DEL HAMBRE =======================
sc("Había otro plan, todavía más directo. El 2 de mayo de 1941, siete semanas antes de invadir la Unión Soviética, altos funcionarios alemanes se reunieron para organizar el abastecimiento. "
   "El acta dice que, si se alimentaba al ejército con la comida del este, morirían de hambre «millones y millones de personas».", T,
   bg='trigo',
   html=H('left', ('date', 'el 2 de mayo de 1941', '2 de mayo de 1941'), ('h2 tw', 'otro plan', 'El Plan del Hambre'),
          ('q', 'millones y millones', '«Millones y millones morirán de hambre»', G)))
sc("Su autor principal fue Herbert Backe, secretario de Estado de Agricultura. Calculaba que en la Unión Soviética «sobraban» entre 20 y 30 millones de personas. "
   "El grano de Ucrania iría a Alemania. Las ciudades soviéticas se quedarían sin comida.", T,
   bg='trigo',
   html=H('left', ('h2 tw', 'herbert backe', 'Herbert Backe'), ('h3 red', 'entre 20 y 30 millones', '«Sobran» 20-30 millones'),
          ('h3 dim', 'el grano de ucrania', 'El grano, para Alemania', G)))
sc("No se cumplió entero, porque Alemania no ganó. Pero sí se aplicó en parte. De unos 5,7 millones de soldados soviéticos capturados, murieron unos 3,3 millones, "
   "la mayoría de hambre y frío en campos al aire libre.", M,
   bg='prisioneros',
   html=H('center', ('h3', 'unos 5,7 millones', '5,7 millones de prisioneros soviéticos'), ('big red', 'unos 3,3 millones', '3.300.000'),
          ('h3', 'de hambre y frio', 'muertos, sobre todo de hambre', G)))
sc("En julio de 1941, el jefe del Estado Mayor alemán, Franz Halder, anotó en su diario la decisión de Hitler sobre Moscú y Leningrado: arrasarlas hasta los cimientos, "
   "para no tener que alimentar a sus habitantes durante el invierno.", T,
   side='right',
   html=H('left', ('h2 tw', 'franz halder', 'Diario de Franz Halder'), ('h3', 'moscu y leningrado', 'Moscú · Leningrado'),
          ('h3 red', 'arrasarlas hasta los cimientos', '«Arrasarlas hasta los cimientos»', G)))
sc("Leningrado no cayó, pero los alemanes la cercaron durante casi 900 días. En el asedio murieron alrededor de un millón de civiles, la mayoría de hambre.", M,
   bg='leningrado',
   html=H('center', ('h3', 'casi 900 dias', 'Casi 900 días de asedio'), ('big red', 'un millon de civiles', '≈ 1.000.000'), ('h3', 'de hambre', 'civiles muertos', G)))

# ======================= LOS JUDÍOS DE EUROPA =======================
sc("Y estaba, por supuesto, el plan contra los judíos. En la conferencia de Wannsee, en enero de 1942, los nazis hicieron una lista de los judíos de Europa que pensaban asesinar: "
   "unos 11 millones. No solo los de los países ocupados.", M,
   bg='wannsee',
   html=H('left', ('date', 'en enero de 1942', 'Wannsee, enero de 1942'), ('big red', 'unos 11 millones', '11.000.000'),
          ('h3', 'no solo los de los paises ocupados', 'No solo en los países ocupados', G)))
sc("En la lista figuraban los 330.000 judíos de Gran Bretaña, los de Suiza, Suecia, Irlanda, Portugal, Turquía. Y los de España: 6.000. "
   "Si Alemania hubiera ganado, la lista estaba hecha.", M,
   bg='wannsee',
   html=H('left', ('h3', '330.000', 'Gran Bretaña: 330.000'), ('h3 dim', 'suiza, suecia', 'Suiza · Suecia · Irlanda · Portugal · Turquía'),
          ('h2 red tw', 'y los de espana', 'España: 6.000', G)))
sc("Antes de Wannsee, en 1940, los nazis llegaron a planear deportar a unos cuatro millones de judíos a la isla de Madagascar, una colonia francesa, cuando ganaran la guerra a Gran Bretaña. "
   "Aquel plan se abandonó. Lo sustituyeron las cámaras de gas.", T,
   bg='madagascar',
   html=H('left', ('date', 'en 1940', '1940'), ('h2 tw', 'madagascar', 'El Plan Madagascar'), ('h3 red', 'las camaras de gas', 'Lo sustituyeron las cámaras de gas', G)))

# ======================= GRAN BRETAÑA =======================
sc("¿Y si hubieran invadido Gran Bretaña en 1940? Para la Operación León Marino, las SS prepararon una lista negra con unos 2.800 nombres de personas que serían detenidas en cuanto llegaran.", T,
   bg='londres',
   html=H('left', ('h2 tw', 'operacion leon marino', 'Operación León Marino'), ('h3', 'una lista negra', 'La lista negra'), ('big red', 'unos 2.800', '2.800', G)))
sc("En ella estaban Winston Churchill, por supuesto, pero también escritores como Virginia Woolf o H. G. Wells, el psicoanalista Sigmund Freud, que había muerto el año anterior, "
   "políticos, periodistas, sindicalistas y exiliados alemanes.", I,
   bg='londres',
   html=H('left', ('h3', 'winston churchill', 'Winston Churchill'), ('h3', 'virginia woolf', 'Virginia Woolf · H. G. Wells'),
          ('h3 dim', 'sigmund freud', 'Sigmund Freud (ya muerto)', G)))
sc("Una orden del ejército alemán de septiembre de 1940 preveía además llevar al continente a los hombres británicos de entre 17 y 45 años. "
   "Gran Bretaña habría perdido a su población en edad de luchar.", T,
   bg='londres',
   html=H('left', ('date', 'septiembre de 1940', 'Septiembre de 1940'), ('h2 red tw', 'entre 17 y 45 anos', 'Hombres de 17 a 45 años → al continente', G)))

# ======================= ESPAÑA =======================
sc("¿Y España? Franco simpatizaba con Hitler, pero su país estaba arruinado por la Guerra Civil. En octubre de 1940 se reunieron en la estación de Hendaya. "
   "Hitler quería que España entrara en la guerra. Franco pidió a cambio tanto que no hubo acuerdo.", I,
   bg='hendaya',
   html=H('left', ('date', 'en octubre de 1940', '23 de octubre de 1940'), ('h2 tw', 'hendaya', 'Hendaya'), ('h3 amber', 'no hubo acuerdo', 'No hubo acuerdo', G)))
sc("Aun así, Hitler firmó planes para España. La Operación Félix preveía atravesar el país con tropas alemanas para conquistar Gibraltar y cerrar el Mediterráneo a los británicos. "
   "Y la Operación Isabel, en 1941, preparaba la ocupación de la península si los aliados desembarcaban en ella.", T,
   bg='gibraltar',
   html=H('left', ('h2 tw', 'operacion felix', 'Operación Félix: Gibraltar'), ('h3', 'operacion isabel', 'Operación Isabel (1941)'),
          ('h3 red', 'ocupacion de la peninsula', 'Ocupar la península', G)))
sc("En un mundo dominado por Alemania, España habría sido, en el mejor de los casos, un país satélite. Y sus 6.000 judíos ya estaban en la lista de Wannsee.", M,
   bg='mapa',
   html=H('center', ('h3', 'un pais satelite', 'España: un satélite'), ('h2 red tw', '6.000 judios', '6.000 judíos, en la lista', G)))

sc("Las ambiciones no terminaban en Europa. En 1940, la oficina de política colonial del partido preparaba un imperio alemán en África central, con leyes raciales ya redactadas. "
   "Y la Luftwaffe encargó diseños de un «bombardero América», capaz de atacar Nueva York. Nunca llegó a fabricarse en serie.", I,
   bg='mapa',
   html=H('left', ('h3', 'africa central', 'Un imperio en África'), ('h3', 'leyes raciales ya redactadas', 'Leyes raciales ya escritas'),
          ('h2 tw', 'bombardero america', '«Bombardero América»', G)))
sc("Los países que los nazis consideraban «germánicos», como Noruega, Dinamarca u Holanda, no serían independientes: se integrarían en un Gran Reich Germánico. "
   "Alsacia y Lorena, arrebatadas a Francia en 1940, ya estaban siendo germanizadas a la fuerza.", I,
   bg='mapa',
   html=H('left', ('h3', 'noruega, dinamarca', 'Noruega · Dinamarca · Holanda'), ('h2 tw', 'gran reich germanico', 'Gran Reich Germánico'),
          ('h3 red', 'alsacia y lorena', 'Alsacia y Lorena, germanizadas', G)))
# ======================= GERMANIA =======================
sc("Mientras tanto, Hitler soñaba con su capital. Junto a su arquitecto favorito, Albert Speer, diseñó una nueva Berlín, que se llamaría Germania, la capital del mundo. "
   "Debía estar terminada hacia 1950.", I,
   bg='germania',
   html=H('left', ('h2 tw', 'albert speer', 'Albert Speer'), ('h3', 'germania', 'Berlín → «Germania»'), ('date', 'hacia 1950', 'Prevista para 1950', G)))
sc("Una gran avenida de cinco kilómetros cruzaría la ciudad. En un extremo, un arco de triunfo de más de 100 metros. En el otro, la Gran Sala: una cúpula de unos 290 metros de altura, "
   "con sitio para 180.000 personas. La cúpula de San Pedro del Vaticano habría cabido dentro varias veces.", I,
   bg='germania',
   html=H('center', ('h3', 'cinco kilometros', 'Avenida de 5 km'), ('h3', 'arco de triunfo', 'Arco de más de 100 m'),
          ('h2 amber', 'unos 290 metros', 'Cúpula de 290 m · 180.000 personas', G)))
sc("Para levantarla hacían falta millones de toneladas de granito. Por eso las SS abrieron campos de concentración junto a canteras, como Mauthausen o Flossenbürg. "
   "Los presos, entre ellos miles de republicanos españoles, picaban la piedra de la capital del Reich.", M,
   bg='mauthausen',
   html=H('left', ('h3', 'granito', 'Millones de toneladas de granito'), ('h2 tw', 'mauthausen', 'Mauthausen · Flossenbürg'),
          ('h3 red', 'republicanos espanoles', 'Republicanos españoles en las canteras', G)))
sc("En Berlín todavía queda un resto de aquel sueño: un enorme cilindro de hormigón de 12.650 toneladas. Lo construyeron en 1941 para comprobar si el suelo aguantaría el peso del arco de triunfo. "
   "Se hundió 18 centímetros. El suelo de Berlín no habría soportado Germania.", I,
   bg='cilindro',
   html=H('left', ('h3', '12.650 toneladas', 'Cilindro de 12.650 toneladas'), ('h2 tw', 'se hundio 18 centimetros', 'Se hundió 18 cm'),
          ('h3 amber', 'no habria soportado', 'El suelo no aguantaba', G)))
sc("Hitler también quería convertir Linz, la ciudad austriaca de su juventud, en la capital cultural del Reich, con un gran museo lleno de obras de arte. "
   "Muchas de ellas, robadas por los nazis a familias judías y a museos de toda Europa. Al final de la guerra, los aliados encontraron miles escondidas en una mina de sal de Austria, en Altaussee.", I,
   bg='linz',
   html=H('left', ('h2 tw', 'linz', 'Linz'), ('h3', 'un gran museo', 'El Museo del Führer'), ('h3 red', 'robadas', 'Arte robado', G)))

# ======================= LA VIDA EN EL REICH =======================
sc("¿Y cómo habrían vivido los propios alemanes? En un Estado policial sin elecciones, sin prensa libre, con las SS cada vez más poderosas. "
   "Los enfermos y discapacitados seguirían en peligro: el programa de «eutanasia» ya había asesinado a unas 70.000 personas en 1941.", T,
   bg='propaganda',
   html=H('left', ('h3', 'un estado policial', 'Estado policial'), ('h3 dim', 'sin elecciones', 'Sin elecciones · sin prensa libre'),
          ('h2 red', 'unas 70.000', '«Eutanasia»: 70.000 asesinados', G)))
sc("Himmler lo dejó claro en un discurso ante oficiales de las SS en octubre de 1943. Dijo que le daba igual si 10.000 mujeres rusas morían de agotamiento cavando una zanja antitanque. "
   "Solo le importaba que la zanja se terminara.", T,
   side='right',
   html=H('left', ('date', 'en octubre de 1943', 'Posen, octubre de 1943'), ('h2 tw', 'himmler', 'Heinrich Himmler'),
          ('q', 'que la zanja se terminara', '«Solo me importa que la zanja se termine»', G)))
sc("Ese era el tono del nuevo orden. Una Europa dividida por razas: alemanes arriba, pueblos «germanizables» en medio, y abajo, millones de personas destinadas a trabajar hasta morir, "
   "o a desaparecer.", M,
   bg='mapa',
   html=H('center', ('h3', 'alemanes arriba', 'Arriba: los alemanes'), ('h3 dim', 'germanizables', 'En medio: los «germanizables»'),
          ('h2 red tw', 'a desaparecer', 'Abajo: trabajar hasta morir', G)))

# ======================= LO QUE SÍ PASÓ =======================
sc("Alemania perdió la guerra. Pero no hay que olvidar que en los territorios que llegó a ocupar empezó a aplicar estos planes. "
   "En Bielorrusia murió aproximadamente una de cada cuatro personas. Cientos de aldeas fueron quemadas con sus habitantes dentro.", M,
   bg='aldea',
   html=H('center', ('h3', 'empezo a aplicar', 'Empezaron a aplicarlo'), ('h2 red tw', 'una de cada cuatro', 'Bielorrusia: 1 de cada 4 murió'),
          ('h3 dim', 'cientos de aldeas', 'Cientos de aldeas quemadas', G)))
sc("Y el Holocausto, la parte del plan que sí avanzó hasta el final, mató a unos seis millones de judíos. El nuevo orden nazi no era una hipótesis. Fue una realidad durante cuatro años, en media Europa.", M,
   bg='auschwitz',
   html=H('center', ('big red', 'unos seis millones', '6.000.000'), ('h3', 'de judios', 'judíos asesinados'), ('h2 tw', 'no era una hipotesis', 'No era una hipótesis', G)))

sc("Detener ese plan costó un precio enorme. La Unión Soviética perdió unos 27 millones de personas, entre soldados y civiles. Polonia, alrededor de una sexta parte de su población. "
   "Fue el precio de que esos documentos se quedaran, en gran parte, solo en papel.", M,
   bg='aldea',
   html=H('center', ('big red', 'unos 27 millones', '27.000.000'), ('h3', 'entre soldados y civiles', 'muertos soviéticos'),
          ('h3 dim', 'una sexta parte', 'Polonia: 1 de cada 6', G)))
# ======================= QUÉ FUE DE ELLOS =======================
sc("¿Y los autores de estos planes? Konrad Meyer, el profesor del Generalplan Ost, fue juzgado en Núremberg en 1948. Solo lo condenaron por pertenecer a las SS. "
   "Salió en libertad y volvió a la universidad: fue catedrático en Hannover hasta su jubilación.", T,
   bg='juicio',
   html=H('left', ('h2 tw', 'konrad meyer', 'Konrad Meyer'), ('h3', 'solo lo condenaron', 'Condenado solo por ser de las SS'),
          ('h3 red', 'catedratico en hannover', 'Catedrático en Hannover', G)))
sc("Herbert Backe, el autor del Plan del Hambre, se ahorcó en su celda en 1947, antes de ser juzgado. Albert Speer pasó veinte años en la cárcel de Spandau y después escribió libros de éxito "
   "en los que aseguraba no haber sabido nada del Holocausto. Los historiadores han demostrado que mentía.", T,
   bg='juicio',
   html=H('left', ('h3', 'herbert backe', 'Backe: suicidio en 1947'), ('h3', 'albert speer', 'Speer: 20 años en Spandau'),
          ('h2 red tw', 'mentia', 'Mintió', G)))

# ======================= CIERRE =======================
sc("No sabemos cómo sería hoy un mundo con la esvástica en el poder. Pero los documentos dicen con claridad lo que se perdió y lo que se salvó en 1945: "
   "decenas de millones de vidas, países enteros, culturas, idiomas.", M,
   bg='mapa',
   html=H('center', ('h3 dim', 'no sabemos', 'No sabemos cómo sería…'), ('h2 amber tw', 'lo que se salvo', '…pero sí lo que se salvó', G)))
sc("Por eso, cuando alguien diga que la guerra fue solo una lucha entre potencias, recuerda estos papeles. Porque los planes más terribles de la historia no se escribieron en secreto: "
   "se escribieron en despachos, con mapas, tablas y presupuestos.", M,
   bg='documentos',
   html=H('center', ('q', 'en despachos', 'Los planes más terribles no se escribieron en secreto:<br>se escribieron en despachos, con mapas y presupuestos.')))
sc("En el próximo capítulo vamos a la primavera de 1945: la batalla de Berlín y los últimos días de Hitler en su búnker. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿qué plan te ha impresionado más?", M,
   bg='mapa',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">La batalla de Berlín</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Generalplan Ost y memorando Wetzel (1942), acta del 2 de mayo de 1941 (Plan del Hambre), '
        'diario de Franz Halder, protocolo de Wannsee, Imperial War Museums (lista negra), USHMM, Deutsches Historisches Museum, Stiftung Gedenkstätten. '
        'Imágenes: Bundesarchiv, US Army, NARA y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='¿Y si Alemania hubiera ganado?', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/germania.jpg', 'fy': 0.5, 'l1': 'Estaba', 'l2': 'por escrito'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
