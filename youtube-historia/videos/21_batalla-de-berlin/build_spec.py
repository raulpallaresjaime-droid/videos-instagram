# Genera spec.json del episodio 21 (mini documental 15-20 min). Uso: python3 build_spec.py && python3 imagenes.py
# Este archivo tiene el guion (say), los textos en pantalla (html) y un fondo por escena (bg).
# Las imágenes y clips de cada escena (imgs, con rótulos y pies) se añaden en imagenes.py.
# Norma: nada explícito (ni cadáveres ni los niños de Goebbels en imagen). Símbolos nazis solo con contexto.
# Fuentes: DHM, Britannica, Krivoshéiev (bajas soviéticas), FSB/archivos (restos de Hitler), MI5 (Hitler's last days), Beevor.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))
FB = 'reichstag'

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
sc("Berlín, 30 de abril de 1945, hacia las tres y media de la tarde. Ocho metros bajo tierra, en un búnker de hormigón, se oye un disparo. "
   "Adolf Hitler acaba de quitarse la vida. Arriba, los soldados soviéticos están a pocos cientos de metros.", T,
   bg='berlin', shade=True,
   html=H('center', ('date', 0, '30 de abril de 1945 · 15:30'), ('big', 0.3, 'El búnker'),
          ('h2 red tw', 'a pocos cientos de metros', 'Los soviéticos, a unos cientos de metros', 'margin-top:20px')))
sc("Esta es la historia de la batalla de Berlín: las dos últimas semanas del Tercer Reich, contadas desde las calles destruidas y desde el búnker donde Hitler vivió sus últimos días.", M,
   bg='berlin', shade=True,
   html=H('center', ('tag', 0.4, 'Capítulo 21'), ('h1', 'la batalla de berlin', 'Berlín, 1945'),
          ('date', 'sus ultimos dias', 'Los últimos días del Tercer Reich', G)))

# ======================= 1945 =======================
sc("A principios de 1945, Alemania estaba rodeada. En el este, el Ejército Rojo había llegado al río Oder, a unos 70 kilómetros de Berlín. En el oeste, británicos y estadounidenses cruzaban el Rin.", I,
   bg='mapa',
   html=H('left', ('h3', 'al rio oder', 'Este: el Oder, a 70 km de Berlín'), ('h3', 'cruzaban el rin', 'Oeste: los aliados cruzan el Rin'),
          ('h2 red tw', 'estaba rodeada', 'Alemania, rodeada', G)))
sc("El 16 de enero, Hitler se había instalado en un búnker bajo el jardín de la Cancillería, en el centro de Berlín. Unas treinta habitaciones pequeñas, con un techo de hormigón de varios metros de grosor. El aire llegaba por ventiladores y la luz era siempre artificial. "
   "Ya no volvería a salir de la ciudad.", T,
   bg='cancilleria',
   html=H('left', ('date', 'el 16 de enero', '16 de enero de 1945'), ('h2 tw', 'un bunker', 'El Führerbunker'),
          ('h3 dim', 'unas treinta habitaciones', '≈ 30 habitaciones bajo la Cancillería', G)))
sc("Tenía 55 años, pero parecía mucho mayor. Caminaba encorvado, arrastraba una pierna y le temblaba la mano izquierda. Los médicos que lo examinaron después creen que sufría párkinson.", M,
   side='right',
   html=H('left', ('h3', 'parecia mucho mayor', 'Parecía un anciano'), ('h3', 'le temblaba la mano', 'Le temblaba la mano'),
          ('h2 red tw', 'parkinson', '¿Párkinson?', G)))
sc("El 20 de marzo salió por última vez ante una cámara. En el jardín de la Cancillería condecoró a un grupo de niños de las Juventudes Hitlerianas que habían luchado en el frente. "
   "Algunos tenían doce años. Fue la última vez que los alemanes vieron a Hitler en un noticiario.", M,
   bg='ninos_soldado',
   html=H('left', ('date', 'el 20 de marzo', '20 de marzo de 1945'), ('h3', 'juventudes hitlerianas', 'Niños de las Juventudes Hitlerianas'),
          ('h2 red tw', 'doce anos', 'Algunos tenían 12 años', G)))
