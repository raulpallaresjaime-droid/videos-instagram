# Genera spec.json del episodio 19 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada explícito; en Dora se habla de los presos sin imágenes de cadáveres. Símbolos nazis solo con contexto.
# Cifras: Smithsonian (Michael Neufeld), USHMM, Memorial de Mittelbau-Dora, NASA, Britannica. Las discutidas van con «unos», «al menos».
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'braun_1959'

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
sc("16 de julio de 1969, Florida. El cohete más potente jamás construido, el Saturno V, despega hacia la Luna con tres astronautas. "
   "El hombre que dirigió su diseño se llamaba Wernher von Braun. Veinticinco años antes había construido cohetes para Hitler.", T,
   bg='saturno', shade=True,
   html=H('center', ('date', 0, '16 de julio de 1969 · Florida'), ('big', 0.3, 'Saturno V'),
          ('h2 red tw', 'para hitler', 'Su diseñador trabajó para Hitler', 'margin-top:20px')))
sc("Esta es la historia de las armas secretas de los nazis: cómo se fabricaron, quién pagó el precio, y qué pasó con ellas y con sus creadores cuando Alemania perdió la guerra.", M,
   bg='v2', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 19'), ('h1', 'las armas secretas', 'Las armas nazis'),
          ('date', 'perdio la guerra', 'De la V-2 a la Luna', G)))

# ======================= ARMAS MILAGROSAS =======================
sc("A partir de 1943, Alemania iba perdiendo la guerra. Para mantener la moral, la propaganda de Goebbels empezó a hablar de las «armas milagrosas»: "
   "inventos secretos que, según prometía, cambiarían el curso de la guerra en el último momento.", I,
   bg='propaganda',
   html=H('left', ('date', 'a partir de 1943', 'Desde 1943'), ('h2 tw', 'armas milagrosas', '«Armas milagrosas»'),
          ('h3 red', 'en el ultimo momento', 'La promesa de un milagro', G)))
sc("Las más famosas se llamaron con una letra: V. Venía de «Vergeltungswaffe», arma de venganza. La V-1 y la V-2 no se diseñaron para ganar batallas, "
   "sino para aterrorizar a la población de las ciudades enemigas.", T,
   bg='v1',
   html=H('center', ('big', 'con una letra', 'V'), ('h3', 'arma de venganza', 'Vergeltungswaffe = arma de venganza'),
          ('h2 red tw', 'aterrorizar', 'Para aterrorizar ciudades', G)))
sc("La V-1 era una bomba con alas y un motor ruidoso, un avión sin piloto. Desde junio de 1944 cayeron miles sobre Inglaterra. "
   "Los londinenses aprendieron a temer el momento en que el zumbido se apagaba: significaba que la bomba empezaba a caer.", T,
   bg='v1',
   html=H('left', ('h2 tw', 'la v-1', 'V-1'), ('h3', 'un avion sin piloto', 'Un avión sin piloto'),
          ('h3 red', 'el zumbido se apagaba', 'Cuando el zumbido se apagaba…', G)))
sc("La V-2 era algo completamente nuevo: el primer misil balístico de la historia. Subía hasta el borde del espacio y caía a más de cinco veces la velocidad del sonido. "
   "No se oía llegar. No había forma de detenerla.", T,
   bg='v2',
   html=H('left', ('h2 tw', 'la v-2', 'V-2'), ('h3', 'el primer misil balistico', 'Primer misil balístico'),
          ('h3 red', 'no se oia llegar', 'No se oía llegar', G)))
sc("En junio de 1944, en una prueba, una V-2 alcanzó unos 175 kilómetros de altura. Fue el primer objeto fabricado por el ser humano que llegó al espacio. "
   "Un logro científico enorme, al servicio de una guerra de exterminio.", I,
   bg='v2',
   html=H('center', ('big', 'unos 175 kilometros', '175 km'), ('h3', 'llego al espacio', 'Primer objeto humano en el espacio'),
          ('h3 red', 'al servicio', 'Al servicio de Hitler', G)))

# ======================= PEENEMÜNDE =======================
sc("Las V-2 se diseñaron en Peenemünde, una base secreta en la costa del Báltico. Allí trabajaban miles de ingenieros y técnicos. "
   "Su director técnico era un joven aristócrata apasionado por el espacio: Wernher von Braun.", I,
   bg='peenemunde',
   html=H('left', ('h2 tw', 'peenemunde', 'Peenemünde'), ('h3', 'costa del baltico', 'Base secreta en el Báltico'),
          ('h3 amber', 'wernher von braun', 'Director técnico: Wernher von Braun', G)))
