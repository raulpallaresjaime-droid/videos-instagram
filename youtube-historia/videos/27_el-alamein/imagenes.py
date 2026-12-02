# Imágenes y clips del capítulo 27 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «Desert Victory» (1943, Ministerio de Información británico; Crown copyright expirado, dominio público). Incluye imágenes alemanas capturadas.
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
DV = ' · «Desert Victory» (1943)'
IWM = ' (Imperial War Museums)'
BA = ' (Bundesarchiv)'
ROMMEL = who('Erwin Rommel', 'El Zorro del Desierto')
MONTY = who('Bernard Montgomery', 'Jefe del Octavo Ejército')

M = {
 0: ([L(C+'d_barrage.mp4', cap='El bombardeo de la noche del 23 de octubre'+DV), L(I+'artilleria.jpg', 'casi novecientos', cap='El bombardeo de El Alamein, 23 de octubre de 1942'+IWM), L(C+'d_barrage2.mp4', 'el cielo se ilumina')], {'shade': True}),
 1: ([L(C+'d_desierto2.mp4', cap='El desierto egipcio'+DV), L(I+'rommel_campo.jpg', 'el zorro del desierto', cap='Rommel en El Alamein, junio de 1942'+BA), L(I+'montgomery.jpg', 'y montgomery', cap='Montgomery junto a su carro Grant, 1942'+IWM)], {'shade': True}),
 2: ([L(C+'d_mapa_africa.mp4', cap='El norte de África'+DV), L(C+'d_mapa.mp4', 'en 1940', cap='Libia y Egipto'+DV)], {'shade': True}),
 3: ([L(C+'d_mapa2.mp4', cap='El frente de Egipto'+DV), L(C+'d_ciudad.mp4', 'el petroleo', cap='Puertos del norte de África'+DV)], {'shade': True}),
 4: ([L(I+'prisioneros_italianos.jpg', cap='Prisioneros italianos de la Operación Compass, 1941'+IWM), L(C+'d_multitud.mp4', 'erwin rommel', cap='Prisioneros'+DV)], {'shade': True}),
 5: ([L(I+'rommel.jpg', fy=0.2, who=ROMMEL), L(C+'d_rommel_aleman.mp4', 'el afrika korps', cap='El Afrika Korps (película alemana capturada)'+DV)], {'side': 'right'}),
 6: ([L(I+'tobruk.jpg', cap='Soldados australianos de Tobruk, 1942 (dominio público)'), L(C+'d_stukas.mp4', 'bajo las bombas', cap='Bombarderos en picado'+DV)], {'shade': True}),
 7: ([L(C+'d_desierto.mp4', cap='El desierto occidental'+DV), L(C+'d_polvo.mp4', 'las tormentas de arena', cap='Polvo y arena'+DV), L(C+'d_soldados.mp4', 'sin poder lavarse', cap='Soldados en el desierto'+DV)], {'shade': True}),
 8: ([L(C+'d_tropas.mp4', cap='Soldados en el desierto'+DV), L(C+'d_reunion.mp4', 'los soldados britanicos', cap='Soldados británicos'+DV)], {'shade': True}),
 9: ([L(C+'d_multitud.mp4', clipStart=3), L(C+'d_desierto2.mp4', 'en libia', clipStart=4)], {'shade': True}),
 10: ([L(C+'d_camion.mp4', cap='Convoyes de suministros'+DV), L(C+'d_columna.mp4', 'cientos de kilometros', cap='Columnas en la carretera de la costa'+DV)], {'shade': True}),
 11: ([L(C+'d_tanque_destruido.mp4', cap='Vehículos destruidos'+DV), L(I+'rommel_campo.jpg', 'mariscal de campo', zoom=1.2, fy=0.4)], {'shade': True}),
 12: ([L(C+'d_columna2.mp4', cap='La retirada británica hacia Egipto'+DV), L(C+'d_mapa2.mp4', 'el alamein', clipStart=4)], {'shade': True}),
 13: ([L(C+'d_mapa.mp4', clipStart=4), L(C+'d_desierto.mp4', 'la depresion de qattara', clipStart=4)], {'shade': True}),
 14: ([L(I+'auchinleck.jpg', fy=0.2, who=who('Claude Auchinleck', 'General británico')), L(C+'d_bombarderos.mp4', 'su avion fue derribado', cap='Aviones en el desierto'+DV)], {'side': 'right'}),
 15: ([L(I+'montgomery.jpg', fy=0.3, who=MONTY)], {'side': 'right'}),
 16: ([L(C+'d_montgomery.mp4', cap='Mandos británicos'+DV), L(C+'d_reunion.mp4', 'nos quedaremos aqui muertos', clipStart=3), L(C+'d_preparativos.mp4', 'todo lo que necesitaba', cap='Preparativos'+DV)], {'shade': True}),
 17: ([L(C+'d_generales.mp4', cap='Rommel y sus oficiales (película alemana capturada)'+DV), L(C+'d_carros.mp4', 'rommel tuvo que retirarse', cap='Carros británicos'+DV)], {'shade': True}),
 18: ([L(C+'d_explosion.mp4', cap='Un barco atacado en el Mediterráneo'+DV), L(C+'d_aviones.mp4', 'muchos desde la isla de malta', cap='Aviones en el desierto'+DV)], {'shade': True}),
 19: ([L(I+'malta.jpg', cap='La Valeta (Malta) tras los bombardeos, mayo de 1942'+IWM)], {'shade': True}),
 20: ([L(C+'d_sherman.mp4', cap='Carros de combate británicos'+DV), L(C+'d_artilleria_prep.mp4', 'rommel tenia algo mas', cap='Artillería británica'+DV)], {'shade': True}),
 21: ([L(I+'engano.jpg', cap='Armazón de un carro falso sobre un jeep, 1942'+IWM), L(C+'d_camion.mp4', 'una tuberia', clipStart=4)], {'shade': True}),
 22: ([L(I+'engano.jpg', zoom=1.3), L(C+'d_preparativos.mp4', 'ni donde ni cuando', clipStart=4)], {'shade': True}),
 23: ([L(C+'d_infanteria.mp4', cap='Preparativos del ataque'+DV), L(I+'panzer_destruido.jpg', 'pasillos estrechos', cap='Un carro alemán destruido cerca de El Alamein, 1942 (dominio público)')], {'shade': True}),
 24: ([L(I+'rommel.jpg', fy=0.2, zoom=1.2), L(I+'stumme.jpg', 'georg stumme', fy=0.2, who=who('Georg Stumme', 'General alemán'))], {'side': 'right'}),
 25: ([L(C+'d_noche.mp4', cap='La noche del ataque'+DV), L(C+'d_blindado.mp4', 'los zapadores', cap='Avance nocturno'+DV), L(I+'infanteria.jpg', 'detras debian pasar', cap='Infantería británica en El Alamein, 1942'+IWM)], {'shade': True}),
 26: ([L(I+'stumme.jpg', fy=0.2, who=who('Georg Stumme', 'Muere el 24 de octubre')), L(C+'d_generales.mp4', 'volvio a toda prisa', clipStart=4)], {'side': 'right'}),
 27: ([L(C+'d_humo.mp4', cap='Combates en El Alamein'+DV), L(C+'d_tanque_arde.mp4', 'enormes perdidas', cap='Un carro en llamas'+DV), L(C+'d_carrera.mp4', 'nunca dejo de atacar', cap='Infantería al ataque'+DV)], {'shade': True}),
 28: ([L(C+'d_ametralladora.mp4', cap='Combates en el desierto'+DV), L(C+'d_artilleria_prep.mp4', 'ataque tras ataque', clipStart=4)], {'shade': True}),
 29: ([L(C+'d_bombas.mp4', cap='Bombarderos aliados'+DV), L(C+'d_avion.mp4', 'sin descanso', cap='Ataques aéreos'+DV), L(C+'d_avion2.mp4', 'sin poder moverse')], {'shade': True}),
 30: ([L(C+'d_tropas.mp4', clipStart=4), L(C+'d_grupo.mp4', 'franceses libres', cap='Soldados aliados'+DV)], {'shade': True}),
 31: ([L(C+'d_multitud.mp4', clipStart=6), L(C+'d_polvo.mp4', 'reconocieron su valor', clipStart=4)], {'shade': True}),
 32: ([L(C+'d_tanques.mp4', cap='Carros británicos en la ofensiva final'+DV), L(C+'d_tanque_carga.mp4', 'casi nada de gasolina', cap='El ataque final'+DV)], {'shade': True}),
 33: ([L(C+'d_tanque_arde.mp4', clipStart=4), L(C+'d_sherman.mp4', 'abrio el camino', clipStart=4)], {'shade': True}),
 34: ([L(I+'rommel.jpg', fy=0.2, who=ROMMEL), L(C+'d_generales.mp4', 'por su cuenta', clipStart=6)], {'side': 'right'}),
 35: ([L(C+'d_humo2.mp4', cap='Combates en la retirada'+DV), L(C+'d_carro_destruido.mp4', 'seguian combatiendo', cap='Vehículos destruidos'+DV)], {'shade': True}),
 36: ([L(C+'d_oficial.mp4', cap='Fin de la batalla'+DV), L(I+'prisioneros_italianos.jpg', 'unos 30.000', zoom=1.2)], {'shade': True}),
 37: ([L(C+'d_mapa_millas.mp4', cap='La persecución hacia el oeste'+DV), L(C+'d_columna2.mp4', 'con prudencia', clipStart=4)], {'shade': True}),
 38: ([L(C+'d_aviones.mp4', clipStart=4), L(C+'d_ciudad.mp4', 'atrapado entre dos ejercitos', clipStart=4)], {'shade': True}),
 39: ([L(P+'churchill.jpg', fy=0.2, who=who('Winston Churchill', 'Primer ministro británico'))], {'side': 'right'}),
 40: ([L(C+'d_bandera.mp4', cap='La bandera británica'+DV)], {'shade': True}),
 41: ([L(C+'d_desfile.mp4', cap='Desfile aliado en Trípoli, 1943'+DV), L(C+'d_churchill.mp4', 'sicilia e italia', cap='Tropas británicas'+DV)], {'shade': True}),
 42: ([L(I+'montgomery.jpg', fy=0.3, who=who('Bernard Montgomery', '«Monty»'))], {'side': 'right'}),
 43: ([L(C+'d_generales.mp4', clipStart=2), L(I+'rommel.jpg', 'operacion valquiria', fy=0.2)], {'shade': True}),
 44: ([L(I+'rommel.jpg', fy=0.2, zoom=1.2, who=ROMMEL)], {'side': 'right'}),
 45: ([L(C+'d_rommel_aleman.mp4', clipStart=4), L(C+'d_infanteria.mp4', 'el oscar', clipStart=4)], {'shade': True}),
 46: ([L(I+'cementerio_1942.jpg', cap='Tumbas en El Alamein, hacia 1942 (dominio público)'), L(I+'cementerio.jpg', 'millones de minas', cap='Cementerio de la Commonwealth en El Alamein (foto actual)')], {'shade': True}),
 47: ([L(C+'d_desierto2.mp4', clipStart=6)], {'shade': True}),
 48: ([L(I+'artilleria.jpg', zoom=1.2)], {'shade': True}),
 49: ([L(C+'d_columna.mp4', clipStart=4)], {'shade': True}),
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