sc("Ese mismo mes, Hitler firmó una orden terrible: destruir todo lo que pudiera servir al enemigo. Puentes, fábricas, centrales eléctricas, depósitos de agua. "
   "Si Alemania perdía la guerra, pensaba, el pueblo alemán no merecía sobrevivir. Su ministro Albert Speer se dedicó a sabotear la orden.", T,
   bg='ruinas',
   html=H('left', ('h3', 'destruir todo', '«Destruidlo todo»'), ('h3 dim', 'puentes, fabricas', 'Puentes · fábricas · agua · luz'),
          ('h2 amber tw', 'sabotear la orden', 'Speer la sabotea', G)))

# ======================= LA DEFENSA =======================
sc("Para defender la ciudad, los nazis llamaron a todos los que quedaban. Junto a los restos del ejército formaron el Volkssturm: hombres mayores de sesenta años y chicos de catorce o quince, "
   "muchos con brazalete en lugar de uniforme.", T,
   bg='volkssturm',
   html=H('left', ('h2 tw', 'el volkssturm', 'El Volkssturm'), ('h3', 'mayores de sesenta', 'Ancianos de más de 60 años'),
          ('h3 red', 'chicos de catorce', 'Chicos de 14 y 15 años', G)))
sc("Les daban unas horas de instrucción y un arma antitanque de un solo uso, el Panzerfaust. Muchos chicos de las Juventudes Hitlerianas murieron defendiendo puentes y calles que ya no tenían ninguna importancia.", M,
   bg='volkssturm',
   html=H('left', ('h3', 'unas horas de instruccion', 'Unas horas de instrucción'), ('h3', 'panzerfaust', 'Un Panzerfaust'),
          ('h2 red tw', 'ninguna importancia', 'Morir por nada', G)))
sc("El jefe de las Juventudes Hitlerianas, Artur Axmann, envió a miles de chicos a defender los puentes de Pichelsdorf, al oeste de la ciudad, para mantener abierta una salida. "
   "Aguantaron varios días frente a los carros soviéticos. Cientos murieron.", M,
   bg='volkssturm',
   html=H('left', ('h3', 'artur axmann', 'Artur Axmann'), ('h2 tw', 'pichelsdorf', 'Los puentes de Pichelsdorf'), ('h3 red', 'cientos murieron', 'Cientos de chicos muertos', G)))
sc("Al otro lado del Oder esperaban más de dos millones de soldados soviéticos, miles de carros de combate y decenas de miles de cañones. Los mandaban dos mariscales rivales: Gueorgui Zhúkov e Iván Kóniev.", T,
   bg='mapa',
   html=H('center', ('big', 'mas de dos millones', '2.000.000+'), ('h3', 'soldados sovieticos', 'soldados soviéticos'),
          ('h3 amber', 'zhukov', 'Zhúkov · Kóniev', G)))
sc("Stalin los puso a competir. Quería Berlín cuanto antes: antes de que llegaran los aliados occidentales y antes del 1 de mayo, el día de los trabajadores, la gran fiesta soviética.", I,
   side='right',
   html=H('left', ('h2 tw', 'stalin', 'Stalin'), ('h3', 'a competir', 'Zhúkov contra Kóniev'), ('h3 red', 'antes del 1 de mayo', 'Antes del 1 de mayo', G)))

sc("Stalin trazó en el mapa una línea entre los dos frentes, pero la borró a propósito cerca de Berlín. El que llegara antes se llevaría la gloria. "
   "La rivalidad entre los dos mariscales costó miles de vidas.", T,
   bg='mapa',
   html=H('left', ('h3', 'una linea', 'Una línea en el mapa…'), ('h3', 'la borro a proposito', '…borrada cerca de Berlín'), ('h2 red tw', 'costo miles de vidas', 'La rivalidad costó miles de vidas', G)))