sc("Von Braun soñaba desde niño con viajar a la Luna. Pero para construir sus cohetes aceptó el dinero del ejército de Hitler. "
   "Se afilió al partido nazi y en 1940 entró en las SS, donde llegó a comandante.", T,
   side='right',
   html=H('left', ('h3', 'viajar a la luna', 'Soñaba con la Luna'), ('h3', 'partido nazi', 'Partido nazi'),
          ('h2 red tw', 'entro en las ss', 'SS desde 1940', G)))
sc("En agosto de 1943, cientos de bombarderos británicos atacaron Peenemünde. Los nazis decidieron trasladar la fabricación de los cohetes a un lugar que las bombas no pudieran alcanzar: "
   "el interior de una montaña.", T,
   bg='bombardeo',
   html=H('left', ('date', 'en agosto de 1943', 'Agosto de 1943'), ('h3', 'bombarderos britanicos', 'Bombardeo de Peenemünde'),
          ('h2 tw', 'el interior de una montana', 'Dentro de una montaña', G)))

# ======================= DORA =======================
sc("Bajo el monte Kohnstein, en el centro de Alemania, había unos túneles. Para agrandarlos y convertirlos en una fábrica, las SS llevaron allí a miles de presos de los campos de concentración. "
   "Así nació el campo de Mittelbau-Dora.", M,
   bg='dora',
   html=H('left', ('h3', 'monte kohnstein', 'Monte Kohnstein'), ('h3', 'miles de presos', 'Miles de presos'),
          ('h2 red tw', 'mittelbau-dora', 'Mittelbau-Dora', G)))
sc("Los primeros meses fueron un infierno. Los presos vivían dentro de los túneles, sin luz natural, entre el polvo de las explosiones y el ruido constante. "
   "Dormían en literas junto a la roca. No había agua corriente ni letrinas de verdad.", M,
   bg='tunel',
   html=H('center', ('h3', 'dentro de los tuneles', 'Vivían dentro de los túneles'), ('h3 dim', 'sin luz natural', 'Sin luz · polvo · ruido'),
          ('h2 red tw', 'un infierno', 'Un infierno', G)))
sc("Por el sistema de campos de Dora pasaron unos 60.000 presos de toda Europa: soviéticos, polacos, franceses, belgas, checos, judíos de Hungría. Unos 20.000 murieron de agotamiento, hambre, enfermedades o ejecutados.", M,
   bg='dora',
   html=H('center', ('h3', 'unos 60.000', '≈ 60.000 presos'), ('big red', 'unos 20.000', '20.000'), ('h3', 'murieron', 'muertos en Dora', G)))
sc("El historiador Michael Neufeld, del Museo del Aire y del Espacio de Washington, calcula que al menos 10.000 presos murieron por fabricar la V-2. "
   "Los ataques con la V-2 mataron a entre 5.000 y 9.000 personas. Es una de las pocas armas de la historia que mató a más gente al fabricarla que al usarla.", M,
   bg='v2',
   html=H('center', ('h3', 'al menos 10.000', 'Al fabricarla: al menos 10.000'), ('h3', 'entre 5.000 y 9.000', 'Al usarla: 5.000-9.000'),
          ('h2 red tw', 'al fabricarla que al usarla', 'Mató más al fabricarla', G)))
sc("Los presos acusados de sabotaje eran ahorcados delante de los demás, a veces en las grúas de la propia fábrica. Von Braun visitó los túneles varias veces. "
   "Después de la guerra dijo que no sabía nada. Los historiadores han demostrado que conocía las condiciones de los presos.", T,
   bg='tunel',
   html=H('left', ('h3', 'acusados de sabotaje', 'Castigos por «sabotaje»'), ('h3', 'von braun visito', 'Von Braun visitó los túneles'),
          ('h2 red tw', 'conocia las condiciones', 'Lo sabía', G)))

sc("A pesar de todo, en los túneles se montaron unas 6.000 V-2. Los presos trabajaban en turnos de doce horas, vigilados por las SS y por capataces civiles de las empresas. "
   "Algunos intentaban sabotear piezas en secreto, sabiendo que si los descubrían los ahorcarían.", M,
   bg='tunel',
   html=H('center', ('big', 'unas 6.000', '6.000 V-2'), ('h3', 'turnos de doce horas', 'Turnos de 12 horas'), ('h3 red', 'sabotear piezas', 'Sabotajes a escondidas', G)))
