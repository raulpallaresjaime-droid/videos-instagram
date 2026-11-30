# Imágenes y clips del capítulo 18 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: noticiario «D-Day» (United News, Office of War Information, 1944), dominio público; recortados a 4:3.
# Nada explícito: ni cuerpos en la playa ni heridos graves.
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

UN = ' · United News, «D-Day» (1944)'
IKE = who('Dwight D. Eisenhower', 'Comandante supremo aliado')
ROMMEL = who('Erwin Rommel', 'Mariscal, defensa de la costa francesa')

M = {
 0: ([L(C+'u_mar.mp4', cap='Lanchas de desembarco hacia Normandía'+UN), L(I+'lanchas.jpg', 'delante, una playa', cap='Lanchas hacia Omaha, 6 de junio de 1944'), L(C+'u_playa.mp4', 'cuando baje la rampa', cap='El desembarco'+UN)], {'shade': True}),
 1: ([L(I+'omaha.jpg', cap='«En las fauces de la muerte», Omaha, 6 de junio de 1944'), L(C+'u_soldados.mp4', 'cada metro de arena', cap='Soldados en la playa'+UN)], {'shade': True}),
 2: ([L(C+'u_generales.mp4', cap='Mandos aliados ante el mapa'+UN)], {'shade': True}),
 3: ([L(C+'u_barcos.mp4', 'operacion overlord', cap='La flota aliada'+UN)], {'shade': True}),
 4: ([L(I+'eisenhower.jpg', 'dwight eisenhower', fy=0.3, who=IKE)], {'side': 'right'}),
 5: ([L(C+'u_muro.mp4', cap='El Muro del Atlántico (imágenes alemanas)'+UN), L(I+'muro.jpg', 'desde noruega', cap='Obstáculos antitanque del Muro del Atlántico, Paso de Calais'), L(C+'u_bunker.mp4', 'imposible de atravesar', cap='Cañones de costa'+UN)], {'shade': True}),
 6: ([L(I+'rommel.jpg', 'erwin rommel', fy=0.25, who=ROMMEL), L(I+'rommel_muro.jpg', 'lleno las playas', cap='Rommel inspecciona el Muro del Atlántico, 1943'), L(C+'u_obstaculos.mp4', 'esparragos de rommel', cap='Obstáculos en las playas'+UN)], {'side': 'right'}),
 7: ([L(I+'rommel_inspeccion.jpg', cap='Rommel con sus oficiales en el Muro del Atlántico'), L(C+'u_bunker.mp4', 'el dia mas largo', clipStart=8)], {'shade': True}),
 8: ([L(C+'u_generales.mp4', clipStart=4, cap='Estado mayor aliado'+UN)], {'shade': True}),
 9: ([L(I+'hinchable.jpg', cap='Vehículos falsos para engañar a los alemanes (IWM)'), L(I+'hinchable2.jpg', 'carros de combate hinchables', cap='Un carro Sherman hinchable')], {'shade': True}),
 10: ([L(I+'hinchable2.jpg', cap='Un carro Sherman hinchable'), L(I+'patton.jpg', 'george patton', fy=0.25, who=who('George S. Patton', 'General estadounidense')), L(C+'u_generales.mp4', 'tenia que ir alli', clipStart=10)], {'side': 'right'}),
 11: ([L(I+'pujol.jpg', 'juan pujol garcia', fy=0.3, who=who('Juan Pujol García', 'Agente doble «Garbo»'))], {'side': 'right'}),
 12: ([L(C+'u_generales.mp4', clipStart=12), L(C+'u_suministros.mp4', 'cientos de informes', clipStart=2)], {'shade': True}),
 13: ([L(C+'u_muro.mp4', clipStart=6, cap='Tropas alemanas en la costa (imágenes alemanas)'+UN), L(I+'muro.jpg', 'durante semanas')], {'shade': True}),
 14: ([L(C+'u_mar.mp4', clipStart=6)], {'shade': True}),
 15: ([L(C+'u_material.mp4', cap='Material acumulado en Inglaterra'+UN), L(C+'u_suministros.mp4', 'combustible, municion', cap='Suministros'+UN)], {'shade': True}),
 16: ([L(C+'u_puerto.mp4', cap='Lanchas de desembarco en un puerto inglés'+UN), L(I+'mulberry.jpg', 'los puertos mulberry', cap='El puerto Mulberry de Arromanches, junio de 1944 (IWM)')], {'shade': True}),
 17: ([L(C+'u_mar.mp4', clipStart=3, cap='El canal de la Mancha'+UN), L(I+'stagg.jpg', 'james stagg', fy=0.3, who=who('James Stagg', 'Meteorólogo jefe del desembarco'))], {'shade': True}),
 18: ([L(I+'eisenhower.jpg', fy=0.3, who=IKE), L(C+'u_generales.mp4', 'de acuerdo, adelante', clipStart=8)], {'side': 'right'}),
 19: ([L(I+'ike_paras.jpg', cap='Eisenhower con paracaidistas de la 101.ª División, 5 de junio de 1944'), L(C+'u_embarque.mp4', 'escribio una nota', cap='Embarque'+UN)], {'shade': True}),
 20: ([L(C+'u_embarque.mp4', clipStart=5), L(C+'u_soldados.mp4', 'la gran cruzada', clipStart=8)], {'shade': True}),
 21: ([L(I+'rommel.jpg', fy=0.3, who=ROMMEL), L(C+'u_bunker.mp4', 'varios jefes alemanes', clipStart=4)], {'side': 'right'}),
 22: ([L(C+'u_suministros.mp4', clipStart=4), L(C+'u_aviones.mp4', 'cientos de sabotajes', clipStart=2)], {'shade': True}),
 23: ([L(C+'u_aviones.mp4', cap='Aviones de transporte'+UN), L(C+'u_paracaidista.mp4', 'unos 24.000', cap='Paracaidistas'+UN), L(C+'u_paracaidas.mp4', 'detras de las playas', cap='Saltos sobre Normandía'+UN)], {'shade': True}),
 24: ([L(I+'planeadores.jpg', cap='Planeadores Horsa junto al puente del canal de Caen (IWM)'), L(I+'pegasus.jpg', 'hoy se llama', cap='El puente Pegasus, junio de 1944 (IWM)')], {'shade': True}),
 25: ([L(C+'u_paracaidas.mp4', clipStart=5), L(C+'u_aviones.mp4', 'dispersos', clipStart=4)], {'shade': True}),
 26: ([L(I+'iglesia.jpg', cap='Sainte-Mère-Église hoy, con un paracaidista de recuerdo en el campanario'), L(C+'u_paracaidas.mp4', 'uno de los primeros', clipStart=8)], {'shade': True}),
 27: ([L(C+'u_flota.mp4', cap='La flota de invasión'+UN), L(I+'flota.jpg', 'el horizonte lleno de barcos', cap='Barcos frente a Normandía, junio de 1944')], {'shade': True}),
 28: ([L(C+'u_canonazo.mp4', cap='Un acorazado dispara contra la costa'+UN), L(C+'u_explosiones.mp4', 'miles de aviones', cap='Bombardeo de la costa'+UN)], {'shade': True}),
 29: ([L(I+'lanchas.jpg', cap='Lanchas hacia Omaha'), L(C+'u_explosiones.mp4', 'se hundieron en el mar', clipStart=6)], {'shade': True}),
 30: ([L(C+'u_playa.mp4', cap='La salida de las lanchas'+UN), L(I+'omaha2.jpg', 'mas de 30 kilos', cap='Soldados vadean hacia Omaha'), L(C+'u_humo.mp4', 'sin poder avanzar')], {'shade': True}),
 31: ([L(C+'u_soldados.mp4', clipStart=3), L(I+'bradley.jpg', 'omar bradley', fy=0.3, who=who('Omar Bradley', 'General, jefe del 1.er Ejército de EE. UU.')), L(I+'omaha.jpg', 'pequenos grupos')], {'shade': True}),
 32: ([L(I+'omaha2.jpg', 'unas 2.400'), L(C+'u_humo.mp4', 'omaha la sangrienta', clipStart=2)], {'shade': True}),
 33: ([L(I+'hoc.jpg', cap='Rangers en la Pointe du Hoc, junio de 1944'), L(C+'u_explosiones.mp4', 'los inutilizaron', clipStart=3)], {'shade': True}),
 34: ([L(C+'u_lanchas_aire.mp4', cap='Lanchas hacia la costa'+UN), L(C+'u_vehiculos.mp4', 'unos 23.000')], {'shade': True}),
 35: ([L(I+'sword.jpg', cap='Desembarco en Sword, 6 de junio de 1944 (IWM)'), L(C+'u_playa.mp4', 'cadenas giratorias', clipStart=4)], {'shade': True}),
 36: ([L(I+'commandos.jpg', cap='Comandos del n.º 4 (con los franceses de Kieffer) hacia Ouistreham (IWM)'), L(I+'kieffer.jpg', 'philippe kieffer', fy=0.3, cap='Estatua de Philippe Kieffer en Ouistreham')], {'shade': True}),
 37: ([L(I+'juno.jpg', cap='Canadienses en Juno, 6 de junio de 1944'), L(C+'u_soldados.mp4', 'los que mas avanzaron', clipStart=10)], {'shade': True}),
 38: ([L(C+'u_bunker.mp4', clipStart=5), L(P+'hitler.jpg', 'solo hitler', fy=0.25, who=who('Adolf Hitler', 'Führer de Alemania'))], {'side': 'right'}),
 39: ([L(C+'u_aviones.mp4', 'dominaban el cielo', clipStart=5, cap='Aviones aliados'+UN)], {'shade': True}),
 40: ([L(C+'u_muro.mp4', clipStart=9, cap='Soldados del ejército alemán en la costa (imágenes alemanas)'+UN)], {'shade': True}),
 41: ([L(C+'u_vehiculos.mp4', clipStart=4, cap='Vehículos en la playa'+UN), L(C+'u_soldados.mp4', 'ya nadie podria echarlos', clipStart=6)], {'shade': True}),
 42: ([L(C+'u_humo.mp4', clipStart=1), L(I+'omaha.jpg', 'entre 4.000 y 9.000')], {'shade': True}),
 43: ([L(I+'caen.jpg', cap='Caen en ruinas, julio de 1944 (IWM)'), L(C+'u_explosiones.mp4', 'casi borradas', clipStart=8)], {'shade': True}),
 44: ([L(I+'mulberry.jpg', cap='El puerto Mulberry de Arromanches (IWM)'), L(C+'u_vehiculos.mp4', 'unos 850.000', clipStart=5), L(C+'u_material.mp4', '150.000 vehiculos', clipStart=6)], {'shade': True}),
 45: ([L(C+'u_explosiones.mp4', 'trampas perfectas', clipStart=10), L(C+'u_humo.mp4', 'finales de julio', clipStart=4)], {'shade': True}),
 46: ([L(C+'u_aviones.mp4', clipStart=7), L(I+'caen.jpg', 'decenas de miles')], {'shade': True}),
 47: ([L(I+'paris.jpg', cap='París, agosto de 1944'), L(C+'u_vehiculos.mp4', 'republicanos espanoles', clipStart=2)], {'shade': True}),
 48: ([L(C+'u_embarque.mp4', clipStart=9), L(I+'paris.jpg', 'el primer paso')], {'shade': True}),
 49: ([L(I+'paris.jpg', cap='Multitud en los Campos Elíseos, agosto de 1944'), L(C+'u_flota.mp4', 'alemania estaba ya cercada', clipStart=8)], {'shade': True}),
 50: ([L(I+'cementerio.jpg', cap='Cementerio estadounidense de Colleville-sur-Mer')], {'shade': True}),
 51: ([L(I+'lacambe.jpg', 'la cambe', cap='Cementerio militar alemán de La Cambe')], {'shade': True}),
 52: ([L(C+'u_mar.mp4', clipStart=10), L(I+'omaha.jpg', 'cada ano son menos')], {'shade': True}),
 53: ([L(C+'u_soldados.mp4', clipStart=4), L(C+'u_flota.mp4', 'dos mitades', clipStart=5)], {'shade': True}),
 54: ([L(I+'cementerio.jpg')], {'shade': True}),
 55: ([L(C+'u_mar.mp4', clipStart=8)], {'shade': True}),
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