# ======================= SEELOW =======================
sc("El 16 de abril, de madrugada, empezó el ataque. Miles de cañones dispararon a la vez sobre las colinas de Seelow, al oeste del Oder. "
   "Zhúkov encendió además más de cien reflectores para cegar a los alemanes.", T,
   bg='artilleria',
   html=H('left', ('date', 'el 16 de abril', '16 de abril de 1945'), ('h2 tw', 'colinas de seelow', 'Las colinas de Seelow'),
          ('h3 amber', 'mas de cien reflectores', '+100 reflectores', G)))
sc("Pero los reflectores se reflejaron en el humo y el polvo, y cegaron también a sus propios soldados. Los alemanes resistieron tres días en las colinas. "
   "Fue una de las batallas más sangrientas del final de la guerra: allí murieron decenas de miles de soldados de los dos bandos.", T,
   bg='artilleria',
   html=H('left', ('h3', 'cegaron tambien', 'Cegaron a sus propios soldados'), ('h3', 'tres dias', 'Tres días de resistencia'),
          ('h2 red tw', 'mas sangrientas', 'Una carnicería', G)))
sc("El 20 de abril, Hitler cumplió 56 años. Los jefes nazis acudieron al búnker por última vez a felicitarlo. Esa misma tarde, la artillería soviética empezó a disparar sobre Berlín. "
   "Göring y Himmler se marcharon de la ciudad.", M,
   bg='cancilleria',
   html=H('left', ('date', 'el 20 de abril', '20 de abril · 56 años'), ('h3', 'por ultima vez', 'La última reunión'),
          ('h3 red', 'goring y himmler se marcharon', 'Göring y Himmler huyen', G)))

# ======================= EL CERCO =======================
sc("El 22 de abril, en una reunión en el búnker, Hitler se derrumbó. Gritó que todos lo habían traicionado, que la guerra estaba perdida. Por primera vez lo reconoció. "
   "Y anunció que se quedaría en Berlín hasta el final.", T,
   side='right',
   html=H('left', ('date', 'el 22 de abril', '22 de abril'), ('h3', 'se derrumbo', 'Hitler se derrumba'),
          ('h2 red tw', 'la guerra estaba perdida', '«La guerra está perdida»', G)))
sc("Al día siguiente, Göring le envió un telegrama desde Baviera: si no recibía respuesta, asumiría el mando del Reich. Hitler lo consideró una traición. Lo destituyó de todos sus cargos y ordenó detenerlo.", T,
   bg='documentos',
   html=H('left', ('h2 tw', 'un telegrama', 'El telegrama de Göring'), ('h3', 'asumiria el mando', '«Asumiré el mando»'), ('h3 red', 'ordeno detenerlo', 'Hitler ordena detenerlo', G)))
sc("Ese mismo día, Albert Speer bajó al búnker a despedirse. Según contó después, le confesó a Hitler que había saboteado su orden de destruirlo todo. "
   "Hitler no reaccionó. Speer salió de Berlín en avión esa misma noche.", I,
   bg='cancilleria',
   html=H('left', ('h2 tw', 'albert speer', 'Albert Speer'), ('h3', 'a despedirse', 'La despedida'), ('h3 amber', 'habia saboteado', '«Saboteé tu orden»', G)))
sc("El 25 de abril, las tropas soviéticas cerraron el cerco alrededor de Berlín. Ese mismo día, a unos cien kilómetros, soldados soviéticos y estadounidenses se encontraron en el río Elba, en Torgau. "
   "Alemania quedaba partida en dos.", I,
   bg='torgau',
   html=H('left', ('date', 'el 25 de abril', '25 de abril de 1945'), ('h3', 'cerraron el cerco', 'Berlín, cercada'),
          ('h2 amber tw', 'torgau', 'Torgau: soviéticos y americanos se dan la mano', G)))