# ======================= LA V-2 EN GUERRA =======================
sc("El 8 de septiembre de 1944 cayeron las primeras V-2 sobre París y Londres. Hasta marzo de 1945 se lanzaron más de 3.000, sobre todo contra Londres y el puerto belga de Amberes.", T,
   bg='londres',
   html=H('left', ('date', 'el 8 de septiembre de 1944', '8 de septiembre de 1944'), ('h3', 'paris y londres', 'París · Londres'),
          ('h2 tw', 'mas de 3.000', '+3.000 V-2 lanzadas', G)))
sc("Una de ellas cayó en noviembre de 1944 sobre unos grandes almacenes del barrio londinense de New Cross, a la hora de las compras. Murieron 168 personas. "
   "Pero ni la V-1 ni la V-2 cambiaron el curso de la guerra. Llegaron demasiado tarde y eran demasiado imprecisas.", M,
   bg='londres',
   html=H('left', ('h3', 'new cross', 'New Cross, Londres'), ('h2 red', '168 personas', '168 muertos'),
          ('h3 dim', 'demasiado tarde', 'Demasiado tarde · demasiado imprecisas', G)))

sc("La peor tragedia de una sola V-2 ocurrió en Amberes. El 16 de diciembre de 1944, un cohete cayó sobre el cine Rex en plena sesión. Murieron 567 personas, muchas de ellas soldados aliados de permiso.", M,
   bg='amberes',
   html=H('left', ('date', 'el 16 de diciembre de 1944', '16 de diciembre de 1944'), ('h3', 'el cine rex', 'Cine Rex, Amberes'), ('h2 red', '567 personas', '567 muertos', G)))
sc("Los aliados ya conocían el secreto. En 1944, una V-2 de prueba cayó en Polonia sin explotar. La resistencia polaca la escondió antes de que llegaran los alemanes, "
   "y en julio un avión británico aterrizó de noche en un campo ocupado para llevarse sus piezas a Londres.", T,
   bg='v2',
   html=H('left', ('h3', 'cayo en polonia', 'Una V-2 cae en Polonia'), ('h3', 'la resistencia polaca', 'La resistencia polaca la esconde'),
          ('h2 amber tw', 'llevarse sus piezas a londres', 'Sus piezas vuelan a Londres', G)))
# ======================= OTRAS ARMAS =======================
sc("No fueron las únicas. Alemania voló el primer avión de caza a reacción que entró en combate, el Messerschmitt 262, más rápido que cualquier caza aliado. "
   "Pero se fabricó tarde, con pocos pilotos y sin apenas combustible.", I,
   bg='me262',
   html=H('left', ('h2 tw', 'messerschmitt 262', 'Messerschmitt Me 262'), ('h3', 'a reaccion', 'Primer caza a reacción en combate'),
          ('h3 red', 'sin apenas combustible', 'Tarde · sin combustible', G)))
sc("También diseñó un submarino revolucionario, el Tipo XXI, capaz de navegar mucho tiempo sumergido; bombas guiadas por radio que hundieron barcos aliados; "
   "y un fusil de asalto, el StG 44, que inspiró a muchas armas de la posguerra.", I,
   bg='submarino',
   html=H('left', ('h3', 'el tipo xxi', 'Submarino Tipo XXI'), ('h3', 'bombas guiadas', 'Bombas guiadas por radio'), ('h3', 'stg 44', 'Fusil de asalto StG 44')))
sc("Ninguna de esas armas salvó a Hitler. Pero cuando la guerra terminó, los vencedores entendieron que valían mucho. Y que valían todavía más los cerebros que las habían creado.", T,
   bg='v2',
   html=H('center', ('h3', 'ninguna de esas armas', 'No salvaron a Hitler'), ('h2 amber tw', 'los cerebros', 'Pero los cerebros valían oro', G)))

