# Genera spec.json del episodio 29 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada de cadáveres; símbolos nazis solo en contexto histórico, nunca en los primeros segundos ni en la miniatura.
# Fuentes: USHMM, DÖW (Archivo de Documentación de la Resistencia Austriaca), Memorial de Mauthausen, Britannica, IMT Núremberg, FRUS 1938, Casa de la Historia de Austria.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'multitud'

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

# ======================= GANCHO =======================
sc("15 de marzo de 1938, Viena. Desde un balcón del palacio imperial, un hombre que de joven había malvivido en esta misma ciudad anuncia que su patria ya no existe. "
   "Abajo, una multitud enorme lo aclama. Tres días antes, Austria era un país independiente.", T,
   bg='multitud', shade=True,
   html=H('center', ('date', 0, '15 de marzo de 1938'), ('big', 0.3, 'Viena'),
          ('h2 red tw', 'tres dias antes', 'Tres días antes, Austria era un país', 'margin-top:20px')))
sc("Esta es la historia del Anschluss, la anexión de Austria por la Alemania nazi: cómo un país entero desapareció del mapa en un fin de semana, sin un solo disparo, y lo que vino después, cuando se apagaron los aplausos.", M,
   bg='jubilo', shade=True,
   html='<div class="ov center"><div class="tag in" data-t="0.3">Capítulo 29</div><div class="h1 in tw" data-t="0.6">Anschluss</div>'
        '<div class="rule in" data-t="0.9"></div><div class="h3 dim in" data-cue="sin un solo disparo">Sin un solo disparo</div></div>')

# ======================= ANTECEDENTES =======================
sc("Para entenderlo hay que volver a 1918. El Imperio austrohúngaro, con más de 50 millones de habitantes, se hundió con la derrota en la Primera Guerra Mundial. "
   "De él quedó una pequeña república de habla alemana, de casi siete millones de personas, con una capital enorme, Viena, para un país diminuto.", M,
   bg='viena',
   html=H('left', ('date', 'a 1918', '1918'), ('h3', 'mas de 50 millones', 'Un imperio de más de 50 millones…'),
          ('h2 amber tw', 'una pequena republica', '…queda una pequeña república', G)))
sc("Muchos austriacos no creían que aquel país pudiera sobrevivir solo. Querían unirse a Alemania, y la propia república se llamó al principio «Austria alemana». "
   "Pero los vencedores lo prohibieron: el tratado de Saint-Germain, en 1919, vetó expresamente la unión.", I,
   bg='viena',
   html=H('left', ('h3', 'sobrevivir solo', '¿Podía sobrevivir solo?'), ('h3', 'austria alemana', '«Austria alemana»'),
          ('h2 red tw', 'saint-germain', 'Saint-Germain, 1919: unión prohibida', G)))
sc("Esa palabra, Anschluss, que significa unión o conexión, se convirtió en un sueño para unos y en una amenaza para otros. Y uno de los que más la soñaba había nacido justo en la frontera.", I,
   bg='frontera',
   html=H('center', ('h1 tw', 'anschluss', 'Anschluss'), ('h3 dim', 'union o conexion', 'Unión · conexión', G)))
sc("Adolf Hitler nació en 1889 en Braunau am Inn, un pueblo austriaco a orillas del río que separa Austria de Alemania. Creció en Linz, y en Viena intentó dos veces entrar en la Academia de Bellas Artes. Las dos veces lo rechazaron.", I,
   bg='hitler',
   html=H('left', ('date', 'en 1889', '1889'), ('h2 tw', 'braunau am inn', 'Braunau am Inn'),
          ('h3', 'las dos veces', 'Rechazado dos veces en Viena', G)))
sc("En la primera página de «Mi lucha» ya lo dejó escrito: la Austria alemana debía volver a la gran patria alemana. Para Hitler no era una conquista: era volver a casa.", T,
   bg='hitler',
   html=H('left', ('h3', 'primera pagina', 'Primera página de «Mi lucha»'), ('q', 'debia volver', '«La Austria alemana debe volver a la gran patria alemana»', G)))

