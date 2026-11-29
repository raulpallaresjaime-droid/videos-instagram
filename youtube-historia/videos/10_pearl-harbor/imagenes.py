# Imágenes y clips del capítulo 10 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# «December 7th» (1943, John Ford y Gregg Toland, US Navy) mezcla metraje real y escenas recreadas: los pies lo dicen.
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
D7 = ' · «December 7th» (1943)'
D7R = ' · «December 7th» (1943), escena recreada'
WC = ' · «Why We Fight» (1945)'
HITLER = who('Adolf Hitler', 'Führer de Alemania')
YAMAMOTO = who('Isoroku Yamamoto', 'Jefe de la Flota Combinada japonesa')

M = {
 0: ([L(C+'c_antenas.mp4', t=0, cap='Estación de radar en Oahu'+D7R), L(I+'radar.jpg', 'dos soldados', cap='La estación de radar de Opana (Oahu)'),
      L(C+'c_operador.mp4', 'avisan', cap='Un operador de radio'+D7R)], {'shade': True}),
 1: ([L(C+'c_formacion.mp4', cap='Aviones japoneses rumbo a Oahu'+D7R), L(C+'w_explosion.mp4', 'la historia del ataque', cap='Pearl Harbor, 7 de diciembre de 1941'+WC)], {'shade': True}),
 2: ([L(I+'japon.jpg', cap='Japón en los años treinta'), L(C+'w_mapa_japon.mp4', 'dominar asia', cap='La expansión japonesa en Asia'+WC)], {'shade': True}),
 3: ([L(I+'china.jpg', cap='Tropas japonesas en Manchuria, 1931'), L(C+'w_japon_tropas.mp4', 'en 1937', cap='Tropas japonesas en China'+WC)], {}),
 4: ([L(C+'w_casablanca.mp4', cap='La Casa Blanca, Washington'+WC), L(P+'hitler.jpg', 'alemania e italia', fy=0.25, dark=True)], {}),
 5: ([L(I+'indochina.jpg', cap='Tropas japonesas en Indochina, 1941'), L(C+'w_enviados.mp4', 'estados unidos respondio', cap='Diplomáticos japoneses en Washington'+WC)], {'shade': True}),
 6: ([L(C+'w_mapa_japon.mp4', clipStart=6, cap='El petróleo del sudeste asiático'+WC), L(I+'japon.jpg', 'retirarse de china', dark=True)], {}),
 7: ([L(I+'pearl_1941.jpg', cap='Pearl Harbor antes del ataque'), L(C+'c_domingo.mp4', 'dejarla fuera de combate', cap='Un acorazado en Pearl Harbor'+D7)], {'shade': True}),
 8: ([L(P+'yamamoto.jpg', 'isoroku yamamoto', fy=0.2, who=YAMAMOTO), L(I+'flota.jpg', 'washington', dark=True)], {'side': 'right'}),
 9: ([L(P+'yamamoto.jpg', fy=0.2, dark=True), L(C+'w_despegue.mp4', 'un golpe tan devastador', cap='Aviones despegan de un portaaviones'+WC)], {'side': 'right'}),
 10: ([L(I+'portaaviones.jpg', cap='Portaaviones japonés Akagi'), L(C+'c_aviones.mp4', 'los japoneses lo estudiaron', cap='Bombarderos japoneses'+D7R)], {'shade': True}),
 11: ([L(I+'aviones_japoneses.jpg', cap='Aviones japoneses en un portaaviones, diciembre de 1941'), L(C+'c_oahu.mp4', 'un espia en honolulu', cap='Honolulu y Diamond Head'+D7)], {'shade': True}),
 12: ([L(I+'flota.jpg', cap='La flota de Nagumo camino de Hawái'), L(P+'nagumo.jpg', 'chuichi nagumo', fy=0.2, who=who('Chuichi Nagumo', 'Vicealmirante, jefe de la flota de ataque'))], {'shade': True}),
 13: ([L(C+'c_formacion.mp4', clipStart=5, dark=True), L(I+'flota.jpg', 'nadie la descubrio', dark=True)], {}),
 14: ([L(C+'w_kurusu.mp4', cap='Los enviados japoneses Kurusu y Nomura en Washington'+WC), L(C+'w_secretario.mp4', 'habian descifrado', cap='El Departamento de Estado'+WC)], {'shade': True}),
 15: ([L(C+'w_casablanca.mp4', clipStart=3, dark=True), L(C+'w_kurusu2.mp4', 'filipinas o en malasia', cap='Los diplomáticos japoneses, rodeados de periodistas'+WC)], {}),
 16: ([L(P+'kimmel.jpg', 'husband kimmel', fy=0.2, who=who('Husband E. Kimmel', 'Almirante, jefe de la Flota del Pacífico')),
       L(P+'short.jpg', 'walter short', fy=0.2, who=who('Walter C. Short', 'General, jefe del Ejército en Hawái')), L(C+'c_aerodromo.mp4', 'ala con ala', cap='Un aeródromo de Oahu'+D7R)], {'side': 'right'}),
 17: ([L(C+'w_despegue.mp4', clipStart=4, cap='Aviones despegan de un portaaviones'+WC), L(I+'despegue.jpg', 'la primera oleada', cap='Un avión despega para atacar Pearl Harbor, 7 de diciembre de 1941')], {'shade': True}),
 18: ([L(I+'destructor.jpg', cap='El destructor USS Ward'), L(C+'c_operador.mp4', 'el aviso llego', clipStart=5, dark=True)], {}),
 19: ([L(I+'radar.jpg', cap='La estación de radar de Opana'), L(C+'c_antenas.mp4', 'llamaron al centro', clipStart=4, dark=True),
       L(C+'c_formacion.mp4', 'que lo olvidaran', clipStart=2, cap='Los aviones se acercan'+D7R)], {'shade': True}),
 20: ([L(C+'c_domingo.mp4', clipStart=4, cap='Domingo por la mañana en Pearl Harbor'+D7R), L(C+'c_marineros.mp4', 'izar la bandera', cap='Marineros formados'+D7R),
       L(I+'pearl_1941.jpg', 'ocho acorazados', cap='La fila de los acorazados, Pearl Harbor')], {}),
 21: ([L(P+'fuchida.jpg', 'mitsuo fuchida', fy=0.2, who=who('Mitsuo Fuchida', 'Jefe de la formación de ataque')), L(C+'w_ataque.mp4', 'tora', cap='Comienza el ataque'+WC)], {'shade': True}),
 22: ([L(C+'w_hickam.mp4', cap='Hickam Field'+WC), L(I+'aerodromo.jpg', 'ardieron en fila', cap='Aviones destruidos en un aeródromo de Oahu'),
       L(C+'c_aviones.mp4', 'los aviones torpederos', clipStart=4, cap='Aviones japoneses sobre el puerto'+D7R)], {}),
 23: ([L(C+'c_ametralladora.mp4', cap='Un marinero dispara contra los aviones'+D7R), L(C+'c_antiaereo.mp4', 'los marineros corrian', cap='Artilleros antiaéreos'+D7R)], {}),
 24: ([L(I+'oklahoma.jpg', cap='El casco volcado del USS Oklahoma'), L(C+'c_naufragio.mp4', 'durante dias', cap='Un barco volcado en Pearl Harbor'+D7)], {'shade': True}),
 25: ([L(C+'w_explosion.mp4', cap='Explosión en Pearl Harbor'+WC), L(I+'arizona.jpg', 'la explosion', cap='El USS Arizona en llamas, 7 de diciembre de 1941')], {}),
 26: ([L(I+'arizona.jpg', dark=True), L(I+'memorial.jpg', 'sigue hoy en el fondo', cap='Los restos del Arizona y su memorial, hoy')], {}),
 27: ([L(P+'miller.jpg', 'doris miller', fy=0.2, who=who('Doris Miller', 'Cocinero del USS West Virginia')), L(C+'c_ametralladora.mp4', 'una ametralladora', clipStart=4, dark=True)], {'side': 'right'}),
 28: ([L(C+'c_barco_arde.mp4', cap='Barcos en llamas en Pearl Harbor'+D7), L(C+'c_humo.mp4', 'el humo negro', cap='El humo cubre el puerto'+D7), L(C+'w_humo.mp4', 'menos de dos horas', cap='Pearl Harbor'+WC)], {}),
 29: ([L(C+'w_despegue.mp4', clipStart=6, cap='Aviones japoneses despegan de un portaaviones'+WC), L(C+'w_mapa_japon.mp4', 'sincronizada', clipStart=3, cap='La ofensiva japonesa en Asia'+WC)], {}),
 30: ([L(C+'c_nevada.mp4', cap='El acorazado Nevada, varado'+D7), L(C+'c_cassin.mp4', 'diecinueve barcos', cap='Los destructores Cassin y Downes y el acorazado Pennsylvania'+D7),
       L(C+'w_hangares.mp4', 'mas de 300 aviones', cap='Hangares destruidos'+WC)], {}),
 31: ([L(I+'portaaviones.jpg', dark=True), L(C+'c_shaw.mp4', 'no completo', cap='La explosión del destructor Shaw'+D7)], {}),
 32: ([L(C+'c_salvamento.mp4', cap='Trabajos de salvamento en Pearl Harbor'+D7), L(C+'c_california.mp4', 'se reflotaron', cap='El reflotamiento del USS California'+D7)], {'shade': True}),
 33: ([L(C+'c_zanjas.mp4', cap='Honolulu tras el ataque'+D7), L(C+'c_heridos.mp4', 'en la confusion', cap='Evacuación de heridos'+D7)], {}),
 34: ([L(C+'w_enviados_salen.mp4', cap='Kurusu y Nomura salen del Departamento de Estado'+WC), L(C+'w_reloj.mp4', 'casi una hora', cap='La hora del ataque'+WC)], {}),
 35: ([L(C+'w_hull.mp4', cap='Cordell Hull, secretario de Estado'+WC), L(P+'roosevelt.jpg', 'franklin d. roosevelt', fy=0.2, who=who('Franklin D. Roosevelt', 'Presidente de Estados Unidos'))], {'side': 'right'}),
 36: ([L(I+'infamia.jpg', cap='Roosevelt ante el Congreso, 8 de diciembre de 1941'), L(I+'congreso.jpg', '82 votos a cero', cap='El Congreso de Estados Unidos')], {'side': 'right'}),
 37: ([L(P+'rankin.jpg', 'jeannette rankin', fy=0.2, who=who('Jeannette Rankin', 'Congresista por Montana'))], {}),
 38: ([L(C+'c_colas.mp4', cap='Colas en Honolulu tras el ataque'+D7), L(C+'c_marineros.mp4', 'en una manana', clipStart=4, cap='Marineros en Pearl Harbor'+D7R)], {}),
 39: ([L(P+'hitler.jpg', 'hitler cometio', fy=0.25, who=HITLER), L(I+'reichstag.jpg', 'el 11 de diciembre', cap='Berlín, 11 de diciembre de 1941: Hitler declara la guerra a Estados Unidos ante el Reichstag')], {'side': 'right'}),
 40: ([L(I+'reichstag2.jpg', cap='Hitler ante el Reichstag, 11 de diciembre de 1941'), L(C+'w_humo.mp4', 'la mayor potencia', clipStart=6, dark=True)], {'side': 'right'}),
 41: ([L(C+'c_humo.mp4', clipStart=6, dark=True), L(P+'churchill.jpg', 'churchill escribio', fy=0.2, who=who('Winston Churchill', 'Primer ministro británico'))], {}),
 42: ([L(C+'w_mapa_japon.mp4', clipStart=8, cap='El imperio japonés en 1942'+WC), L(I+'midway.jpg', 'la batalla de midway', cap='Midway, junio de 1942: un portaaviones japonés en llamas')], {}),
 43: ([L(I+'internamiento.jpg', cap='Familia de origen japonés antes de su traslado a un campo, 1942'), L(C+'c_ninos.mp4', 'solo por su origen', cap='Niños de Honolulu tras el ataque'+D7)], {}),
 44: ([L(I+'internamiento2.jpg', cap='Un campo de internamiento en Estados Unidos, 1942'), L(I+'internamiento.jpg', 'en 1988', dark=True)], {}),
 45: ([L(P+'yamamoto.jpg', 'y yamamoto', fy=0.2, who=YAMAMOTO), L(C+'c_aviones.mp4', 'en abril de 1943', clipStart=2, dark=True)], {'side': 'right'}),
 46: ([L(C+'w_secretario.mp4', clipStart=4, cap='Washington'+WC), L(C+'w_hull.mp4', 'nunca mencionaban', clipStart=6, dark=True)], {}),
 47: ([L(P+'kimmel.jpg', 'kimmel y short', fy=0.2, who=who('Husband E. Kimmel', 'Destituido el 17 de diciembre de 1941')), L(C+'c_puerto_despues.mp4', 'todo un sistema', cap='Pearl Harbor después del ataque'+D7)], {'side': 'right'}),
 48: ([L(I+'memorial.jpg', cap='El memorial del USS Arizona, hoy'), L(C+'c_funeral.mp4', 'sus cenizas', cap='Homenaje a los muertos de Pearl Harbor'+D7)], {}),
 49: ([L(C+'c_cementerio.mp4', cap='Cementerio militar en Hawái'+D7), L(I+'radar.jpg', 'pantalla de radar', dark=True)], {}),
 50: ([L(I+'memorial.jpg', dark=True)], {}),
 51: ([L(I+'arizona.jpg', dark=True)], {}),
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
