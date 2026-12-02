# Imágenes y clips del capítulo 26 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «The True Glory» (1945, película oficial aliada, dominio público, restaurada por NARA).
# Nada de cadáveres: ninguna foto de Malmedy ni de los muertos en la nieve.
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

BR = ' · «Why We Fight: The Battle of Russia» (1943)'
B45 = ' · Berlín, julio de 1945 (Ejército de EE. UU.)'
WE = ' · «The War Ends in Europe» (1945)'
HITLER = who('Adolf Hitler', 'Führer de Alemania')
TG = ' · «The True Glory» (1945)'
SC = ' (US Army Signal Corps)'
BA = ' (Bundesarchiv)'
MCA = who('Anthony McAuliffe', 'General de la 101.ª Aerotransportada')
PATTON = who('George S. Patton', 'General del Tercer Ejército')
PEIPER = who('Joachim Peiper', 'Coronel de las SS')

M = {
 0: ([L(C+'g_nieve_patrulla.mp4', cap='Soldados estadounidenses en la nieve de las Ardenas'+TG), L(I+'bastogne.jpg', 'una ciudad belga', cap='Bastogne, 1944'+SC), L(C+'g_caras.mp4', 'una sola palabra', cap='Soldados estadounidenses'+TG)], {'shade': True}),
 1: ([L(C+'g_columna_nieve.mp4', cap='Las Ardenas, invierno de 1944'+TG), L(C+'g_carros.mp4', 'la mayor batalla', cap='Carros de combate estadounidenses'+TG)], {'shade': True}),
 2: ([L(C+'g_mapa2.mp4', cap='El avance aliado, otoño de 1944'+TG), L(C+'g_convoy.mp4', 'muchos generales', cap='Convoyes aliados'+TG)], {'shade': True}),
 3: ([L(I+'mapa.jpg', cap='El plan alemán: de las Ardenas a Amberes (US Army Center of Military History)'), L(C+'g_mapa.mp4', 'el puerto de amberes', cap='Mapa de la ofensiva'+TG)], {'shade': True}),
 4: ([L(P+'hitler.jpg', fy=0.15, who=who('Adolf Hitler', 'Führer de Alemania')), L(I+'mapa.jpg', 'una paz por separado', zoom=1.3, fx=0.4)], {'side': 'right'}),
 5: ([L(I+'rundstedt.jpg', cap='Los generales Model, Rundstedt y Krebs ante un mapa, noviembre de 1944'+BA)], {'shade': True}),
 6: ([L(I+'soldados_alemanes.jpg', cap='Soldados alemanes muy jóvenes en la ofensiva de las Ardenas'+BA), L(I+'ardenas2.jpg', 'veteranos', cap='Mandos alemanes en las Ardenas, diciembre de 1944'+BA)], {'shade': True}),
 7: ([L(I+'bosque.jpg', cap='Soldados alemanes en un bosque nevado, diciembre de 1944'+BA), L(I+'ardenas4.jpg', 'en los bosques', cap='Avance alemán por el bosque'+BA)], {'shade': True}),
 8: ([L(C+'g_soldados.mp4', cap='Soldados estadounidenses'+TG), L(C+'g_camion.mp4', 'muy pocos hombres', cap='Un sector tranquilo'+TG)], {'shade': True}),
 9: ([L(C+'g_mapa_reunion.mp4', cap='Mandos aliados ante el mapa'+TG), L(C+'g_bosque.mp4', 'niebla, nubes bajas', cap='Niebla en las Ardenas'+TG)], {'shade': True}),
 10: ([L(C+'g_humo.mp4', cap='Artillería en las Ardenas'+TG), L(I+'bosque2.jpg', 'entre la niebla', cap='Infantería alemana en el bosque, diciembre de 1944'+BA)], {'shade': True}),
 11: ([L(I+'prisioneros.jpg', cap='Soldados estadounidenses capturados en las Ardenas'+BA), L(C+'g_tanque.mp4', 'la 106', cap='Un carro de combate entre los árboles'+TG)], {'shade': True}),
 12: ([L(C+'g_tirador.mp4', cap='Defensa en la nieve'+TG), L(C+'g_trinchera.mp4', 'cocineros, conductores', cap='Soldados estadounidenses'+TG), L(C+'g_soldado_cara.mp4', 'cada hora contaba')], {'shade': True}),
 13: ([L(I+'eisenhower.jpg', fy=0.2, who=who('Dwight D. Eisenhower', 'Comandante supremo aliado')), L(C+'g_convoy.mp4', 'en camiones abiertos', clipStart=1)], {'side': 'right'}),
 14: ([L(I+'saint_vith.jpg', cap='Saint-Vith desde el aire, 1945'+SC), L(C+'g_artilleria.mp4', 'en solo cuatro dias', cap='Artillería estadounidense'+TG)], {'shade': True}),
 15: ([L(I+'skorzeny.jpg', fy=0.2, who=who('Otto Skorzeny', 'Oficial de las SS'), cap='Skorzeny después de la guerra (Nationaal Archief)')], {'side': 'right'}),
 16: ([L(C+'g_calle.mp4', cap='Controles en las carreteras'+TG), L(C+'g_sargento.mp4', 'hasta generales', cap='Un sargento estadounidense'+TG)], {'shade': True}),
 17: ([L(C+'g_nieve_avance.mp4', cap='Las Ardenas nevadas'+TG), L(I+'peiper.jpg', 'joachim peiper', fx=0.45, who=PEIPER, cap='Peiper (de pie) ante el tribunal estadounidense, 1946'+SC)], {'shade': True}),
 18: ([L(C+'g_bosque2.mp4', cap='El bosque de las Ardenas'+TG), L(I+'ardenas4.jpg', 'civiles belgas', zoom=1.2)], {'shade': True}),
 19: ([L(I+'prisioneros2.jpg', cap='Soldados estadounidenses negros capturados en las Ardenas, 1944 (foto alemana, Bundesarchiv)'), L(I+'wereth.jpg', 'un monumento', cap='El monumento de Wereth'+' (Ejército de EE. UU.)')], {'shade': True}),
 20: ([L(I+'peiper.jpg', fx=0.45, zoom=1.3, who=PEIPER)], {'shade': True}),
 21: ([L(I+'mapa_bastogne.jpg', cap='Bastogne, cruce de carreteras, diciembre de 1944 (US Army)'), L(I+'bastogne.jpg', 'siete carreteras', zoom=1.2)], {'shade': True}),
 22: ([L(I+'bastogne2.jpg', cap='Tropas estadounidenses en Bastogne, 19 de diciembre de 1944'+SC), L(C+'g_columna_nieve.mp4', 'completamente rodeada', clipStart=1)], {'shade': True}),
 23: ([L(C+'g_trinchera.mp4', clipStart=1), L(I+'heridos.jpg', 'los heridos', cap='Heridos en un puesto de socorro improvisado en Bastogne'+SC)], {'shade': True}),
 24: ([L(C+'g_nieve_patrulla.mp4', clipStart=2), L(C+'g_soldado2.mp4', 'compartieron sus sotanos', cap='Soldados estadounidenses'+TG)], {'shade': True}),
 25: ([L(I+'navidad.jpg', cap='Paracaidistas de la 101.ª en Bastogne, Navidad de 1944'+SC), L(C+'g_ruinas.mp4', 'en dos horas', cap='Calles en ruinas'+TG)], {'shade': True}),
 26: ([L(I+'mcauliffe.jpg', fy=0.2, who=MCA)], {'side': 'right'}),
 27: ([L(I+'mcauliffe.jpg', fy=0.3, zoom=1.2), L(C+'g_caras.mp4', 'una de las respuestas', clipStart=4)], {'side': 'right'}),
 28: ([L(I+'heridos.jpg', zoom=1.2), L(I+'navidad.jpg', 'en nochebuena', zoom=1.3)], {'shade': True}),
 29: ([L(I+'mcauliffe.jpg', fy=0.2, who=MCA)], {'side': 'right'}),
 30: ([L(C+'g_eisenhower.mp4', cap='Eisenhower'+TG), L(I+'patton.jpg', 'george patton', fy=0.2, who=PATTON)], {'side': 'right'}),
 31: ([L(C+'g_carros.mp4', clipStart=4), L(C+'g_convoy.mp4', 'carreteras heladas', clipStart=2)], {'shade': True}),
 32: ([L(C+'g_aviones.mp4', cap='Aviones aliados sobre las Ardenas'+TG), L(I+'paracaidas.jpg', 'paracaidas con municion', cap='Suministros lanzados en paracaídas sobre Bastogne'+SC), L(C+'g_aviones2.mp4', 'otros atacaron')], {'shade': True}),
 33: ([L(C+'g_ciudad.mp4', cap='Carros estadounidenses en una ciudad'+TG), L(I+'navidad.jpg', 'un apodo', zoom=1.2, fy=0.6)], {'shade': True}),
 34: ([L(I+'shermans.jpg', cap='Carros de combate en la nieve'+BA), L(C+'g_tanque.mp4', 'la gasolina', clipStart=2)], {'shade': True}),
 35: ([L(I+'vonnegut.jpg', fy=0.2, who=who('Kurt Vonnegut', 'Soldado de la 106.ª División'))], {'side': 'right'}),
 36: ([L(I+'tiger.jpg', cap='Un carro Tiger II abandonado, hoy en La Gleize (foto actual)')], {'shade': True}),
 37: ([L(I+'shermans.jpg', zoom=1.2), L(C+'g_carros.mp4', 'ya no habia forma', clipStart=6)], {'shade': True}),
 38: ([L(C+'g_aviones2.mp4', clipStart=2), L(C+'g_humo.mp4', 'unos 300 aviones', clipStart=4)], {'shade': True}),
 39: ([L(C+'g_mapa.mp4', clipStart=4), L(I+'mapa.jpg', 'por los dos lados', zoom=1.2)], {'shade': True}),
 40: ([L(C+'g_mapa2.mp4', clipStart=4), L(C+'g_soldados.mp4', 'el 8 de enero', clipStart=4)], {'shade': True}),
 41: ([L(I+'montgomery.jpg', fy=0.2, who=who('Bernard Montgomery', 'Mariscal británico')), L(P+'churchill.jpg', 'churchill', fy=0.2, who=who('Winston Churchill', 'Primer ministro británico'))], {'side': 'right'}),
 42: ([L(C+'g_soldados.mp4', clipStart=6), L(C+'g_caras.mp4', 'la mayor batalla', clipStart=8)], {'shade': True}),
 43: ([L(I+'prisioneros_alemanes.jpg', cap='Prisioneros alemanes cerca de Bastogne'+BA), L(I+'cementerio.jpg', 'miles de civiles', cap='Cementerio estadounidense de Luxemburgo (ABMC)')], {'shade': True}),
 44: ([L(C+'g_mapa2.mp4', clipStart=8), L(C+'g_columna_nieve.mp4', 'a unos 70 kilometros', clipStart=2)], {'shade': True}),
 45: ([L(I+'mardasson.jpg', cap='El Mardasson, Bastogne (foto actual)')], {'shade': True}),
 46: ([L(I+'cementerio.jpg', zoom=1.2), L(I+'patton.jpg', 'el propio patton', fy=0.2, who=PATTON)], {'side': 'right'}),
 47: ([L(C+'g_nieve_avance.mp4', clipStart=2), L(I+'bosque2.jpg', 'a sus hijos', zoom=1.2)], {'shade': True}),
 48: ([L(I+'mcauliffe.jpg', zoom=1.2, fy=0.3)], {'shade': True}),
 49: ([L(C+'g_bosque2.mp4', clipStart=4)], {'shade': True}),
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