sc("Entre 1908 y 1913 vivió en Viena casi en la miseria: dormía en un albergue para hombres sin hogar y malvendía postales pintadas a mano. Allí respiró el antisemitismo de la ciudad, cuyo alcalde, Karl Lueger, lo usaba como arma política.", M,
   bg='viena',
   html=H('left', ('date', 'entre 1908 y 1913', '1908-1913 · Viena'), ('h3', 'un albergue', 'Un albergue para hombres sin hogar'),
          ('h2 red tw', 'el antisemitismo', 'El antisemitismo de Viena', G)))

# ======================= DOLLFUSS =======================
sc("En Austria, mientras tanto, la democracia se rompió. En 1933, el canciller Engelbert Dollfuss cerró el Parlamento y gobernó como un dictador. "
   "Prohibió a los socialistas, a los comunistas y también al partido nazi austriaco, que recibía dinero y órdenes de Berlín.", I,
   bg='dollfuss_mussolini',
   html=H('left', ('date', 'en 1933', '1933'), ('h2 tw', 'cerro el parlamento', 'Dollfuss cierra el Parlamento'),
          ('h3', 'tambien al partido nazi', 'Prohíbe también a los nazis', G)))
sc("El 25 de julio de 1934, un grupo de nazis austriacos disfrazados asaltó la Cancillería de Viena. Dollfuss recibió dos disparos y murió desangrándose en su despacho, sin que le dejaran ver a un médico ni a un sacerdote.", T,
   bg='dollfuss_roma',
   html=H('left', ('date', 'el 25 de julio de 1934', '25 de julio de 1934'), ('h2 red tw', 'asalto la cancilleria', 'Asalto a la Cancillería'),
          ('h3', 'murio desangrandose', 'Dollfuss muere en su despacho', G)))
sc("El golpe fracasó. Y hubo un hombre que lo frenó en seco: Benito Mussolini, que entonces protegía a Austria. Envió tropas al paso del Brennero, en la frontera. Hitler tuvo que dar marcha atrás. Todavía no era lo bastante fuerte.", I,
   bg='mussolini',
   html=H('left', ('h3', 'el golpe fracaso', 'El golpe fracasa'), ('h2 tw', 'paso del brennero', 'Mussolini, al Brennero'),
          ('h3 amber', 'marcha atras', 'Hitler da marcha atrás', G)))
sc("El sucesor de Dollfuss fue Kurt Schuschnigg, un abogado católico, serio y reservado. Durante cuatro años intentó algo casi imposible: mantener Austria independiente frente a un vecino cada vez más poderoso.", M,
   bg='schuschnigg',
   html=H('left', ('h3', 'kurt schuschnigg', 'Kurt Schuschnigg'), ('h2 amber tw', 'casi imposible', 'Una misión casi imposible', G)))
sc("Pero el mundo cambió a su alrededor. Mussolini, aislado por su guerra en Etiopía, se fue acercando a Hitler. En 1936 nació el Eje Roma-Berlín. Austria se había quedado sin protector.", I,
   bg='mussolini',
   html=H('left', ('date', 'en 1936', '1936'), ('h2 tw', 'el eje roma-berlin', 'Eje Roma-Berlín'),
          ('h3 red', 'sin protector', 'Austria, sin protector', G)))

# ======================= BERCHTESGADEN =======================
sc("El 12 de febrero de 1938, Hitler citó a Schuschnigg en su residencia de montaña, en Berchtesgaden. Al llegar, el canciller austriaco vio que lo esperaban varios generales alemanes. No estaban allí por casualidad.", T,
   bg='berghof',
   html=H('left', ('date', 'el 12 de febrero de 1938', '12 de febrero de 1938'), ('h2 tw', 'berchtesgaden', 'Berchtesgaden'),
          ('h3', 'varios generales', 'Generales alemanes esperando', G)))