sc("Hitler puso su última esperanza en el 12.º Ejército del general Walther Wenck, que debía romper el cerco desde el oeste. Preguntaba por él una y otra vez. "
   "Pero Wenck no tenía fuerzas para llegar a Berlín. Lo que hizo fue abrir un pasillo para que decenas de miles de soldados y civiles huyeran hacia los estadounidenses.", T,
   bg='mapa',
   html=H('left', ('h2 tw', 'walther wenck', 'El ejército de Wenck'), ('h3', 'una y otra vez', '«¿Dónde está Wenck?»'),
          ('h3 amber', 'abrir un pasillo', 'Un pasillo hacia los americanos', G)))
# ======================= LAS CALLES =======================
sc("Dentro de la ciudad vivían todavía más de dos millones de civiles, sobre todo mujeres, niños y ancianos. Pasaban los días en sótanos y estaciones de metro, sin agua corriente, sin luz y con muy poca comida.", M,
   bg='berlin',
   html=H('center', ('h3', 'mas de dos millones de civiles', '+2 millones de civiles'), ('h3 dim', 'sotanos y estaciones de metro', 'Sótanos · metro'),
          ('h2 red tw', 'muy poca comida', 'Sin agua · sin luz · sin comida', G)))
sc("Los combates se libraban calle a calle, casa a casa. Los soldados soviéticos abrían agujeros en las paredes para pasar de un edificio a otro. Los alemanes disparaban desde los tejados y los sótanos.", T,
   bg='berlin',
   html=H('left', ('h2 tw', 'calle a calle', 'Calle a calle'), ('h3', 'agujeros en las paredes', 'Agujeros en las paredes'),
          ('h3 red', 'tejados y los sotanos', 'Disparos desde tejados y sótanos', G)))
sc("En la ciudad había también cientos de miles de trabajadores forzosos extranjeros, prisioneros de guerra y algunos judíos escondidos que habían sobrevivido años en Berlín con documentos falsos o en sótanos de amigos. "
   "Para ellos, la llegada del Ejército Rojo fue la libertad.", I,
   bg='berlin',
   html=H('left', ('h3', 'trabajadores forzosos', 'Trabajadores forzosos'), ('h3', 'judios escondidos', 'Judíos escondidos durante años'),
          ('h2 amber tw', 'fue la libertad', 'Para ellos, la libertad', G)))
sc("Mientras tanto, las SS ahorcaban en farolas a soldados y civiles acusados de cobardía, con carteles colgados al cuello. El régimen seguía matando a su propia gente hasta el último día.", M,
   bg='berlin',
   html=H('center', ('h3', 'acusados de cobardia', '«Cobardes»'), ('h2 red tw', 'a su propia gente', 'Matando a su propia gente', G)))
sc("Entre los defensores de la Cancillería había también un pequeño grupo de voluntarios españoles de las SS, restos de los que habían ido al frente ruso con la División Azul. "
   "Algunos lucharon hasta el final a pocos metros del búnker.", I,
   bg='cancilleria',
   html=H('left', ('h3', 'voluntarios espanoles', 'Voluntarios españoles'), ('h3 dim', 'division azul', 'Restos de la División Azul'),
          ('h2 amber tw', 'hasta el final', 'Hasta el final, junto al búnker', G)))

# ======================= EL BÚNKER =======================
sc("En el búnker, la vida se volvió irreal. Hitler movía sobre el mapa ejércitos que ya no existían. Algunos de sus ayudantes bebían, otros escribían cartas de despedida. "
   "Su secretaria, Traudl Junge, contó años después que todos esperaban el final.", M,
   bg='cancilleria',
   html=H('left', ('h3', 'ejercitos que ya no existian', 'Ejércitos que ya no existían'), ('h3', 'traudl junge', 'Traudl Junge, su secretaria'),
          ('h2 red tw', 'esperaban el final', 'Todos esperaban el final', G)))
