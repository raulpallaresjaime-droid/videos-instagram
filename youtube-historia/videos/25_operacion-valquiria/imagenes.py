# Imágenes y clips del capítulo 25 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «Why We Fight» (1942-1945), vuelos sobre Berlín (1945) y «The War Ends in Europe». No existen filmaciones libres del atentado: las fotos del Bundesarchiv cuentan el 20 de julio.
# Nada de ejecuciones ni de los ahorcados de Plötzensee.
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
WWF = ' · «Why We Fight» (1942-1945)'
B45 = ' · Berlín, 1945 (Ejército de EE. UU.)'
BA = ' (Bundesarchiv)'
STAUF = who('Claus von Stauffenberg', 'Coronel · autor del atentado')
TRES = who('Henning von Tresckow', 'General · cerebro de la conspiración')
HITLER = who('Adolf Hitler', 'Führer de Alemania')

M = {
 0: ([L(I+'ruinas_barracon.jpg', cap='El barracón tras la explosión, 20 de julio de 1944'+BA), L(I+'stauffenberg.jpg', 'y sobrevive', cap='Stauffenberg (izquierda) junto a Hitler en la Guarida del Lobo, 15 de julio de 1944'+BA)], {'shade': True}),
 1: ([L(C+'c_color1.mp4', cap='Berlín en ruinas, 1945'), L(I+'stauffenberg_joven.jpg', 'quienes lo planearon', cap='Stauffenberg de joven oficial, 1926'+BA)], {'shade': True}),
 2: ([L(C+'d_oficiales.mp4', cap='Alemania en guerra'+WWF), L(C+'c_generales.mp4', 'dentro del propio ejercito', cap='Generales alemanes'+WWF), L(C+'b_tierra_quemada.mp4', 'los crimenes en el este', cap='Aldeas incendiadas en el frente del este'+WWF)], {'shade': True}),
 3: ([L(I+'beck.jpg', fy=0.2, who=who('Ludwig Beck', 'General · jefe de la conspiración')), L(C+'d_edificio.mp4', 'carl goerdeler', cap='Berlín'+WWF)], {'side': 'right'}),
 4: ([L(I+'elser_cara.jpg', fy=0.3, who=who('Georg Elser', 'Carpintero · atentado de 1939')), L(I+'elser.jpg', 'escondio una bomba', cap='La cervecería de Múnich tras la bomba de Elser, noviembre de 1939'+BA), L(C+'hitler_discurso.mp4', 'trece minutos antes', cap='Hitler en un discurso'+WWF)], {'side': 'right'}),
 5: ([L(I+'tresckow.jpg', fy=0.2, who=TRES), L(C+'stuka_vuelo.mp4', 'el detonador fallo', cap='Un aeródromo alemán'+WWF)], {'side': 'right'}),
 6: ([L(C+'hitler_francia.mp4', cap='Hitler con sus generales'+WWF), L(C+'d_mesa.mp4', 'hitler recorrio', cap='Hitler en un acto oficial'+WWF)], {'shade': True}),
 7: ([L(C+'d_generales_mapa.mp4', cap='Hitler y sus generales ante el mapa'+WWF), L(C+'c_paulus.mp4', 'llegar hasta el', cap='Generales alemanes'+WWF)], {'shade': True}),
 8: ([L(I+'stauffenberg_joven.jpg', fy=0.2, who=STAUF), L(I+'stauffenberg.jpg', 'al principio', fx=0.2, zoom=1.6, fy=0.4)], {'side': 'right'}),
 9: ([L(C+'prisioneros_columna.mp4', cap='Prisioneros de guerra'+WWF), L(C+'b_tierra_quemada.mp4', 'el asesinato de judios', clipStart=4), L(C+'stalingrado_soldados.mp4', 'tenia que desaparecer', cap='El frente del este'+WWF)], {'shade': True}),
 10: ([L(C+'tropas_blanco.mp4', cap='Vehículos en el frente'+WWF), L(I+'stauffenberg_joven.jpg', 'mas decidido que nunca', fy=0.3, zoom=1.3)], {'shade': True}),
 11: ([L(I+'bendlerblock.jpg', cap='El Bendlerblock, sede del Ejército de Reserva, julio de 1944'+BA), L(C+'n_escritorio.mp4', 'acceso a las reuniones', cap='Despachos del mando alemán'+WWF)], {'shade': True}),
 12: ([L(C+'d_generales_mapa.mp4', clipStart=4), L(C+'c_generales.mp4', 'operacion valquiria', clipStart=3)], {'shade': True}),
 13: ([L(C+'columna_nieve.mp4', cap='Civiles y trabajadores forzados'+WWF), L(C+'n_escritorio.mp4', 'lo reescribieron', clipStart=4)], {'shade': True}),
 14: ([L(C+'w_goebbels.mp4', cap='El Ministerio de Propaganda'+WWF), L(C+'civiles_escuchan.mp4', 'las emisoras de radio', cap='Alemanes escuchando la radio'+WWF), L(C+'c_color2.mp4', 'pediria la paz', cap='Berlín, 1945')], {'shade': True}),
 15: ([L(I+'moltke.jpg', fy=0.3, who=who('Helmuth James von Moltke', 'Círculo de Kreisau'), cap='Moltke ante el Tribunal del Pueblo, enero de 1945'+BA)], {'shade': True}),
 16: ([L(I+'tresckow.jpg', fy=0.2, who=TRES)], {'side': 'right'}),
 17: ([L(I+'stauffenberg.jpg', cap='15 de julio de 1944: Stauffenberg (izquierda) en la Guarida del Lobo'+BA), L(C+'hitler_francia.mp4', 'no la activo', clipStart=4)], {'shade': True}),
 18: ([L(C+'formacion_nubes.mp4', cap='Un vuelo militar'+WWF), L(I+'wolfsschanze_hoy.jpg', 'un recinto de bunkeres', cap='Búnkeres de la Guarida del Lobo (ruinas actuales)')], {'shade': True}),
 19: ([L(I+'plano.jpg', cap='Plano del barracón de la reunión, 20 de julio de 1944 (Memnon335bc, CC BY-SA 3.0)'), L(C+'d_mesa.mp4', 'decisivo', clipStart=2)], {'shade': True}),
 20: ([L(I+'stauffenberg_joven.jpg', fy=0.2, who=STAUF), L(C+'n_escritorio.mp4', 'lo interrumpio', clipStart=6)], {'side': 'right'}),
 21: ([L(C+'d_generales_mapa.mp4', cap='Reunión militar alrededor de una mesa'+WWF), L(I+'plano.jpg', 'dejo el maletin', zoom=1.4, fx=0.7, fy=0.3)], {'shade': True}),
 22: ([L(I+'plano.jpg', zoom=1.8, fx=0.75, fy=0.25), L(I+'atentado1.jpg', 'la madera quedo', cap='El interior del barracón tras la explosión'+BA)], {'shade': True}),
 23: ([L(I+'ruinas_barracon.jpg', cap='El barracón tras la explosión'+BA), L(I+'atentado3.jpg', 'hechos jirones', cap='Los pantalones de Hitler tras la explosión'+BA)], {'shade': True}),
 24: ([L(C+'formacion_nubes.mp4', clipStart=4), L(C+'stuka_vuelo.mp4', 'volo hacia berlin'), L(C+'d_edificio.mp4', 'durante el vuelo', clipStart=1)], {'shade': True}),
 25: ([L(I+'olbricht.jpg', fy=0.2, who=who('Friedrich Olbricht', 'General · conspirador')), L(C+'d_edificio.mp4', 'durante horas', clipStart=3)], {'side': 'right'}),
 26: ([L(I+'bendlerblock.jpg', zoom=1.15), L(C+'civiles_escuchan.mp4', 'las emisoras de radio', clipStart=4)], {'shade': True}),
 27: ([L(I+'fromm.jpg', fy=0.2, who=who('Friedrich Fromm', 'Jefe del Ejército de Reserva'))], {'side': 'right'}),
 28: ([L(I+'radio.jpg', fx=0.25, zoom=1.4, who=who('Otto Ernst Remer', 'Comandante del batallón de guardia'), cap='Remer entrevistado por la radio tras el 20 de julio'+BA), L(C+'w_goebbels.mp4', 'detener a goebbels', clipStart=3)], {'shade': True}),
 29: ([L(C+'civiles_escuchan.mp4', clipStart=2), L(C+'d_oficiales.mp4', 'la radio anuncio', clipStart=4)], {'shade': True}),
 30: ([L(C+'paris_arco.mp4', cap='París ocupado'+WWF), L(C+'d_oficiales.mp4', 'cuando se supo', clipStart=2)], {'shade': True}),
 31: ([L(I+'mussolini.jpg', cap='Hitler enseña a Mussolini el barracón destrozado, 20 de julio de 1944'+BA), L(I+'atentado2.jpg', 'la providencia', cap='Hitler visita a un oficial herido en el atentado'+BA)], {'shade': True}),
 32: ([L(I+'bendlerblock.jpg', fy=0.6, zoom=1.3), L(C+'k_generales.mp4', 'borrar las pruebas', cap='Oficiales alemanes'+WWF)], {'shade': True}),
 33: ([L(I+'beck.jpg', fy=0.2, who=who('Ludwig Beck', '64 años')), L(I+'haeften.jpg', 'werner von haeften', fy=0.2, who=who('Werner von Haeften', 'Ayudante de Stauffenberg'))], {'side': 'right'}),
 34: ([L(I+'memorial2.jpg', cap='Placa en el patio del Bendlerblock, donde fueron fusilados (foto actual)')], {'shade': True}),
 35: ([L(C+'civiles_escuchan.mp4', clipStart=5), L(C+'hitler_discurso.mp4', 'una camarilla', clipStart=3)], {'shade': True}),
 36: ([L(I+'tresckow.jpg', fy=0.2, who=TRES), L(C+'prisioneros_columna.mp4', 'miles de personas', clipStart=4)], {'side': 'right'}),
 37: ([L(I+'vgh_sala.jpg', cap='El Tribunal del Pueblo durante los juicios del 20 de julio, 1944'+BA), L(I+'hoepner.jpg', 'para humillarlos', cap='El general Erich Hoepner ante el tribunal, agosto de 1944'+BA)], {'shade': True}),
 38: ([L(I+'yorck.jpg', cap='Peter Yorck von Wartenburg ante el Tribunal del Pueblo, 1944'+BA), L(I+'hassell.jpg', 'freisler no le dejo', cap='El diplomático Ulrich von Hassell ante el tribunal, 1944'+BA)], {'shade': True}),
 39: ([L(I+'plotzensee.jpg', cap='La prisión de Plötzensee, Berlín'+BA)], {'shade': True}),
 40: ([L(C+'columna_nieve.mp4', clipStart=4), L(I+'stauffenberg_joven.jpg', 'nina', zoom=1.2)], {'shade': True}),
 41: ([L(C+'w_celebracion.mp4', cap='El fin de la guerra, mayo de 1945 («The War Ends in Europe»)'), L(C+'s_escombros.mp4', 'berthold', cap='Alemania tras la guerra'+B45)], {'shade': True}),
 42: ([L(I+'rommel.jpg', fy=0.2, who=who('Erwin Rommel', 'Mariscal de campo'))], {'side': 'right'}),
 43: ([L(I+'fromm.jpg', fy=0.2, who=who('Friedrich Fromm', 'Fusilado en marzo de 1945')), L(C+'c_color2.mp4', 'freisler murio', clipStart=4)], {'side': 'right'}),
 44: ([L(I+'plano.jpg', zoom=1.2), L(I+'atentado1.jpg', 'el maletin movido', zoom=1.2), L(C+'d_edificio.mp4', 'horas de dudas', clipStart=5)], {'shade': True}),
 45: ([L(C+'c_color1.mp4', clipStart=5), L(C+'s_escombros.mp4', 'los campos siguieron', clipStart=5)], {'shade': True}),
 46: ([L(I+'radio.jpg', fx=0.25, zoom=1.4), L(C+'w_celebracion.mp4', 'en 1952', clipStart=4)], {'shade': True}),
 47: ([L(C+'s_escombros.mp4', clipStart=2, cap='La Alemania de posguerra'+B45)], {'shade': True}),
 48: ([L(I+'memorial.jpg', cap='El Memorial de la Resistencia Alemana en el Bendlerblock (foto actual)'), L(I+'memorial2.jpg', 'cada 20 de julio', cap='Placa en memoria de los fusilados, Bendlerblock (foto actual)')], {'shade': True}),
 49: ([L(I+'wolfsschanze_hoy.jpg', cap='Ruinas de la Guarida del Lobo, Polonia (foto actual)'), L(I+'placa.jpg', 'solo queda una placa', cap='La placa en el lugar del barracón del atentado (foto actual)')], {'shade': True}),
 50: ([L(I+'yorck.jpg', zoom=1.2), L(I+'hoepner.jpg', 'arriesgaron su vida', zoom=1.1)], {'shade': True}),
 51: ([L(I+'atentado3.jpg', zoom=1.2), L(I+'stauffenberg_joven.jpg', 'dijeron basta', fy=0.3)], {'shade': True}),
 52: ([L(I+'memorial.jpg', zoom=1.1)], {'shade': True}),
 53: ([L(C+'c_color2.mp4', clipStart=2)], {'shade': True}),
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