sc("Durante horas, en su despacho, Hitler le gritó, lo acusó de traicionar al pueblo alemán y lo amenazó con invadir Austria. Schuschnigg, que era un fumador empedernido, ni siquiera pudo encender un cigarrillo delante de él.", T,
   bg='berghof',
   html=H('left', ('h3', 'durante horas', 'Horas de gritos'), ('h2 red tw', 'invadir austria', 'Amenaza de invasión', G)))
sc("Al final firmó. Tenía que liberar a los nazis presos y nombrar ministro del Interior, con el control de la policía, a Arthur Seyss-Inquart, un abogado austriaco cercano a los nazis. Y todo en menos de una semana. El lobo entraba en casa.", I,
   bg='seyss',
   html=H('left', ('h3', 'al final firmo', 'Schuschnigg firma'), ('h3', 'liberar a los nazis', 'Amnistía para los nazis'),
          ('h2 amber tw', 'arthur seyss-inquart', 'Seyss-Inquart, ministro del Interior', G)))
sc("En las semanas siguientes, los nazis austriacos salieron a la calle sin miedo. Había marchas, banderas y enfrentamientos. Schuschnigg comprendió que, si no hacía algo, Austria se le escaparía de las manos.", I,
   bg='jubilo',
   html=H('left', ('h3', 'sin miedo', 'Los nazis, en la calle'), ('h2 tw', 'se le escaparia', 'Austria se le escapa', G)))

# ======================= EL PLEBISCITO =======================
sc("El 9 de marzo jugó su última carta. Anunció por sorpresa un plebiscito para el domingo 13: los austriacos votarían a favor o en contra de una Austria libre, alemana, independiente, social, cristiana y unida.", T,
   bg='schuschnigg',
   html=H('left', ('date', 'el 9 de marzo', '9 de marzo de 1938'), ('h2 tw', 'un plebiscito', 'Un plebiscito por sorpresa'),
          ('h3 amber', 'el domingo 13', 'Domingo 13 de marzo', G)))
sc("Y lo preparó para ganarlo: solo podrían votar los mayores de 24 años, porque los nazis eran sobre todo jóvenes. Si Austria votaba que sí a la independencia, Hitler ya no podría decir que los austriacos querían unirse a Alemania.", I,
   bg='schuschnigg',
   html=H('left', ('h3', 'mayores de 24', 'Solo mayores de 24 años'), ('h2 red tw', 'ya no podria decir', 'Hitler se quedaría sin excusa', G)))
sc("Hitler montó en cólera. No podía permitir aquella votación. Ordenó preparar a toda prisa la invasión. Faltaban tres días.", T,
   bg='hitler',
   html=H('left', ('h2 red tw', 'monto en colera', 'Hitler monta en cólera'), ('h3', 'faltaban tres dias', 'Faltan tres días', G)))

# ======================= 11 DE MARZO =======================
sc("El viernes 11 de marzo llegó el primer ultimátum desde Berlín: había que suspender el plebiscito. Schuschnigg cedió. Pero no fue suficiente. Llegó otro: él debía dimitir y Seyss-Inquart, ocupar su puesto.", T,
   bg='seyss',
   html=H('left', ('date', 'el viernes 11 de marzo', '11 de marzo de 1938'), ('h3', 'suspender el plebiscito', 'Ultimátum 1: suspender el plebiscito'),
          ('h2 red tw', 'debia dimitir', 'Ultimátum 2: dimitir', G)))
sc("Detrás de todo estaba Hermann Göring. Aquel día hizo decenas de llamadas desde Berlín, presionando, amenazando, dando órdenes por teléfono. Las conversaciones se grabaron, y años después se leyeron en el juicio de Núremberg.", T,
   bg='goring',
   html=H('left', ('h3', 'hermann goring', 'Hermann Göring'), ('h2 tw', 'decenas de llamadas', 'Decenas de llamadas'),
          ('h3 amber', 'juicio de nuremberg', 'Leídas en Núremberg', G)))