sc("El 11 de abril de 1945, soldados estadounidenses llegaron a los túneles de Dora. Encontraron cohetes a medio montar en las cadenas de producción. "
   "Y en un campo cercano, en Nordhausen, a miles de presos muertos o moribundos. Las imágenes que filmaron se usarían después en los juicios de Núremberg.", M,
   bg='dora',
   html=H('left', ('date', 'el 11 de abril de 1945', '11 de abril de 1945'), ('h3', 'cohetes a medio montar', 'Cohetes a medio montar'),
          ('h2 red tw', 'nordhausen', 'Nordhausen', G)))
# ======================= LA CAZA DE CEREBROS =======================
sc("En la primavera de 1945 empezó una carrera paralela a la guerra: la caza de científicos alemanes. Estadounidenses, soviéticos, británicos y franceses tenían listas de nombres y equipos especiales para buscarlos.", T,
   bg='ruinas',
   html=H('left', ('date', 'en la primavera de 1945', 'Primavera de 1945'), ('h2 tw', 'la caza de cientificos', 'La caza de cerebros'),
          ('h3 dim', 'listas de nombres', 'Listas de nombres', G)))
sc("Von Braun eligió bando. El 2 de mayo de 1945, su hermano Magnus se acercó en bicicleta a unos soldados estadounidenses en los Alpes bávaros y les dijo que el inventor de la V-2 quería rendirse. "
   "Prefería a los americanos antes que a los soviéticos.", I,
   side='right',
   html=H('left', ('date', 'el 2 de mayo de 1945', '2 de mayo de 1945'), ('h3', 'en bicicleta', 'Su hermano, en bicicleta'),
          ('h2 amber tw', 'preferia a los americanos', 'Eligió a EE. UU.', G)))
sc("Antes, su equipo había escondido toneladas de documentos técnicos en una mina abandonada. Los estadounidenses los recuperaron. "
   "Y en los túneles de Dora cargaron piezas para unas cien V-2 en trenes, días antes de que la zona pasara a manos soviéticas.", T,
   bg='tunel',
   html=H('left', ('h3', 'una mina abandonada', 'Documentos escondidos en una mina'), ('h2 tw', 'unas cien v-2', 'Piezas para ≈ 100 V-2'),
          ('h3 red', 'manos sovieticas', 'Antes de que llegaran los soviéticos', G)))

# ======================= PAPERCLIP =======================
sc("Así empezó la Operación Paperclip, «sujetapapeles». Estados Unidos se llevó a más de 1.600 científicos, ingenieros y técnicos alemanes. "
   "El nombre venía de los clips con que se marcaban sus expedientes.", I,
   bg='documentos',
   html=H('left', ('h2 tw', 'operacion paperclip', 'Operación Paperclip'), ('big', 'mas de 1.600', '1.600+'),
          ('h3', 'cientificos, ingenieros', 'científicos, ingenieros y técnicos', G)))
sc("El presidente Truman había prohibido traer a nazis convencidos. Pero los responsables del programa limpiaron muchos expedientes: borraron o suavizaron el pasado de quienes les interesaban. "
   "La Guerra Fría con la Unión Soviética ya había empezado, y la ciencia pesaba más que la justicia.", T,
   bg='documentos',
   html=H('left', ('h3', 'truman', 'Truman: «nada de nazis convencidos»'), ('h3 red', 'limpiaron muchos expedientes', 'Expedientes limpiados'),
          ('h2 tw', 'la ciencia pesaba mas', 'La ciencia pesó más que la justicia', G)))
sc("Von Braun y su equipo empezaron lanzando V-2 capturadas en el desierto de Nuevo México. Después se instalaron en Huntsville, Alabama, donde diseñaron misiles para el ejército. "
   "En 1958 lanzaron el primer satélite estadounidense, el Explorer 1.", I,
   bg='white_sands',
   html=timeline([('1946', 'V-2 capturadas en Nuevo México', 'nuevo mexico'), ('1950', 'Huntsville, Alabama', 'huntsville'), ('1958', 'Explorer 1', 'en 1958')], title='En Estados Unidos'))
sc("Con la NASA, el equipo de Von Braun diseñó el Saturno V. El 20 de julio de 1969, Neil Armstrong pisó la Luna. Von Braun se convirtió en un héroe nacional, "
   "y durante años casi nadie preguntó por los túneles de Dora.", I,
   bg='luna',
   html=H('center', ('h3', 'saturno v', 'Saturno V'), ('date', 'el 20 de julio de 1969', '20 de julio de 1969'),
          ('h2 red tw', 'casi nadie pregunto', 'Nadie preguntó por Dora', G)))