sc("El 28 de abril llegó otra noticia por la radio británica: Himmler había intentado negociar en secreto la rendición con los aliados occidentales. "
   "Hitler, furioso, ordenó detenerlo. Su enlace en el búnker, Hermann Fegelein, cuñado de Eva Braun, fue fusilado.", T,
   bg='documentos',
   html=H('left', ('date', 'el 28 de abril', '28 de abril'), ('h3', 'himmler', 'Himmler negocia a escondidas'),
          ('h2 red tw', 'fue fusilado', 'Fegelein, fusilado', G)))
sc("Ese mismo día, en Italia, partisanos italianos fusilaron a Mussolini. Sus cuerpos fueron colgados boca abajo en una plaza de Milán. Hitler no quería acabar así: ordenó que su cadáver fuera quemado.", T,
   side='right',
   html=H('left', ('h2 tw', 'mussolini', 'Mussolini, 28 de abril'), ('h3 dim', 'una plaza de milan', 'Colgado en Milán'),
          ('h3 red', 'que su cadaver fuera quemado', '«Quemad mi cuerpo»', G)))
sc("En la madrugada del 29 de abril, Hitler se casó con Eva Braun, su pareja desde hacía más de diez años. Después dictó su testamento político. "
   "En él volvía a culpar a los judíos de la guerra y nombraba sucesor al almirante Karl Dönitz.", M,
   bg='documentos',
   html=H('left', ('date', 'el 29 de abril', '29 de abril'), ('h3', 'se caso con eva braun', 'Se casa con Eva Braun'),
          ('h2 red tw', 'culpar a los judios', 'Su testamento: odio hasta el final', G), ('h3', 'karl donitz', 'Sucesor: Karl Dönitz')))

sc("Eva Braun tenía 33 años. Había conocido a Hitler en Múnich, en la tienda de fotografía donde trabajaba, cuando tenía 17. Durante años, los alemanes ni siquiera supieron que existía. "
   "Había llegado al búnker por voluntad propia, a mediados de abril.", I,
   bg='documentos',
   html=H('left', ('h2 tw', 'eva braun', 'Eva Braun'), ('h3', 'tenia 33 anos', '33 años'), ('h3 dim', 'ni siquiera supieron', 'Los alemanes no sabían que existía', G)))
sc("Hitler desconfiaba hasta del veneno que le había dado Himmler. Ordenó probar una de las cápsulas de cianuro con su perra, Blondi. La perra murió en el acto.", T,
   bg='cancilleria',
   html=H('center', ('h3', 'desconfiaba hasta del veneno', 'Desconfiaba hasta del veneno'), ('h2 red tw', 'su perra, blondi', 'Lo probó con su perra, Blondi', G)))
# ======================= 30 DE ABRIL =======================
sc("El 30 de abril, después de comer, Hitler se despidió de su personal. Se encerró con Eva Braun en una pequeña habitación. Hacia las tres y media, ella tomó veneno y él se disparó.", M,
   bg='cancilleria',
   html=H('center', ('date', 'el 30 de abril', '30 de abril'), ('h3', 'se despidio', 'Se despide'), ('h2 red tw', 'se disparo', 'Suicidio', G)))
sc("Sus ayudantes subieron los cuerpos al jardín de la Cancillería, los rociaron con gasolina y les prendieron fuego, mientras caían los proyectiles soviéticos. "
   "El hombre que había llevado a Europa a la guerra terminaba en un cráter de bomba.", M,
   bg='cancilleria',
   html=H('left', ('h3', 'al jardin de la cancilleria', 'El jardín de la Cancillería'), ('h3', 'gasolina', 'Gasolina y fuego'),
          ('h2 red tw', 'un crater de bomba', 'En un cráter de bomba', G)))
sc("Ese mismo día, los soldados soviéticos asaltaron el Reichstag, el antiguo Parlamento, convertido en símbolo de la Alemania nazi. Se luchó planta por planta. "
   "Por la noche, una bandera roja ondeaba en el tejado.", T,
   bg='reichstag',
   html=H('left', ('h2 tw', 'el reichstag', 'El Reichstag'), ('h3', 'planta por planta', 'Planta por planta'), ('h3 red', 'una bandera roja', 'Una bandera roja en el tejado', G)))