sc("Esa noche, Schuschnigg habló por radio a todo el país. Dijo que cedía ante la fuerza para no derramar sangre alemana, y se despidió con una frase que muchos austriacos recordarían siempre: Dios proteja a Austria.", M,
   bg='radio',
   html=H('center', ('h3', 'hablo por radio', 'Por radio, a todo el país'), ('q', 'dios proteja', '«Dios proteja a Austria»', G)))
sc("Pero el presidente, Wilhelm Miklas, se negó durante horas a nombrar canciller a Seyss-Inquart. Solo cedió pasada la medianoche. Göring no esperó tanto. Dictó por teléfono un telegrama en el que Austria pedía ayuda a las tropas alemanas.", T,
   bg='seyss',
   html=H('left', ('h3', 'wilhelm miklas', 'El presidente Miklas se niega'), ('h2 red tw', 'dicto por telefono', 'Göring dicta el telegrama', G)))
sc("Ni siquiera hacía falta enviarlo. Según se leyó en Núremberg, Göring dijo que bastaba con que Seyss-Inquart contestara: de acuerdo. La invasión ya tenía su excusa.", T,
   bg='goring',
   html=H('left', ('h3', 'ni siquiera hacia falta', 'Ni siquiera hacía falta enviarlo'), ('q', 'de acuerdo', '«De acuerdo»', G)))
sc("Quedaba una duda: Mussolini. Esa noche llegó la respuesta desde Roma: Italia no movería un dedo. Hitler, aliviado, pidió por teléfono que le dijeran a Mussolini que nunca, nunca, se lo olvidaría.", I,
   bg='mussolini',
   html=H('left', ('h3', 'quedaba una duda', 'Queda una duda: Italia'), ('h2 tw', 'no moveria un dedo', 'Mussolini no mueve un dedo'),
          ('q', 'se lo olvidaria', '«Nunca se lo olvidaré»', G)))

# ======================= LA ENTRADA =======================
sc("Al amanecer del sábado 12 de marzo, las tropas alemanas cruzaron la frontera. Los guardias levantaron las barreras. No hubo combates: el ejército austriaco había recibido la orden de no resistir.", T,
   bg='frontera',
   html=H('left', ('date', 'el sabado 12 de marzo', '12 de marzo de 1938'), ('h2 tw', 'las barreras', 'Se levantan las barreras'),
          ('h3', 'no resistir', 'Orden de no resistir', G)))
sc("En muchos pueblos, la gente salió a recibirlos con flores y banderas. Los soldados alemanes, que esperaban una guerra, se encontraron con una fiesta.", I,
   bg='jubilo',
   html=H('left', ('h3', 'flores y banderas', 'Flores y banderas'), ('h2 amber tw', 'una fiesta', 'Esperaban una guerra… y fue una fiesta', G)))
sc("No todo fue perfecto. Muchos carros de combate y camiones alemanes se averiaron por el camino, y la carretera hacia Viena se llenó de vehículos parados. Una invasión de verdad habría sido muy distinta.", I,
   bg='frontera',
   html=H('left', ('h3', 'se averiaron', 'Averías por el camino'), ('h2 tw', 'vehiculos parados', 'Atasco hacia Viena', G)))
sc("Esa tarde, Hitler cruzó la frontera por Braunau, su pueblo natal. Por la noche llegó a Linz, la ciudad de su infancia, y habló ante una multitud desde el balcón del ayuntamiento. Estaba emocionado. Al día siguiente visitó la tumba de sus padres, en Leonding.", I,
   bg='hitler_linz',
   html=H('left', ('h3', 'su pueblo natal', 'Braunau, su pueblo natal'), ('h2 tw', 'llego a linz', 'Linz, la ciudad de su infancia', G)))