sc("Pero el pasado volvió. Arthur Rudolph, director de la producción en Dora y después responsable del programa del Saturno V, fue investigado por la justicia estadounidense. "
   "En 1984 aceptó marcharse de Estados Unidos y renunciar a su nacionalidad. Murió en Alemania sin haber sido juzgado.", T,
   bg='dora',
   html=H('left', ('h2 tw', 'arthur rudolph', 'Arthur Rudolph'), ('h3', 'director de la produccion en dora', 'Dora → Saturno V'),
          ('h3 red', 'en 1984', '1984: deja EE. UU.', G)))
sc("No fue el único caso incómodo. Hubertus Strughold, llamado el padre de la medicina espacial, había participado en reuniones donde se discutieron experimentos con presos de Dachau. "
   "En 2013, una asociación médica estadounidense retiró el premio que llevaba su nombre.", T,
   bg='documentos',
   html=H('left', ('h2 tw', 'hubertus strughold', 'Hubertus Strughold'), ('h3', 'medicina espacial', '«Padre de la medicina espacial»'),
          ('h3 red', 'retiro el premio', 'Su premio, retirado', G)))

sc("Kurt Debus, que había dirigido lanzamientos de V-2 y había sido miembro de las SS, se convirtió en el primer director del centro espacial Kennedy, en Florida. "
   "Desde allí despegaron las misiones Apolo.", I,
   bg='saturno',
   html=H('left', ('h2 tw', 'kurt debus', 'Kurt Debus'), ('h3 red', 'miembro de las ss', 'Ex miembro de las SS'), ('h3 amber', 'centro espacial kennedy', '1.er director del Centro Espacial Kennedy', G)))
sc("En los años sesenta, el cantante satírico Tom Lehrer resumió la polémica en una canción. Ponía en boca de Von Braun esta frase: "
   "una vez que los cohetes suben, ¿a quién le importa dónde caen? Ese no es mi departamento.", I,
   bg='luna',
   html=H('center', ('h3', 'tom lehrer', 'Tom Lehrer (1965)'), ('q', 'a quien le importa', '«Una vez que los cohetes suben,<br>¿a quién le importa dónde caen?»', G)))
# ======================= LOS SOVIÉTICOS =======================
sc("Los soviéticos no se quedaron atrás. La noche del 22 de octubre de 1946, soldados y policías llamaron a la puerta de más de 2.000 especialistas alemanes en su zona de ocupación. "
   "Les dieron unas horas para hacer las maletas. Los subieron a trenes rumbo a la Unión Soviética, con sus familias.", T,
   bg='tren',
   html=H('left', ('date', 'la noche del 22 de octubre de 1946', '22 de octubre de 1946'), ('h2 tw', 'mas de 2.000', '+2.000 especialistas'),
          ('h3 red', 'rumbo a la union sovietica', 'Deportados a la URSS con sus familias', G)))
sc("Fue la Operación Osoaviajim. Muchos de los ingenieros de cohetes acabaron en una isla de un lago, al noroeste de Moscú, ayudando a los soviéticos a copiar la V-2. "
   "Así nació el primer misil soviético, el R-1.", I,
   bg='urss',
   html=H('left', ('h2 tw', 'osoaviajim', 'Operación Osoaviajim'), ('h3', 'en una isla de un lago', 'Una isla cerca de Moscú'),
          ('h3 amber', 'el r-1', 'R-1: copia de la V-2', G)))
sc("Pero el gran cerebro del programa espacial soviético no era alemán: era Serguéi Koroliov, un ingeniero que había pasado años en el gulag. "
   "Cuando aprendieron lo que necesitaban, los soviéticos devolvieron a los alemanes a casa a principios de los cincuenta. En 1957 lanzaron el Sputnik, el primer satélite artificial.", I,
   bg='sputnik',
   html=H('left', ('h2 tw', 'serguei koroliov', 'Serguéi Koroliov'), ('h3 dim', 'en el gulag', 'Superviviente del gulag'),
          ('h3 amber', 'el sputnik', '1957: Sputnik', G)))
sc("La carrera espacial entre Estados Unidos y la Unión Soviética fue, en parte, una carrera entre dos equipos que habían aprendido de la misma fuente: la V-2 de Peenemünde.", I,
   bg='luna',
   html=H('center', ('h3', 'la carrera espacial', 'La carrera espacial'), ('h2 tw', 'la misma fuente', 'Una misma fuente: la V-2', G)))

