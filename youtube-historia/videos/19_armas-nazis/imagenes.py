# Imágenes y clips del capítulo 19 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: NASA y noticiarios de EE. UU. (dominio público).
# Nada explícito: en Dora, ni cadáveres ni ahorcados.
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

V2F = ' · «V-2 Rocket Assembling and Launching» (Ejército de EE. UU., 1947)'
APF = ' · «The Eagle Has Landed» (NASA, 1969)'
BRAUN = who('Wernher von Braun', 'Ingeniero de cohetes')

M = {
 0: ([L(C+'a_despegue.mp4', cap='Despegue del Saturno V, 16 de julio de 1969'+APF), L(C+'a_braun.mp4', 'wernher von braun', cap='Von Braun en el centro de control'+APF, who=who('Wernher von Braun', 'Director del Centro Marshall de la NASA')), L(I+'braun_1941.jpg', 'para hitler', cap='Peenemünde, 1941')], {'shade': True}),
 1: ([L(C+'v_cohete.mp4', cap='Una V-2 capturada en Nuevo México'+V2F), L(I+'tunel.jpg', 'quien pago el precio', cap='Los túneles de Mittelwerk, 1945')], {'shade': True}),
 2: ([L(C+'v_desierto.mp4'), L(C+'v_cohete.mp4', 'armas milagrosas', clipStart=3)], {'shade': True}),
 3: ([L(I+'v1.jpg', cap='Una V-1 en el museo de Peenemünde'), L(I+'v2.jpg', 'la v-2', cap='Una V-2 en el museo de Peenemünde')], {'shade': True}),
 4: ([L(I+'v1.jpg', fy=0.4), L(C+'v_estela.mp4', 'el zumbido se apagaba', clipStart=4)], {'shade': True}),
 5: ([L(C+'v_despegue.mp4', cap='Lanzamiento de una V-2'+V2F), L(C+'v_vuelo.mp4', 'no se oia llegar', cap='Una V-2 en vuelo'+V2F)], {'shade': True}),
 6: ([L(C+'v_estela.mp4', cap='La estela de una V-2'+V2F), L(I+'v2.jpg', 'un logro cientifico')], {'shade': True}),
 7: ([L(I+'braun_1941.jpg', cap='Peenemünde, marzo de 1941: Von Braun (de civil) con mandos del ejército'), L(I+'braun.jpg', 'wernher von braun', fy=0.3, who=BRAUN)], {'side': 'right'}),
 8: ([L(I+'braun_1959.jpg', fy=0.3, who=who('Wernher von Braun', 'Miembro de las SS desde 1940')), L(C+'v_motor.mp4', 'el dinero del ejercito', clipStart=2)], {'side': 'right'}),
 9: ([L(C+'v_piezas.mp4', cap='Piezas de V-2'+V2F), L(I+'mittelwerk.jpg', 'el interior de una montana')], {'shade': True}),
 10: ([L(I+'tunel.jpg', cap='La fábrica subterránea de Mittelwerk, 1945'), L(I+'mittelwerk.jpg', 'mittelbau-dora', cap='Fuselajes de V-1 en los túneles, 1945')], {'shade': True}),
 11: ([L(I+'mittelwerk.jpg', fx=0.6), L(C+'v_montaje.mp4', 'el ruido constante', clipStart=3)], {'shade': True}),
 12: ([L(I+'dora.jpg', cap='Memorial de Mittelbau-Dora, hoy')], {'shade': True}),
 13: ([L(C+'v_montaje.mp4', cap='Montaje de una V-2'+V2F), L(C+'v_cola.mp4', 'los ataques con la v-2', cap='La cola de una V-2'+V2F)], {'shade': True}),
 14: ([L(I+'mittelwerk.jpg', fx=0.3), L(I+'braun_1959.jpg', 'von braun visito', fy=0.3)], {'shade': True}),
 15: ([L(C+'v_ojiva.mp4', cap='Ojiva de una V-2'+V2F), L(C+'v_piezas.mp4', 'sabotear piezas', clipStart=6)], {'shade': True}),
 16: ([L(C+'v_rampa.mp4', cap='Una V-2 en la rampa'+V2F), L(C+'v_despegue2.mp4', 'mas de 3.000', cap='Lanzamiento'+V2F)], {'shade': True}),
 17: ([L(C+'v_vuelo.mp4', clipStart=4)], {'shade': True}),
 18: ([L(C+'v_vuelo.mp4', clipStart=2)], {'shade': True}),
 19: ([L(C+'v_cola.mp4', clipStart=5), L(C+'v_ojiva.mp4', 'un avion britanico', clipStart=6)], {'shade': True}),
 20: ([L(I+'me262.jpg', cap='Un Me 262 capturado en Stendal, abril de 1945 (USAF)')], {'shade': True}),
 21: ([L(C+'v_camion.mp4'), L(C+'v_motor.mp4', 'stg 44', clipStart=6)], {'shade': True}),
 22: ([L(C+'v_desierto.mp4', clipStart=3), L(C+'v_reunion.mp4', 'los cerebros', cap='Ingenieros en White Sands'+V2F)], {'shade': True}),
 23: ([L(I+'tunel.jpg', fx=0.5, cap='Mittelwerk, abril de 1945 (Ejército de EE. UU.)')], {'shade': True}),
 24: ([L(C+'v_reunion.mp4', clipStart=5)], {'shade': True}),
 25: ([L(I+'magnus.jpg', 'su hermano magnus', cap='Magnus von Braun, 2 de mayo de 1945'), L(I+'braun_1945.jpg', 'el inventor de la v-2', cap='Wernher von Braun (con el brazo escayolado) tras rendirse, mayo de 1945')], {'shade': True}),
 26: ([L(C+'v_transporte.mp4', cap='Piezas de V-2 en Estados Unidos'+V2F), L(C+'v_camion.mp4', 'unas cien v-2', clipStart=3)], {'shade': True}),
 27: ([L(C+'v_lista.mp4', cap='Ingenieros alemanes y estadounidenses'+V2F), L(C+'v_operadores.mp4', 'mas de 1.600', cap='Sala de control'+V2F)], {'shade': True}),
 28: ([L(C+'v_bunker.mp4', cap='White Sands'+V2F), L(C+'v_control.mp4', 'la ciencia pesaba mas', cap='Control de lanzamiento'+V2F)], {'shade': True}),
 29: ([L(I+'white_sands.jpg', cap='Una V-2 en White Sands, Nuevo México, 1946'), L(C+'v_torre.mp4', 'huntsville'), L(I+'explorer.jpg', 'en 1958', cap='Von Braun (dcha.) con el Explorer 1, 1958')], {'shade': True}),
 30: ([L(C+'a_saturno.mp4', cap='El Saturno V'+APF), L(C+'a_escalera.mp4', 'neil armstrong', cap='El primer paso en la Luna'+APF), L(C+'a_braun.mp4', 'se convirtio en un heroe', clipStart=4)], {'shade': True}),
 31: ([L(C+'a_torre.mp4', cap='La torre del Saturno V'+APF), L(I+'tunel.jpg', 'director de la produccion en dora', fx=0.6)], {'shade': True}),
 32: ([L(C+'v_operadores.mp4', clipStart=6)], {'shade': True}),
 33: ([L(I+'debus.jpg', 'kurt debus', fy=0.3, who=who('Kurt Debus', 'Primer director del Centro Espacial Kennedy')), L(C+'a_amanecer.mp4', 'las misiones apolo', cap='El Saturno V en la rampa'+APF)], {'side': 'right'}),
 34: ([L(C+'v_despegue2.mp4', clipStart=5), L(C+'v_estela.mp4', 'a quien le importa', clipStart=8)], {'shade': True}),
 36: ([L(C+'v_lista.mp4', clipStart=8), L(I+'v2.jpg', 'copiar la v-2', fy=0.4)], {'shade': True}),
 37: ([L(I+'koroliov.jpg', 'serguei koroliov', fy=0.3, who=who('Serguéi Koroliov', 'Ingeniero jefe del programa espacial soviético')), L(I+'sputnik.jpg', 'el sputnik', cap='El Sputnik 1')], {'side': 'right'}),
 38: ([L(C+'a_tierra.mp4', cap='La Tierra vista desde la Luna'+APF), L(C+'v_despegue.mp4', 'la v-2 de peenemunde', clipStart=4)], {'shade': True}),
 39: ([L(I+'me262.jpg', fx=0.6), L(C+'v_reunion.mp4', 'f-86', clipStart=8)], {'shade': True}),
 40: ([L(C+'v_rampa.mp4', clipStart=6)], {'shade': True}),
 41: ([L(I+'tank.jpg', 'kurt tank', fy=0.3, who=who('Kurt Tank', 'Ingeniero aeronáutico')), L(I+'tank_peron.jpg', 'argentina de peron', cap='Kurt Tank con Perón en Argentina'), L(C+'v_bunker.mp4', 'egipto', clipStart=5)], {'shade': True}),
 42: ([L(I+'messerschmitt.jpg', 'willy messerschmitt', fy=0.3, who=who('Willy Messerschmitt', 'Ingeniero aeronáutico'))], {'side': 'right'}),
 43: ([L(I+'saeta.jpg', cap='Un HA-200 Saeta en San Juan de Aznalfarache (Sevilla)')], {'shade': True}),
 44: ([L(I+'saeta.jpg', fx=0.6), L(C+'v_reunion.mp4', 'claude dornier', clipStart=3)], {'shade': True}),
 45: ([L(I+'buchon2.jpg', cap='Un HA-1112 Buchón'), L(I+'buchon.jpg', 'buchon', cap='Buchones en formación')], {'shade': True}),
 46: ([L(I+'buchon.jpg', fx=0.4)], {'shade': True}),
 47: ([L(C+'k_sala.mp4', cap='Un tribunal militar aliado · noticiario de EE. UU.')], {'shade': True}),
 35: ([L(C+'v_lista.mp4', clipStart=5)], {'shade': True}),
 48: ([L(I+'dora.jpg', fx=0.6, cap='Memorial de Mittelbau-Dora')], {'shade': True}),
 49: ([L(C+'a_torre.mp4', clipStart=5), L(C+'a_bandera.mp4', 'ya cuentan esa parte', cap='En la Luna'+APF)], {'shade': True}),
 50: ([L(I+'braun_1959.jpg', fy=0.3, who=who('Wernher von Braun', '1912-1977')), L(C+'a_luna.mp4', 'a la luna', cap='En la Luna'+APF)], {'side': 'right'}),
 51: ([L(I+'tunel.jpg', fx=0.7), L(C+'a_despegue2.mp4', 'misiles nucleares')], {'shade': True}),
 52: ([L(C+'a_tierra2.mp4')], {'shade': True}),
 53: ([L(C+'v_despegue.mp4', clipStart=6)], {'shade': True}),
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