sc("La famosa foto de la bandera soviética sobre el Reichstag la tomó el fotógrafo Yevgueni Jaldéi el 2 de mayo, repitiendo la escena para la cámara. "
   "Después se retocó: uno de los soldados llevaba dos relojes en las muñecas, probablemente robados, y hubo que borrar uno.", I,
   bg='reichstag',
   html=H('left', ('h3', 'yevgueni jaldei', 'Yevgueni Jaldéi'), ('h3', 'repitiendo la escena', 'Escena repetida para la cámara'),
          ('h2 amber tw', 'dos relojes', 'Le borraron un reloj', G)))

# ======================= EL FINAL =======================
sc("El 1 de mayo, Joseph Goebbels, nombrado canciller en el testamento de Hitler, intentó negociar con los soviéticos. Exigían la rendición sin condiciones. "
   "Esa noche, Goebbels y su mujer, Magda, mataron a sus seis hijos con veneno y después se suicidaron.", M,
   bg='cancilleria',
   html=H('left', ('date', 'el 1 de mayo', '1 de mayo'), ('h3', 'joseph goebbels', 'Goebbels intenta negociar'),
          ('h2 red tw', 'sus seis hijos', 'Sus seis hijos, asesinados', G)))
sc("Esa misma noche, cientos de personas del búnker intentaron escapar. Martin Bormann, el secretario de Hitler, murió en el intento. "
   "Sus restos no se encontraron hasta 1972, durante unas obras, y una prueba de ADN los confirmó en 1998.", T,
   bg='berlin',
   html=H('left', ('h3', 'intentaron escapar', 'La huida del búnker'), ('h2 tw', 'martin bormann', 'Martin Bormann'),
          ('h3 dim', 'hasta 1972', 'Encontrado en 1972 · ADN en 1998', G)))
sc("El 1 de mayo por la noche, la radio alemana anunció la muerte de Hitler con una mentira: dijo que había caído luchando contra el bolchevismo hasta su último aliento. "
   "Ni siquiera al final contaron la verdad.", T,
   bg='radio',
   html=H('left', ('date', 'el 1 de mayo por la noche', '1 de mayo · radio alemana'), ('q', 'caido luchando', '«Cayó luchando»'), ('h2 red tw', 'ni siquiera al final', 'Mentira hasta el final', G)))
sc("El 2 de mayo, el general Helmuth Weidling, comandante de la defensa de Berlín, firmó la rendición de la ciudad. Altavoces soviéticos recorrieron las ruinas pidiendo a los soldados alemanes que dejaran las armas.", I,
   side='right',
   html=H('left', ('date', 'el 2 de mayo', '2 de mayo de 1945'), ('h2 tw', 'helmuth weidling', 'Helmuth Weidling'), ('h3 amber', 'la rendicion de la ciudad', 'Berlín se rinde', G)))
sc("Seis días después, en el barrio berlinés de Karlshorst, el mariscal alemán Wilhelm Keitel firmó ante Zhúkov la rendición incondicional de Alemania. La guerra en Europa había terminado. En Moscú, por la diferencia horaria, ya era 9 de mayo: por eso Rusia celebra la victoria ese día.", I,
   bg='karlshorst',
   html=H('left', ('date', 'seis dias despues', '8 de mayo de 1945'), ('h3', 'karlshorst', 'Karlshorst, Berlín'),
          ('h2 amber tw', 'la guerra en europa', 'Fin de la guerra en Europa', G)))

# ======================= EL PRECIO =======================
sc("El precio de la batalla fue enorme. Según las cifras oficiales rusas, el Ejército Rojo tuvo unos 81.000 muertos y desaparecidos en la ofensiva sobre Berlín. "
   "Murieron también alrededor de 100.000 soldados alemanes y decenas de miles de civiles.", M,
   bg='ruinas',
   html=H('center', ('h3', 'unos 81.000', 'Soviéticos: ≈ 81.000 muertos'), ('h3', 'alrededor de 100.000', 'Alemanes: ≈ 100.000 soldados'),
          ('h2 red tw', 'decenas de miles de civiles', 'Y decenas de miles de civiles', G)))