sc("Los aviones también cambiaron. En mayo de 1945, ingenieros estadounidenses encontraron en Alemania estudios sobre alas en flecha, inclinadas hacia atrás, que permitían volar más rápido. "
   "Esas ideas se usaron en los primeros grandes reactores de la posguerra, como el caza F-86 o el bombardero B-47.", I,
   bg='me262',
   html=H('left', ('h2 tw', 'alas en flecha', 'Alas en flecha'), ('h3', 'volar mas rapido', 'Más velocidad'), ('h3 amber', 'f-86', 'F-86 · B-47', G)))
# ======================= POR EL MUNDO =======================
sc("Gran Bretaña lanzó varias V-2 capturadas en 1945 para estudiarlas. Francia contrató a decenas de ingenieros alemanes para crear sus propios cohetes. "
   "Y otros países también buscaron a los técnicos de Hitler.", I,
   bg='mapa',
   html=H('left', ('h3', 'gran bretana', 'Gran Bretaña: V-2 de prueba'), ('h3', 'francia', 'Francia: sus propios cohetes'),
          ('h3 amber', 'otros paises', 'Y otros países…', G)))
sc("El ingeniero aeronáutico Kurt Tank, creador del caza Focke-Wulf 190, se fue a la Argentina de Perón, donde diseñó un caza a reacción. Después trabajó en la India. "
   "En los años sesenta, científicos alemanes ayudaron a Egipto a fabricar misiles, hasta que los servicios secretos israelíes empezaron a amenazarlos.", I,
   bg='mapa',
   html=H('left', ('h2 tw', 'kurt tank', 'Kurt Tank'), ('h3', 'argentina de peron', 'Argentina · India'),
          ('h3 red', 'egipto', 'Egipto: misiles con técnicos alemanes', G)))

# ======================= ESPAÑA =======================
sc("¿Y España? La España de Franco, que había sido aliada de Hitler aunque no entrara en la guerra, acogió a varios ingenieros alemanes famosos. "
   "Uno de ellos fue Willy Messerschmitt, el creador del caza más fabricado de la Luftwaffe.", I,
   side='right',
   html=H('left', ('h2 tw', 'y espana', '¿Y España?'), ('h3', 'willy messerschmitt', 'Willy Messerschmitt'),
          ('h3 amber', 'el caza mas fabricado', 'Creador del Bf 109', G)))
sc("Desde principios de los años cincuenta, Messerschmitt trabajó para la empresa Hispano Aviación, en Sevilla. Allí diseñó el HA-200 Saeta, que voló en 1955: "
   "uno de los primeros aviones a reacción diseñados y fabricados en España.", I,
   bg='saeta',
   html=H('left', ('h3', 'hispano aviacion', 'Hispano Aviación · Sevilla'), ('h2 tw', 'ha-200 saeta', 'HA-200 Saeta'),
          ('date', 'que volo en 1955', '1955', G)))
sc("Su siguiente proyecto, un caza supersónico llamado HA-300, no se terminó en España: acabó en Egipto, donde se probó en los años sesenta. "
   "Y en Madrid, otro gran nombre alemán, Claude Dornier, abrió una oficina técnica donde diseñó una avioneta que luego fabricó la empresa española CASA.", I,
   bg='saeta',
   html=H('left', ('h3', 'ha-300', 'HA-300 → Egipto'), ('h3', 'claude dornier', 'Claude Dornier en Madrid'), ('h3 amber', 'casa', 'Fabricada por CASA', G)))
sc("Hay una historia todavía más curiosa. España había comprado a Alemania la licencia para fabricar el Messerschmitt 109. Como faltaban motores alemanes, "
   "acabó montándoles motores británicos Rolls-Royce Merlin, los mismos de los Spitfire que lucharon contra ellos. Se llamaron Buchón.", I,
   bg='buchon',
   html=H('left', ('h3', 'messerschmitt 109', 'Messerschmitt 109 fabricado en España'), ('h3', 'rolls-royce merlin', '+ motor Rolls-Royce Merlin'),
          ('h2 amber tw', 'buchon', 'El Buchón', G)))
