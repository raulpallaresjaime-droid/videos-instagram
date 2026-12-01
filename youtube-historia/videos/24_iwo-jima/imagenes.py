# Imágenes y clips del capítulo 24 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «To the Shores of Iwo Jima» (1945, Marina, Cuerpo de Marines y Guardacostas de EE. UU.), película en color de Bill Genaust (NARA) y «Birth of the B-29».
# Nada de cadáveres ni heridos en primer plano.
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
TS = ' · «To the Shores of Iwo Jima» (1945)'
GE = ' · película en color de Bill Genaust, 23 de febrero de 1945 (NARA)'
B29 = ' · «Birth of the B-29» (1945)'
USMC = ' (Cuerpo de Marines de EE. UU.)'
KURI = who('Tadamichi Kuribayashi', 'General japonés, jefe de la defensa')
HAYES = who('Ira Hayes', 'Marine pima, uno de los seis de la foto')

M = {
 0: ([L(C+'genaust.mp4', cap='La segunda bandera en el Suribachi'+GE), L(C+'i_ladera.mp4', 'esa foto', cap='Marines en Iwo Jima'+TS), L(C+'r2_bandera.mp4', 'tres de esos seis', cap='La bandera en el Suribachi'+TS)], {'shade': True}),
 1: ([L(C+'i_isla.mp4', cap='Iwo Jima desde el mar'+TS), L(C+'r2_avance.mp4', 'decenas de miles', cap='Marines avanzando'+TS)], {'shade': True}),
 2: ([L(C+'i_mapa.mp4', cap='El camino hacia Japón'+TS), L(I+'suribachi.jpg', 'roca volcanica', cap='Iwo Jima y el monte Suribachi, 1945'+USMC), L(C+'r2_campo.mp4', 'arena negra', cap='El terreno volcánico de Iwo Jima'+TS)], {'shade': True}),
 3: ([L(C+'b_vuelo.mp4', cap='Un bombardero B-29'+B29), L(C+'i_aviones.mp4', 'los japoneses avisaban', cap='Aviones sobre el Pacífico'+TS)], {'shade': True}),
 4: ([L(C+'b_aterriza.mp4', cap='Un B-29 aterriza'+B29), L(C+'r2_fuji.mp4', 'territorio de japon', cap='El monte Fuji desde un avión'+TS)], {'shade': True}),
 5: ([L(I+'kuribayashi.jpg', fy=0.2, who=KURI)], {'side': 'right'}),
 6: ([L(C+'i_isla.mp4', clipStart=4), L(C+'i_cuevas.mp4', 'nada de defender las playas', cap='Esquema de las defensas japonesas'+TS)], {'shade': True}),
 7: ([L(C+'i_costa.mp4', cap='La costa de Iwo Jima'+TS), L(I+'suribachi2.jpg', 'en 1944', cap='El monte Suribachi, febrero de 1945'+USMC)], {'shade': True}),
 8: ([L(C+'r2_humo2.mp4', cap='La isla bajo el fuego'+TS), L(I+'tunel.jpg', 'kilometros de tuneles', cap='Un túnel japonés en Iwo Jima'+USMC), L(C+'r2_ladera.mp4', 'una fortaleza invisible', cap='Marines ante las cuevas'+TS)], {'shade': True}),
 9: ([L(I+'tunel.jpg', zoom=1.2), L(I+'kuribayashi.jpg', 'kuribayashi escribia', fy=0.2, who=KURI)], {'side': 'right'}),
 10: ([L(C+'i_bombardeo.mp4', cap='Bombardeo de Iwo Jima'+TS), L(C+'i_canones.mp4', 'los canones de la flota', cap='Un acorazado dispara contra la isla'+TS), L(C+'i_flota.mp4', 'algunos mandos', cap='La flota frente a Iwo Jima'+TS)], {'shade': True}),
 11: ([L(C+'i_costa.mp4', clipStart=4), L(C+'i_cuevas.mp4', 'esperaban', clipStart=4)], {'shade': True}),
 12: ([L(C+'i_lanchas.mp4', cap='Las lanchas de desembarco'+TS), L(C+'i_marines.mp4', 'las primeras oleadas', cap='Marines camino de la playa'+TS), L(C+'i_playa.mp4', 'arena negra', cap='La playa, 19 de febrero de 1945'+TS)], {'shade': True}),
 13: ([L(I+'desembarco.jpg', cap='Desembarco en Iwo Jima, 19 de febrero de 1945 (Marina de EE. UU.)'), L(C+'i_avance.mp4', 'abrio fuego', cap='Marines bajo el fuego'+TS)], {'shade': True}),
 14: ([L(I+'playa.jpg', cap='Vehículos anfibios en la playa'+USMC), L(I+'playa2.jpg', 'no podian cavar', cap='Lanchas destrozadas en la playa'+USMC), L(C+'i_trinchera.mp4', 'unos 30.000', cap='Marines a cubierto'+TS)], {'shade': True}),
 15: ([L(I+'suribachi.jpg', cap='El monte Suribachi'+USMC), L(C+'i_prismaticos.mp4', 'desde su cima', cap='Observadores'+TS)], {'shade': True}),
 16: ([L(C+'i_ladera.mp4', cap='Marines subiendo una ladera'+TS), L(C+'i_lanzallamas.mp4', 'con lanzallamas', cap='Lanzallamas contra una posición japonesa'+TS), L(C+'i_corren.mp4', 'una patrulla', cap='Una patrulla de marines'+TS)], {'shade': True}),
 17: ([L(I+'bandera1.jpg', cap='La primera bandera en el Suribachi · foto de Louis Lowery'+USMC), L(C+'r2_desembarco.mp4', 'desde las playas', cap='Marines en la playa'+TS)], {'shade': True}),
 18: ([L(I+'bandera1b.jpg', cap='La primera bandera, 23 de febrero de 1945'+USMC), L(I+'bandera1.jpg', 'louis lowery', fy=0.3)], {'shade': True}),
 19: ([L(I+'forrestal.jpg', 'james forrestal', fy=0.2, who=who('James Forrestal', 'Secretario de Marina de EE. UU.')), L(I+'suribachi2.jpg', 'como recuerdo', zoom=1.15)], {'side': 'right'}),
 20: ([L(C+'n_playa.mp4', cap='La playa vista desde el Suribachi'+GE), L(I+'rosenthal.jpg', 'joe rosenthal', fy=0.2, who=who('Joe Rosenthal', 'Fotógrafo de Associated Press'))], {'side': 'right'}),
 21: ([L(C+'n_bandera.mp4', cap='La segunda bandera'+GE), L(C+'genaust.mp4', 'una sola foto', cap='El instante de la foto'+GE)], {'shade': True}),
 22: ([L(C+'genaust.mp4', clipStart=2), L(C+'n_cima.mp4', 'genaust murio', cap='La cima del Suribachi'+GE)], {'shade': True}),
 23: ([L(I+'portada.jpg', cap='La foto de Rosenthal en la prensa'), L(C+'n_bajada.mp4', 'en las portadas', cap='Marines en el Suribachi'+GE)], {'shade': True}),
 24: ([L(C+'n_vitores.mp4', cap='La foto «gung-ho»: marines posando bajo la bandera'+GE), L(C+'n_bajada.mp4', 'toda la vida', cap='Marines en el Suribachi'+GE)], {'shade': True}),
 25: ([L(P+'roosevelt.jpg', 'roosevelt', fy=0.2, who=who('Franklin D. Roosevelt', 'Presidente de EE. UU.')), L(I+'portada.jpg', 'bonos de guerra', zoom=1.2, cap='La foto de Joe Rosenthal (Associated Press, 1945)')], {'side': 'right'}),
 26: ([L(C+'r2_tanque.mp4', cap='Carros de combate en el norte de la isla'+TS), L(C+'r2_combate.mp4', 'las defensas mas fuertes', cap='Combates en el norte'+TS)], {'shade': True}),
 27: ([L(C+'r2_humo.mp4', cap='Combate en el norte de Iwo Jima'+TS), L(C+'r2_avance2.mp4', 'unos pocos metros', cap='Marines avanzando entre las rocas'+TS)], {'shade': True}),
 28: ([L(C+'r2_llamas.mp4', cap='Lanzallamas contra una cueva'+TS), L(C+'r2_llamas2.mp4', 'lanzallamas', cap='Lanzallamas'+TS), L(C+'r2_explosion.mp4', 'a sus espaldas', cap='Una explosión'+TS)], {'shade': True}),
 29: ([L(I+'radio.jpg', cap='Code talkers navajos del Cuerpo de Marines'+USMC), L(C+'r2_marines.mp4', 'nunca consiguieron', cap='Marines en Iwo Jima'+TS)], {'shade': True}),
 30: ([L(I+'radio.jpg', zoom=1.2, fy=0.3)], {'shade': True}),
 31: ([L(C+'r2_explosion.mp4'), L(C+'r2_ladera.mp4', 'el agua se racionaba', clipStart=2)], {'shade': True}),
 32: ([L(I+'b29.jpg', cap='El primer B-29 aterriza en Iwo Jima, 4 de marzo de 1945 (Fuerzas Aéreas de EE. UU.)'), L(C+'r2_aerodromo.mp4', 'el primero de muchos', cap='El aeródromo de Iwo Jima'+TS), L(I+'b29_2.jpg', 'mas de 2.000', cap='Un B-29 en Iwo Jima, 1945'+USMC)], {'shade': True}),
 33: ([L(C+'n_bandera.mp4', clipStart=3), L(I+'strank.jpg', 'michael strank', fy=0.2, who=who('Michael Strank', 'Sargento · murió el 1 de marzo')), L(I+'block.jpg', 'harlon block', fy=0.2, who=who('Harlon Block', 'Cabo · murió el 1 de marzo')), L(I+'sousley.jpg', 'franklin sousley', fy=0.2, who=who('Franklin Sousley', 'Murió el 21 de marzo, con 19 años'))], {'side': 'right'}),
 34: ([L(C+'r2_combate.mp4', clipStart=4), L(C+'i_lanzallamas.mp4', 'unos 300', clipStart=2), L(C+'r2_avance.mp4', 'el ultimo gran combate', clipStart=4)], {'shade': True}),
 35: ([L(I+'kuribayashi.jpg', fy=0.2, who=KURI), L(C+'r2_costa.mp4', 'solo unos 216', cap='La costa norte de Iwo Jima'+TS)], {'side': 'right'}),
 36: ([L(C+'r2_cementerio.mp4', cap='El cementerio de los marines en Iwo Jima'+TS), L(I+'cementerio.jpg', 'el combate mas sangriento', cap='Entrada del cementerio de la 3.ª División de Marines'+USMC)], {'shade': True}),
 37: ([L(P+'nimitz.jpg', fy=0.2, who=who('Chester Nimitz', 'Almirante de EE. UU.'))], {'side': 'right'}),
 38: ([L(I+'cementerio2.jpg', cap='Cementerio de los marines en Iwo Jima, 1945'+USMC), L(I+'suribachi2.jpg', 'anos despues', zoom=1.2)], {'shade': True}),
 39: ([L(C+'r2_b29.mp4', cap='Bombarderos rumbo a Japón'+TS), L(C+'b_vuelo2.mp4', 'la bomba atomica', cap='Un B-29'+B29)], {'shade': True}),
 40: ([L(I+'sello.jpg', cap='El sello de 1945 con la foto (Correos de EE. UU.)'), L(I+'hayes.jpg', 'ira hayes', fy=0.2, who=HAYES)], {'side': 'right'}),
 41: ([L(I+'hayes.jpg', fy=0.2, who=HAYES)], {'side': 'right'}),
 42: ([L(C+'n_cima.mp4'), L(I+'block.jpg', 'harlon block', fy=0.2, who=who('Harlon Block', 'Identificado en 1947'))], {'side': 'right'}),
 43: ([L(C+'r2_bandera.mp4', clipStart=5), L(I+'bandera1b.jpg', 'en 2019', zoom=1.2)], {'shade': True}),
 44: ([L(I+'portada.jpg', zoom=1.4, fy=0.6), L(I+'hayes.jpg', 'solo ira hayes', fy=0.2, who=HAYES)], {'side': 'right'}),
 45: ([L(I+'sello.jpg', cap='El sello de 1945'), L(I+'monumento.jpg', 'en 1954', cap='El monumento al Cuerpo de Marines, Arlington')], {'shade': True}),
 46: ([L(I+'monumento.jpg', zoom=1.2, fy=0.3), L(C+'r2_bandera.mp4', 'un instante de esperanza', clipStart=2)], {'shade': True}),
 47: ([L(C+'r2_costa.mp4'), L(I+'tunel.jpg', 'mas de 10.000', zoom=1.15)], {'shade': True}),
 48: ([L(C+'r2_grupo.mp4'), L(C+'i_trinchera.mp4', 'en enero de 1949', clipStart=2)], {'shade': True}),
 49: ([L(I+'hoy.jpg', cap='Iwo To (Iwo Jima) hoy'), L(I+'suribachi.jpg', 'desde 1985', zoom=1.2)], {'shade': True}),
 50: ([L(C+'r2_aerodromo.mp4', clipStart=2), L(I+'kuribayashi.jpg', 'las cartas de kuribayashi', fy=0.2, who=KURI)], {'side': 'right'}),
 51: ([L(C+'r2_bandera.mp4', clipStart=4), L(C+'r2_cementerio.mp4', 'tres hombres que no volvieron')], {'shade': True}),
 52: ([L(C+'genaust.mp4', clipStart=3)], {'shade': True}),
 53: ([L(C+'i_isla.mp4'), L(C+'r2_fuji.mp4', 'suscribete')], {'shade': True}),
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
