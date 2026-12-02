# Imágenes y clips del capítulo 29 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «Why We Fight» (Prelude to War, The Nazis Strike, Divide and Conquer), película de Viena 1938 (Monson Collection, Prelinger Archives, CC0), juicios de Núremberg y Eichmann.
# Símbolos nazis solo en contexto histórico: nunca en los primeros segundos ni en la miniatura. Nada de cadáveres.
import json, os
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, '..', '..'))
spec = json.load(open(os.path.join(here, 'spec.json')))
S = spec['scenes']

def ok(p): return os.path.exists(os.path.join(here, p)) or os.path.exists(os.path.join(root, p))
def L(src, cue=None, **kw):
    d = {('clip' if src.endswith('.mp4') else 'img'): src, **kw}
    if cue: d['cue'] = cue
    return d
def who(name, role): return {'name': name, 'role': role}
C, I, P = 'clips/', 'img/', 'personas/'

HITLER = who('Adolf Hitler', 'Führer de Alemania')
NS = ' · «Why We Fight: The Nazis Strike» (1943)'
PW = ' · «Why We Fight: Prelude to War» (1942)'
DC = ' · «Why We Fight: Divide and Conquer» (1943)'
MO = ' · Viena, 1938 (Monson Collection, Prelinger Archives)'
BA = ' (Bundesarchiv)'
SCH = who('Kurt Schuschnigg', 'Canciller de Austria, 1934-1938')
SEYSS = who('Arthur Seyss-Inquart', 'Abogado nazi austriaco')
MUSSO = who('Benito Mussolini', 'Dictador de Italia')
GOR = who('Hermann Göring', 'Número dos del régimen nazi')