sc("El Ejército del Aire los usó hasta 1965. Después, los productores de la película «La batalla de Inglaterra», de 1969, compraron varios para hacer de cazas alemanes. "
   "Muchos aviones nazis que se ven en el cine son, en realidad, españoles.", I,
   bg='buchon',
   html=H('center', ('date', 'hasta 1965', 'En servicio hasta 1965'), ('h2 tw', 'la batalla de inglaterra', '«La batalla de Inglaterra» (1969)'),
          ('h3 amber', 'en realidad, espanoles', 'Aviones «nazis»… españoles', G)))

sc("En 1947, un tribunal militar estadounidense juzgó en Dachau a 19 responsables del campo de Dora: guardias de las SS, presos con cargos y un directivo de la fábrica. "
   "Solo uno fue condenado a muerte. Los ingenieros de los cohetes no se sentaron en el banquillo.", T,
   bg='juicio',
   html=H('left', ('date', 'en 1947', '1947 · Dachau'), ('h3', '19 responsables', 'Juicio de Dora: 19 acusados'),
          ('h2 red tw', 'no se sentaron en el banquillo', 'Los ingenieros, ni juzgados', G)))
# ======================= MEMORIA =======================
sc("Hoy, en la entrada de los túneles de Dora, hay un memorial. Los visitantes pueden ver restos de cohetes oxidados en la oscuridad, y las listas con los nombres de los presos que murieron allí.", M,
   bg='dora',
   html=H('center', ('h2 tw', 'hay un memorial', 'Memorial de Mittelbau-Dora'), ('h3 dim', 'los nombres de los presos', 'Los nombres de los presos', G)))
sc("En Huntsville, en Estados Unidos, el centro espacial exhibe con orgullo un Saturno V. Durante décadas, sus visitantes no oyeron hablar de Dora. "
   "Hoy los museos de la NASA y del Smithsonian ya cuentan esa parte de la historia.", I,
   bg='saturno',
   html=H('left', ('h3', 'huntsville', 'Huntsville · Saturno V'), ('h3 red', 'no oyeron hablar de dora', 'Décadas sin hablar de Dora'),
          ('h3 amber', 'ya cuentan esa parte', 'Hoy ya se cuenta', G)))
sc("Von Braun murió en 1977 sin haber respondido nunca de verdad por lo que pasó en los túneles. Fue un genio que llevó al ser humano a la Luna. "
   "Y también un hombre que aceptó que miles de personas murieran para que sus cohetes despegaran.", M,
   side='right',
   html=H('left', ('date', 'murio en 1977', '1912-1977'), ('h3', 'a la luna', 'Llevó al ser humano a la Luna'),
          ('h2 red tw', 'miles de personas murieran', 'Y aceptó la muerte de miles', G)))

# ======================= CIERRE =======================
sc("Los vencedores se repartieron las armas y los cerebros de la Alemania nazi. Gracias a ellos llegaron los misiles nucleares, los satélites y los viajes al espacio. "
   "Pero casi nadie se acordó de los presos que habían levantado esos cohetes en la oscuridad.", M,
   bg='tunel',
   html=H('center', ('h3', 'se repartieron', 'Se repartieron armas y cerebros'), ('h3 dim', 'misiles nucleares', 'Misiles · satélites · espacio'),
          ('h2 red tw', 'casi nadie se acordo', 'Y olvidaron a los presos', G)))
sc("Porque la ciencia puede llevarnos a la Luna. Pero también puede construirse sobre el sufrimiento de otros, si nadie pregunta a qué precio.", M,
   bg='luna',
   html=H('center', ('q', 'la ciencia puede llevarnos', 'La ciencia puede llevarnos a la Luna.<br>Pero también puede construirse sobre el sufrimiento de otros.')))
sc("En el próximo capítulo nos hacemos una pregunta incómoda: ¿y si Alemania hubiera ganado la guerra? No con fantasías, sino con los planes reales que los nazis escribieron para Europa. "
   "Si no quieres perdértelo, suscríbete. Y cuéntame en los comentarios: ¿crees que Estados Unidos hizo bien en contratar a Von Braun?", M,
   bg='v2',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">¿Y si Alemania hubiera ganado?</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Smithsonian National Air and Space Museum (Michael Neufeld), USHMM, Memorial de Mittelbau-Dora, '
        'NASA, Encyclopaedia Britannica, US National Archives (Operación Paperclip). '
        'Imágenes: NASA, US Army, Bundesarchiv, Imperial War Museums y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Las armas nazis', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/saturno.jpg', 'fy': 0.5, 'l1': 'De Hitler', 'l2': 'a la Luna'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