sc("Y hubo otra violencia, silenciada durante décadas. En los días siguientes, soldados soviéticos violaron a decenas de miles de mujeres en Berlín. "
   "Muchas no lo contaron nunca. Un diario anónimo de una mujer berlinesa, publicado años después, rompió ese silencio.", M,
   bg='berlin',
   html=H('center', ('h3', 'silenciada durante decadas', 'Una violencia silenciada'), ('h2 red tw', 'decenas de miles de mujeres', 'Decenas de miles de mujeres'),
          ('h3 dim', 'un diario anonimo', '«Una mujer en Berlín», diario anónimo', G)))
sc("Berlín era una ciudad en ruinas. Las mujeres que sacaron los escombros con sus manos, ladrillo a ladrillo, se convirtieron en un símbolo de la posguerra: las «mujeres de los escombros».", M,
   bg='ruinas',
   html=H('left', ('h3', 'una ciudad en ruinas', 'Una ciudad en ruinas'), ('h2 amber tw', 'mujeres de los escombros', '«Mujeres de los escombros»', G)))

sc("Los vencedores se repartieron la ciudad en cuatro sectores: soviético, estadounidense, británico y francés. En julio, Stalin, Truman y Churchill se reunieron en Potsdam, a las afueras. "
   "La alianza contra Hitler empezaba a romperse. Berlín sería durante 45 años el centro de la Guerra Fría.", I,
   bg='potsdam',
   html=H('left', ('h3', 'cuatro sectores', 'Cuatro sectores'), ('h2 tw', 'potsdam', 'Potsdam, julio de 1945'), ('h3 red', 'la guerra fria', 'Comienza la Guerra Fría', G)))
# ======================= EL CUERPO =======================
sc("¿Y el cuerpo de Hitler? Los servicios secretos soviéticos encontraron los restos calcinados en el jardín de la Cancillería a principios de mayo. "
   "Lo identificaron por los dientes: una ayudante de su dentista, Käthe Heusermann, reconoció sus puentes dentales.", I,
   bg='cancilleria',
   html=H('left', ('h3', 'restos calcinados', 'Restos calcinados'), ('h2 tw', 'por los dientes', 'Identificado por los dientes'),
          ('h3 dim', 'kathe heusermann', 'Käthe Heusermann, ayudante del dentista', G)))
sc("Pero Stalin lo mantuvo en secreto. En la conferencia de Potsdam, en julio de 1945, llegó a decir a los aliados que Hitler podía haber escapado, quizá a España o a Argentina. "
   "Esa duda alimentó durante décadas las teorías de la huida.", T,
   side='right',
   html=H('left', ('h3', 'potsdam', 'Potsdam, julio de 1945'), ('h2 red tw', 'a espana o a argentina', '«Quizá en España o Argentina»'),
          ('h3 dim', 'las teorias de la huida', 'Nacen las teorías de la huida', G)))
sc("Los restos se enterraron en secreto varias veces y acabaron en una base soviética en Magdeburgo. En abril de 1970, el jefe del KGB, Yuri Andrópov, ordenó desenterrarlos y quemarlos. "
   "Las cenizas se tiraron a un río cercano. En Moscú se guardan solo un fragmento de mandíbula y otro de cráneo.", I,
   bg='documentos',
   html=timeline([('1945', 'Enterrado en secreto', 'se enterraron en secreto'), ('1970', 'Quemado por el KGB', 'en abril de 1970'), ('Hoy', 'Mandíbula y cráneo en Moscú', 'en moscu')], title='Los restos'))