sc("Hasta entonces, el plan era dejar en Austria un gobierno títere. Pero aquella acogida lo cambió todo. Al día siguiente, el 13 de marzo, se aprobó una ley: Austria pasaba a ser una parte más del Reich alemán.", T,
   bg='hitler_linz',
   html=H('left', ('h3', 'gobierno titere', 'Plan inicial: un gobierno títere'), ('date', 'el 13 de marzo', '13 de marzo'),
          ('h2 red tw', 'una parte mas', 'Austria, parte del Reich', G)))
sc("El 15 de marzo, en la plaza de los Héroes de Viena, Hitler anunció ante la historia la entrada de su patria en el Reich alemán. Según la mayoría de los cálculos, lo escuchaban cientos de miles de personas.", T,
   bg='heldenplatz',
   html=H('left', ('date', 'el 15 de marzo', '15 de marzo · Heldenplatz'), ('q', 'ante la historia', '«Anuncio ante la historia la entrada de mi patria en el Reich»'),
          ('h3 amber', 'cientos de miles', 'Cientos de miles de personas', G)))
sc("Hasta la Iglesia se sumó. Los obispos austriacos recomendaron votar que sí en el nuevo plebiscito, y el cardenal de Viena, Theodor Innitzer, firmó su carta con un «Heil Hitler». Meses después, las Juventudes Hitlerianas asaltarían su palacio.", I,
   bg='heldenplatz2',
   html=H('left', ('h3', 'hasta la iglesia', 'Hasta la Iglesia se suma'), ('h2 tw', 'theodor innitzer', 'El cardenal Innitzer'),
          ('h3 red', 'asaltarian su palacio', 'Meses después, asaltan su palacio', G)))

# ======================= LA OTRA CARA =======================
sc("Pero mientras unos celebraban, para otros empezaba una pesadilla. En Austria vivían unos 190.000 judíos, casi todos en Viena. Desde la primera noche, la violencia se desató en la calle.", T,
   bg='viena',
   html=H('left', ('h3', 'una pesadilla', 'La otra cara'), ('h2 amber tw', 'unos 190.000 judios', 'Unos 190.000 judíos en Austria'),
          ('h3 red', 'la primera noche', 'Violencia desde la primera noche', G)))
sc("Grupos de nazis sacaban de sus casas a hombres y mujeres judíos y los obligaban a arrodillarse y fregar las aceras con cepillos, para borrar las pintadas del plebiscito de Schuschnigg. A su alrededor, los vecinos miraban, y muchos se reían.", T,
   bg='viena',
   html=H('left', ('h3', 'fregar las aceras', 'Obligados a fregar las aceras'), ('h2 red tw', 'muchos se reian', 'Y muchos se reían', G)))
sc("Los comercios judíos aparecieron marcados con pintura: «Judío», y en algunos, «A Dachau». Hubo saqueos en tiendas y viviendas, a plena luz del día. Nadie los detuvo.", T,
   bg='viena',
   html=H('left', ('h2 tw', 'marcados con pintura', 'Comercios marcados'), ('h3 red', 'a dachau', '«A Dachau»'),
          ('h3', 'nadie los detuvo', 'Saqueos a plena luz del día', G)))
sc("La SS registró la sede de la comunidad judía de Viena y se llevó sus archivos. En las primeras semanas, decenas de miles de personas fueron detenidas: judíos, socialistas, comunistas, monárquicos y fieles de Schuschnigg.", T,
   bg='razzia',
   html=H('left', ('h3', 'la comunidad judia', 'Registro de la comunidad judía'), ('h2 red tw', 'decenas de miles', 'Decenas de miles de detenidos', G)))