M = {
 0: ([L(I+'multitud.jpg', cap='Viena, plaza de los Héroes, 15 de marzo de 1938'+BA), L(C+'a_entrada.mp4', 'una multitud enorme', cap='Tropas alemanas en Austria, marzo de 1938'+NS), L(I+'frontera.jpg', 'tres dias antes', cap='Paso fronterizo austriaco, marzo de 1938'+BA)], {'shade': True}),
 1: ([L(I+'jubilo.jpg', cap='Viena, 12 de marzo de 1938'+BA), L(C+'a_calle.mp4', 'sin un solo disparo'), L(C+'m_jude.mp4', 'cuando se apagaron', cap='Comercio judío marcado con la palabra «Jude»'+MO)], {'shade': True}),
 2: ([L(I+'viena_1928.jpg', cap='Desfile ante el Parlamento de Viena, 1928'+BA), L(C+'a_mapa.mp4', 'una pequena republica', cap='Austria en el mapa'+NS)], {'shade': True}),
 3: ([L(I+'viena_1930.jpg', cap='El Parlamento austriaco, 1930'+BA), L(I+'viena_1928.jpg', 'saint-germain', zoom=1.4, fx=0.3, fy=0.6)], {'shade': True}),
 4: ([L(I+'frontera.jpg', zoom=1.2), L(C+'h_marcha.mp4', 'una amenaza para otros', cap='Marcha nazi en Alemania'+PW)], {'shade': True}),
 5: ([L(P+'hitler.jpg', fy=0.15, who=who('Adolf Hitler', 'Nacido en Braunau am Inn, 1889'))], {'side': 'right'}),
 6: ([L(C+'h_multitud.mp4', cap='Mitin nazi'+PW), L(C+'h_balcon.mp4', 'volver a casa', cap='Hitler saluda desde un balcón'+PW)], {'shade': True}),
 7: ([L(P+'hitler.jpg', fy=0.15, zoom=1.5), L(I+'lueger.jpg', 'karl lueger', fy=0.2, who=who('Karl Lueger', 'Alcalde de Viena, 1897-1910'))], {'side': 'right'}),
 8: ([L(I+'dollfuss.jpg', fy=0.2, who=who('Engelbert Dollfuss', 'Canciller de Austria, 1932-1934')), L(I+'viena_1930.jpg', 'cerro el parlamento', zoom=1.3)], {'side': 'right'}),
 9: ([L(I+'dollfuss.jpg', fy=0.25, zoom=1.3), L(I+'dollfuss.jpg', 'murio desangrandose', fy=0.15, zoom=1.7)], {'side': 'right'}),
 10: ([L(I+'mussolini_cara.jpg', fy=0.2, who=MUSSO), L(C+'i_mussolini.mp4', 'paso del brennero', cap='Benito Mussolini'+PW), L(C+'i_mussolini_habla.mp4', 'marcha atras')], {'side': 'right'}),
 11: ([L(I+'schuschnigg.jpg', fy=0.2, who=SCH), L(I+'schuschnigg_1934.jpg', 'casi imposible', fy=0.3)], {'side': 'right'}),
 12: ([L(C+'i_barco.mp4', cap='Tropas italianas hacia Etiopía, 1935'+PW), L(C+'i_tanques.mp4', 'se fue acercando', cap='La invasión italiana de Etiopía'+PW), L(I+'schuschnigg_mussolini.jpg', 'sin protector', cap='Mussolini y Schuschnigg en Venecia (Rijksmuseum)')], {'shade': True}),
 13: ([L(I+'berghof.jpg', cap='El gran salón del Berghof, la residencia de Hitler, 1936'+BA), L(C+'a_mandos.mp4', 'varios generales', cap='Hitler y sus mandos'+NS)], {'shade': True}),
 14: ([L(P+'hitler.jpg', fy=0.15, zoom=1.2), L(I+'berghof.jpg', 'invadir austria', zoom=1.4, fx=0.6)], {'side': 'right'}),
 15: ([L(I+'seyss_cara.jpg', fy=0.2, who=SEYSS), L(I+'schuschnigg.jpg', 'el lobo entraba', fy=0.25, zoom=1.2)], {'side': 'right'}),
 16: ([L(C+'n_multitud.mp4', cap='Concentración nazi'+NS), L(C+'h_marcha.mp4', 'enfrentamientos', clipStart=4)], {'shade': True}),
 17: ([L(I+'schuschnigg_1934.jpg', fy=0.3, who=SCH), L(I+'schuschnigg.jpg', 'el domingo 13', fy=0.2, zoom=1.15)], {'side': 'right'}),
 18: ([L(I+'schuschnigg_1934.jpg', fy=0.3, zoom=1.3), L(C+'p_jovenes.mp4', 'sobre todo jovenes', cap='Jóvenes nazis'+PW)], {'shade': True}),
 19: ([L(P+'hitler.jpg', fy=0.15, zoom=1.35), L(C+'a_mandos.mp4', 'preparar a toda prisa', clipStart=1)], {'side': 'right'}),
 20: ([L(I+'seyss_cara.jpg', fy=0.25, zoom=1.2), L(C+'a_mapa.mp4', 'debia dimitir', clipStart=1)], {'side': 'right'}),
 21: ([L(P+'goring.jpg', fy=0.15, who=GOR), L(C+'d_goring.mp4', 'decenas de llamadas', cap='Hermann Göring'+DC), L(C+'g_goring.mp4', 'juicio de nuremberg', cap='Göring en el juicio de Núremberg, 1946')], {'side': 'right'}),
 22: ([L(I+'schuschnigg.jpg', fy=0.2, zoom=1.3), L(I+'schuschnigg_1934.jpg', 'dios proteja', fy=0.3, zoom=1.2)], {'side': 'right'}),
 23: ([L(I+'miklas.jpg', fy=0.2, who=who('Wilhelm Miklas', 'Presidente de Austria')), L(P+'goring.jpg', 'dicto por telefono', fy=0.15, zoom=1.2)], {'side': 'right'}),
 24: ([L(C+'d_goring.mp4', clipStart=4), L(I+'seyss_nuremberg.jpg', 'segun se leyo', cap='Seyss-Inquart en el banquillo de Núremberg (Rijksmuseum)')], {'shade': True}),
 25: ([L(I+'mussolini_cara.jpg', fy=0.2, zoom=1.15), L(C+'i_mussolini_habla.mp4', 'no moveria un dedo', clipStart=3), L(C+'h_balcon.mp4', 'se lo olvidaria')], {'side': 'right'}),
 26: ([L(I+'frontera.jpg', cap='Un blindado alemán cruza la frontera austriaca, marzo de 1938'+BA), L(C+'a_frontera.mp4', 'los guardias', cap='12 de marzo de 1938: se levanta la barrera'+NS), L(C+'a_entrada.mp4', 'no hubo combates')], {'shade': True}),
 27: ([L(I+'jubilo.jpg', zoom=1.2), L(C+'a_calle.mp4', 'una fiesta', cap='Calle austriaca, marzo de 1938'+NS)], {'shade': True}),
 28: ([L(C+'a_desfile.mp4', cap='Columnas alemanas'+NS), L(C+'a_coches.mp4', 'vehiculos parados')], {'shade': True}),
 29: ([L(C+'a_hitler_coche.mp4', cap='Hitler entra en Austria, 12 de marzo de 1938'+NS), L(I+'barrera.jpg', 'llego a linz', cap='La comitiva de Hitler entre la multitud, marzo de 1938'+BA)], {'shade': True}),
 30: ([L(I+'barrera.jpg', zoom=1.3, fx=0.6), L(I+'viena_anschluss.jpg', 'una ley', cap='Viena, marzo de 1938'+BA)], {'shade': True}),
 31: ([L(I+'heldenplatz.jpg', cap='Hitler habla en la plaza de los Héroes, 15 de marzo de 1938'+BA), L(I+'heldenplatz3.jpg', 'cientos de miles', cap='La plaza de los Héroes, 15 de marzo de 1938 (NARA)')], {'shade': True}),
 32: ([L(I+'innitzer.jpg', fy=0.2, who=who('Theodor Innitzer', 'Cardenal arzobispo de Viena')), L(I+'innitzer_carta.jpg', 'heil hitler', cap='La declaración de los obispos, con la firma de Innitzer'), L(C+'p_jovenes.mp4', 'juventudes hitlerianas', cap='Juventudes Hitlerianas'+PW)], {'side': 'right'}),
 33: ([L(C+'m_cartel.mp4', cap='Cartel antisemita de «Der Stürmer» en Viena'+MO), L(I+'viena_anschluss.jpg', 'la primera noche', zoom=1.3, fy=0.6)], {'shade': True}),
 34: ([L(I+'viena_fregar.jpg', cap='Judíos obligados a fregar una acera de Viena, 1938 (USHMM)'), L(I+'viena_fregar.jpg', 'muchos se reian', zoom=1.4, fx=0.3, fy=0.3)], {'shade': True}),
 35: ([L(C+'m_jude.mp4', cap='«Jude»: comercios judíos marcados'+MO), L(C+'m_dachau.mp4', 'a dachau', cap='«Nach Dachau», «A Dachau»'+MO), L(I+'tienda_aria.jpg', 'nadie los detuvo', cap='«Firma aria»: una perfumería de Viena rechaza a los clientes judíos (USHMM)')], {'shade': True}),
 36: ([L(I+'viena_templo2.jpg', cap='La SS en la sede de la comunidad judía de Viena, marzo de 1938'+BA), L(I+'viena_templo.jpg', 'decenas de miles', cap='Registro de la SS en Viena, marzo de 1938'+BA)], {'shade': True}),
 37: ([L(I+'dachau1.jpg', cap='Presos en el campo de Dachau, 1938'+BA), L(I+'figl.jpg', 'leopold figl', fx=0.3, who=who('Leopold Figl', 'Preso en Dachau, canciller tras la guerra'))], {'shade': True}),
 38: ([L(C+'m_escaparate.mp4', cap='Escaparate pintarrajeado'+MO), L(I+'friedell_casa.jpg', 'egon friedell', cap='Placa en la casa de Egon Friedell: «Aquí saltó a la muerte el 16-3-1938, por miedo a ser detenido por las SA»')], {'shade': True}),
 39: ([L(I+'freud.jpg', fy=0.2, who=who('Sigmund Freud', 'Padre del psicoanálisis')), L(I+'freud.jpg', 'sus cuatro hermanas', fy=0.25, zoom=1.3)], {'side': 'right'}),
 40: ([L(I+'bloch.jpg', cap='Eduard Bloch en su consulta de Linz'+BA, who=who('Eduard Bloch', 'Médico de la madre de Hitler')), L(I+'bloch.jpg', 'estados unidos', zoom=1.4, fx=0.3, fy=0.5)], {'shade': True}),
 41: ([L(P+'eichmann.jpg', fy=0.2, who=who('Adolf Eichmann', 'Oficial de las SS')), L(I+'cola_visados.jpg', 'una oficina', cap='Judíos de Viena hacen cola para pedir visados, 1938 (USHMM)'), L(C+'n_maletas.mp4', 'dejar casi todo', cap='Equipajes'+NS)], {'side': 'right'}),
 42: ([L(I+'votacion.jpg', cap='Cola para votar en Viena, 10 de abril de 1938'+BA), L(C+'h_multitud.mp4', 'el de hitler', clipStart=2)], {'shade': True}),
 43: ([L(I+'papeleta.jpg', cap='La papeleta del 10 de abril de 1938'), L(I+'votacion.jpg', 'no pudieron votar', zoom=1.3, fx=0.6)], {'shade': True}),
 44: ([L(I+'heldenplatz2.jpg', cap='Viena, 16 de marzo de 1938'+BA), L(C+'a_mapa.mp4', 'provincias alpinas', clipStart=2)], {'shade': True}),
 45: ([L(I+'mauthausen.jpg', cap='Presos en la escalera de la cantera de Mauthausen'+BA), L(I+'mauthausen_hoy.jpg', 'la escalera de la muerte', cap='La cantera de Mauthausen hoy')], {'shade': True}),
 46: ([L(C+'boix_estrado.mp4', cap='Francisco Boix, preso español de Mauthausen, declara en Núremberg, 1946'), L(I+'mauthausen.jpg', 'al menos 90.000', zoom=1.3, fy=0.4)], {'shade': True}),
 47: ([L(I+'sinagoga_quemada.jpg', cap='Una sinagoga alemana en llamas, noviembre de 1938'+BA), L(I+'dachau2.jpg', 'mas de 6.000', cap='Presos trabajando en Dachau'+BA)], {'shade': True}),
 48: ([L(I+'kindertransport.jpg', cap='Niños judíos refugiados llegan a Inglaterra, 1938'+BA), L(C+'d_refugiados.mp4', 'poco despues', cap='Refugiados'+DC), L(C+'n_maletas.mp4', 'deportados', clipStart=3)], {'shade': True}),
 49: ([L(I+'schuschnigg.jpg', fy=0.2, who=who('Kurt Schuschnigg', 'Siete años preso')), L(I+'schuschnigg_1934.jpg', 'sobrevivio', fy=0.3)], {'side': 'right'}),
 50: ([L(I+'seyss_nuremberg.jpg', cap='Seyss-Inquart en el banquillo de Núremberg (Rijksmuseum)'), L(C+'g_acusados.mp4', 'condenado a muerte', cap='Los acusados de Núremberg, 1946')], {'shade': True}),
 51: ([L(C+'a_saludo.mp4', cap='Soldados alemanes'+NS), L(C+'h_marcha.mp4', 'la maquinaria del terror', clipStart=6)], {'shade': True}),
 52: ([L(I+'heldenplatz3.jpg', zoom=1.3, fy=0.7), L(C+'a_calle.mp4', 'tambien recordaba')], {'shade': True}),
 53: ([L(I+'waldheim.jpg', fy=0.2, who=who('Kurt Waldheim', 'Presidente de Austria, 1986-1992'))], {'side': 'right'}),
 54: ([L(I+'vranitzky.jpg', fy=0.2, who=who('Franz Vranitzky', 'Canciller de Austria, 1986-1997'))], {'side': 'right'}),
 55: ([L(I+'heldenplatz_hoy.jpg', cap='Fiesta de la Alegría en la plaza de los Héroes, 8 de mayo de 2022'), L(I+'fiesta_2013.jpg', 'una fiesta', cap='La primera Fiesta de la Alegría, 8 de mayo de 2013')], {'shade': True}),
 56: ([L(I+'heldenplatz.jpg', zoom=1.2), L(C+'m_dachau.mp4', 'detras de los aplausos', clipStart=3), L(I+'mauthausen.jpg', 'la escalera de mauthausen', zoom=1.2)], {'shade': True}),
 57: ([L(I+'jubilo.jpg', zoom=1.3, fx=0.4), L(C+'a_frontera.mp4', 'se quedan los tanques')], {'shade': True}),
 58: ([L(C+'dunkerque_mar.mp4', cap='Dunkerque, 1940'), L(C+'dunkerque_soldados.mp4', 'suscribete')], {'shade': True}),
}
falta = set()
for i, (layers, opts) in M.items():
    sc = S[i]
    for x in layers:
        if not ok(x.get('img') or x.get('clip')): falta.add(x.get('img') or x.get('clip'))
    layers = [x for x in layers if ok(x.get('img') or x.get('clip'))]
    if not layers: continue
    side = opts.get('side', sc.get('side')); sc.pop('side', None)
    if side: sc['side'] = side
    if 'shade' in opts and not all(x.get('dark') for x in layers): sc['shade'] = opts['shade']
    if all(x.get('dark') for x in layers): sc.pop('shade', None)
    sc['imgs'] = layers
    if side == 'right' and 'html' in sc: sc['html'] = sc['html'].replace('class="ov center"', 'class="ov left"')

json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
n = sum(len(s.get('imgs', [])) or 1 for s in S)
nc = sum(1 for s in S if any('clip' in x for x in s.get('imgs', [])))
print(f'OK spec.json · {len(S)} escenas · {n} imágenes/clips · escenas con clip: {nc}/{len(S)}')
if falta: print('FALTAN:', sorted(falta))