# ======================= HOY =======================
sc("¿Y el búnker? Los soviéticos lo volaron en parte, y en los años ochenta, cuando Berlín estaba dividida, se construyeron encima bloques de pisos. "
   "Hoy, donde estuvo el búnker hay un aparcamiento. Solo un cartel informativo, colocado en 2006, explica qué hubo allí.", I,
   bg='hoy',
   html=H('left', ('h3', 'bloques de pisos', 'Encima, bloques de pisos'), ('h2 tw', 'un aparcamiento', 'Hoy: un aparcamiento'),
          ('h3 dim', 'un cartel informativo', 'Solo un cartel (2006)', G)))
sc("Fue una decisión consciente: que el lugar donde murió Hitler no se convirtiera nunca en un sitio de peregrinación para nostálgicos. "
   "A pocos minutos de allí se levanta el monumento a los judíos asesinados de Europa.", M,
   bg='hoy',
   html=H('center', ('h3', 'sitio de peregrinacion', 'Que no sea un lugar de culto'), ('h2 amber tw', 'monumento a los judios', 'Al lado: el monumento a los judíos asesinados', G)))
sc("El Reichstag se reconstruyó tras la reunificación de Alemania. En sus paredes todavía se conservan las pintadas que dejaron los soldados soviéticos en 1945: nombres, fechas, ciudades de origen. Hoy es la sede del Parlamento alemán, y su cúpula de cristal permite a los visitantes mirar desde arriba a los diputados.", I,
   bg='reichstag',
   html=H('left', ('h2 tw', 'el reichstag se reconstruyo', 'El Reichstag hoy'), ('h3 amber', 'las pintadas', 'Las pintadas soviéticas de 1945', G)))

# ======================= CIERRE =======================
sc("Hitler prometió un Reich que duraría mil años. Duró doce. Terminó en un búnker bajo tierra, entre las ruinas de la capital que había querido convertir en el centro del mundo.", M,
   bg='ruinas',
   html=H('center', ('h3', 'mil anos', '«Un Reich de mil años»'), ('h2 red tw', 'duro doce', 'Duró doce', G)))
sc("Porque los que prometen gloria eterna rara vez pagan el precio. Lo pagan las ciudades, los soldados de quince años y las madres en los sótanos.", M,
   bg='berlin',
   html=H('center', ('q', 'los que prometen gloria eterna', 'Los que prometen gloria eterna rara vez pagan el precio.<br>Lo pagan los demás.')))
sc("En el próximo capítulo viajamos unas semanas atrás, a febrero de 1945, a una ciudad que ardió en una sola noche: Dresde. Un bombardeo que todavía divide a los historiadores. Si no quieres perdértelo, suscríbete. "
   "Y cuéntame en los comentarios: ¿crees que Hitler podría haber escapado, o te convencen las pruebas?", M,
   bg='berlin',
   html='<div class="ov center"><div class="tag in" data-t="0.2">Próximo capítulo</div><div class="h2 in tw" data-t="0.4">Dresde</div>'
        '<div class="rule in" data-t="0.6"></div><div class="h3 dim in" data-cue="suscribete">Suscríbete para no perdértelo</div>'
        '<div class="who in" data-cue="suscribete" data-d="1.5" style="font-size:24px;margin-top:80px">Fuentes: Deutsches Historisches Museum, Encyclopaedia Britannica, G. F. Krivoshéiev (bajas soviéticas), '
        'archivos del FSB (restos de Hitler), MI5, Antony Beevor («Berlín. La caída: 1945»), Traudl Junge. '
        'Imágenes: Bundesarchiv, US Army, NARA y Wikimedia Commons (créditos en la descripción).</div></div>')

spec = dict(title='Batalla de Berlín', brand='Sombras del 39', voice='hyKxCTlAqtnW188CgltM', model='eleven_v4',
            voice_settings=dict(stability=0.5, similarity_boost=0.75), tail=4, scenes=S,
            thumb={'img': 'img/reichstag.jpg', 'fy': 0.5, 'l1': '8 metros', 'l2': 'bajo tierra'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
txt = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(txt), 'caracteres · ~%.1f min' % (len(txt) / 13.8 / 60))
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