sc("El 1 de abril salió de Viena el primer tren hacia el campo de concentración de Dachau, con unos 150 presos. En él iban políticos austriacos como Leopold Figl, que después de la guerra sería canciller de Austria.", M,
   bg='razzia',
   html=H('left', ('date', 'el 1 de abril', '1 de abril de 1938'), ('h2 tw', 'unos 150 presos', 'Primer tren a Dachau: unos 150 presos'),
          ('h3', 'leopold figl', 'Entre ellos, Leopold Figl', G)))
sc("Muchos no soportaron lo que estaba pasando. En las semanas siguientes, cientos de judíos vieneses se quitaron la vida. Uno de ellos fue el escritor Egon Friedell, que saltó por una ventana cuando dos hombres de las SA llamaron a su puerta.", M,
   bg='viena',
   html=H('left', ('h3', 'no soportaron', 'Muchos no lo soportaron'), ('h2 tw', 'egon friedell', 'Egon Friedell, escritor'), ('h3 dim', 'llamaron a su puerta', '16 de marzo de 1938', G)))
sc("El médico más famoso de Viena, Sigmund Freud, tenía 81 años. La Gestapo registró su casa e interrogó a su hija Anna. En junio consiguió salir hacia Londres. Sus cuatro hermanas no pudieron irse: las cuatro murieron asesinadas. Hoy, su casa de Viena es un museo.", M,
   bg='freud',
   html=H('left', ('h3', 'sigmund freud', 'Sigmund Freud'), ('h3', 'hacia londres', 'Junio de 1938: exilio en Londres'),
          ('h2 red tw', 'sus cuatro hermanas', 'Sus cuatro hermanas, asesinadas', G)))
sc("Hubo un caso extraño. Eduard Bloch, el médico judío de Linz que había atendido a la madre de Hitler hasta su muerte, recibió una protección especial. Hitler lo llamaba un médico noble. Pudo emigrar a Estados Unidos.", I,
   bg='bloch',
   html=H('left', ('h3', 'eduard bloch', 'Eduard Bloch, médico de Linz'), ('h2 amber tw', 'proteccion especial', 'Una protección especial'),
          ('h3', 'estados unidos', 'Emigra a Estados Unidos', G)))
sc("Para el resto no hubo excepciones. En agosto, Adolf Eichmann, un oficial de las SS criado en Linz, abrió en Viena una oficina para expulsar a los judíos. Para salir, había que dejar casi todo lo que se tenía.", T,
   bg='eichmann',
   html=H('left', ('date', 'en agosto', 'Agosto de 1938'), ('h2 tw', 'adolf eichmann', 'Adolf Eichmann en Viena'),
          ('h3 red', 'dejar casi todo', 'Salir costaba casi todo', G)))

# ======================= EL VOTO =======================
sc("El 10 de abril se celebró, por fin, un plebiscito. Pero no el de Schuschnigg. Era el de Hitler, y la pregunta era si se aprobaba la unión ya hecha.", I,
   bg='votacion',
   html=H('left', ('date', 'el 10 de abril', '10 de abril de 1938'), ('h2 tw', 'el de hitler', 'El plebiscito de Hitler'), ('h3', 'ya hecha', '¿Aprueba la unión… ya hecha?', G)))
sc("En la papeleta, el círculo del sí era enorme y el del no, pequeño. Muchos votaron a la vista de todos. Los judíos y cientos de miles de opositores no pudieron votar. El resultado oficial: un 99,7 % a favor.", T,
   bg='votacion',
   html=H('left', ('h3', 'el circulo del si', 'Un sí enorme, un no pequeño'), ('h3', 'no pudieron votar', 'Cientos de miles excluidos'),
          ('big', 'el resultado oficial', '99,7 %', 'margin-top:20px')))
sc("Austria dejó de existir hasta en el nombre. Primero se llamó Ostmark, la Marca del Este. Después, ni eso: solo un grupo de provincias alpinas y del Danubio dentro del Reich.", M,
   bg='heldenplatz2',
   html=H('left', ('h3', 'hasta en el nombre', 'Desaparece hasta el nombre'), ('h2 tw', 'ostmark', 'Ostmark'),
          ('h3 dim', 'provincias alpinas', 'Después, ni eso', G)))

# ======================= MAUTHAUSEN Y DESPUÉS =======================
sc("En agosto de 1938 llegaron los primeros presos a una cantera de granito junto al Danubio, cerca de Linz. Allí nació el campo de concentración de Mauthausen. Su escalera de 186 peldaños, por la que los presos subían bloques de piedra, se llamó la escalera de la muerte.", T,
   bg='mauthausen',
   html=H('left', ('date', 'en agosto de 1938', 'Agosto de 1938'), ('h2 tw', 'mauthausen', 'Mauthausen'),
          ('h3 red', 'la escalera de la muerte', '186 peldaños: la escalera de la muerte', G)))
sc("Hasta 1945 pasaron por Mauthausen y sus campos unas 190.000 personas de toda Europa, entre ellas miles de republicanos españoles. Al menos 90.000 murieron allí.", M,
   bg='mauthausen',
   html=H('left', ('h3', 'unas 190.000', 'Unas 190.000 personas'), ('h3', 'republicanos espanoles', 'Miles de republicanos españoles'),
          ('h2 red tw', 'al menos 90.000', 'Al menos 90.000 muertos', G)))
sc("En noviembre de 1938, durante la Noche de los Cristales Rotos, casi todas las sinagogas de Viena fueron incendiadas o destrozadas, y más de 6.000 judíos fueron detenidos en una sola noche.", T,
   bg='sinagoga',
   html=H('left', ('date', 'en noviembre de 1938', 'Noviembre de 1938'), ('h2 red tw', 'casi todas las sinagogas', 'Las sinagogas de Viena, destruidas'),
          ('h3', 'mas de 6.000', 'Más de 6.000 detenidos', G)))
sc("Unos 130.000 judíos austriacos lograron huir, muchos a países que Alemania invadiría poco después. De los que no pudieron, la mayoría fueron deportados. Unos 65.000 judíos austriacos murieron en el Holocausto.", M,
   bg='viena',
   html=H('left', ('h3', 'lograron huir', 'Unos 130.000 lograron huir'), ('h2 red tw', 'unos 65.000', 'Unos 65.000 asesinados', G)))

# ======================= DESTINOS =======================
sc("¿Qué fue de los protagonistas? Schuschnigg pasó siete años preso, los últimos en los campos de Sachsenhausen y Dachau. Sobrevivió, fue liberado en 1945 y acabó dando clases en una universidad de Estados Unidos.", M,
   bg='schuschnigg',
   html=H('left', ('h3', 'siete anos preso', 'Schuschnigg: siete años preso'), ('h2 tw', 'sobrevivio', 'Sobrevive'), ('h3 dim', 'estados unidos', 'Profesor en Estados Unidos', G)))
sc("Seyss-Inquart gobernó después los Países Bajos ocupados, donde fue responsable de la deportación de miles de judíos. Fue condenado a muerte en Núremberg y ahorcado en octubre de 1946.", T,
   bg='seyss',
   html=H('left', ('h3', 'paises bajos', 'Gobernador de los Países Bajos'), ('h2 red tw', 'ahorcado', 'Ahorcado en 1946', G)))

sc("Y Austria no fue solo escenario. Más de un millón de austriacos lucharon en el ejército alemán, y muchos ocuparon puestos clave en la maquinaria del terror, desde los despachos de Berlín hasta los campos de exterminio.", I,
   bg='jubilo',
   html=H('left', ('h3', 'solo escenario', 'No solo escenario'), ('h2 tw', 'mas de un millon', 'Más de un millón en el ejército alemán'),
          ('h3 red', 'la maquinaria del terror', 'Y en la maquinaria del terror', G)))

# ======================= MEMORIA =======================
sc("Después de la guerra, Austria se presentó al mundo como la primera víctima de Hitler. Se apoyaba en una declaración de los aliados de 1943, aunque esa misma declaración también recordaba la responsabilidad de Austria por haber luchado junto a Alemania.", I,
   bg='heldenplatz2',
   html=H('left', ('h2 amber tw', 'la primera victima', '¿La primera víctima?'), ('h3', 'de 1943', 'Declaración de Moscú, 1943'),
          ('h3', 'tambien recordaba', 'También hablaba de responsabilidad', G)))
sc("Ese mito duró décadas. Se empezó a romper en 1986, cuando se supo que el candidato a presidente Kurt Waldheim había ocultado parte de su pasado en el ejército alemán. Aun así, ganó las elecciones.", I,
   bg='viena',
   html=H('left', ('h3', 'ese mito', 'Un mito que duró décadas'), ('date', 'en 1986', '1986'), ('h2 tw', 'kurt waldheim', 'El caso Waldheim', G)))
sc("En 1991, el canciller Franz Vranitzky reconoció por fin ante el Parlamento que muchos austriacos habían participado en los crímenes del nazismo, y pidió perdón en nombre de los supervivientes y de los muertos.", M,
   bg='viena',
   html=H('left', ('date', 'en 1991', '1991'), ('h2 tw', 'franz vranitzky', 'Franz Vranitzky'), ('h3 amber', 'pidio perdon', 'Reconoce y pide perdón', G)))
sc("Hoy, la plaza de los Héroes, donde la multitud aclamó a Hitler, acoge cada 8 de mayo una fiesta para celebrar el fin de la guerra y la liberación de los campos.", M,
   bg='heldenplatz_hoy',
   html=H('left', ('h3', 'la plaza de los heroes', 'Heldenplatz, hoy'), ('h2 amber tw', 'cada 8 de mayo', 'Cada 8 de mayo, una fiesta', G)))

# ======================= CIERRE =======================
sc("Un país que desapareció en un fin de semana. Sin batallas, sin un solo disparo. Bastaron unas llamadas de teléfono, un telegrama que nadie llegó a enviar y una multitud dispuesta a aplaudir. "
   "Y detrás de los aplausos, los cepillos en las aceras, los trenes a Dachau y la escalera de Mauthausen.", M,
   bg='heldenplatz',
   html=H('center', ('h3', 'un fin de semana', 'Un país desaparece en un fin de semana'), ('h3', 'unas llamadas', 'Unas llamadas. Un telegrama. Aplausos.'),
          ('h2 red tw', 'detras de los aplausos', 'Y detrás de los aplausos…', G)))
sc("Porque las dictaduras no siempre llegan con tanques: a veces llegan entre flores, y cuando se marchan las flores, se quedan los tanques.", M,
   bg='jubilo',
   html=H('center', ('q', 'porque las dictaduras', 'Las dictaduras no siempre llegan con tanques:<br>a veces llegan entre flores.')))
sc("En el próximo capítulo viajamos a 1940: Dunkerque, la playa donde casi se perdió la guerra, y los barcos de pescadores que salvaron a un ejército entero. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿crees que Austria fue víctima o cómplice?", M,
   bg='heldenplatz',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Dunkerque</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: USHMM, DÖW, Memorial de Mauthausen, Casa de la Historia de Austria, '
        'Encyclopaedia Britannica, actas del juicio de Núremberg, Departamento de Estado de EE. UU. (FRUS, 1938). Imágenes: Bundesarchiv, Wikimedia Commons, «The Nazis Strike» (1943). Cifras aproximadas.</div></div>')

spec = dict(title='Anschluss', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/multitud.jpg', 'fy': 0.6, 'face': {'img': 'img/schuschnigg.jpg', 'fy': 0.2, 'w': 40}, 'l1': 'Sin un solo', 'l2': 'disparo'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
