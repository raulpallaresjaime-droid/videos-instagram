# Imágenes y clips del capítulo 15 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «Why We Fight: The Battle of Russia» (1943, US War Department), que reúne metraje soviético del frente del este. Nada de cadáveres.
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
MANSTEIN = who('Erich von Manstein', 'Mariscal, jefe del Grupo de Ejércitos Sur')
MODEL = who('Walter Model', 'Jefe del 9.º Ejército alemán')
GUDERIAN = who('Heinz Guderian', 'Inspector general de las tropas blindadas')
HITLER = who('Adolf Hitler', 'Führer de Alemania')

M = {
 0: ([L(C+'k_artilleria.mp4', t=0, cap='Artillería soviética'+BR), L(C+'c_katiusha.mp4', 'el cielo se ilumina', cap='Lanzacohetes soviéticos'+BR), L(I+'inicio.jpg', 'sabian exactamente', cap='Carros alemanes al empezar la operación Ciudadela, julio de 1943')], {'shade': True}),
 1: ([L(C+'k_carros.mp4', cap='Carros en la estepa'+BR), L(I+'tiger.jpg', 'la batalla de kursk', cap='Un Tiger alemán en Kursk, julio de 1943')], {'shade': True}),
 2: ([L(C+'c_prisioneros.mp4', cap='Prisioneros alemanes tras Stalingrado'+BR), L(C+'c_mapa_41_43.mp4', 'parecia vencible', cap='El frente del este, 1941-1943'+BR)], {'shade': True}),
 3: ([L(P+'manstein.jpg', 'erich von manstein', fy=0.2, who=MANSTEIN), L(C+'k_mapa_kursk.mp4', 'un enorme saliente', cap='Kursk en el mapa del frente'+BR)], {'side': 'right'}),
 4: ([L(C+'k_mapa_kursk.mp4', clipStart=3, dark=True), L(C+'k_carros_campo.mp4', 'por el norte y por el sur', cap='Blindados en campo abierto'+BR)], {}),
 5: ([L(C+'k_campesino.mp4', cap='Un campesino ruso'+BR), L(C+'k_liberados.mp4', 'liberada', cap='Civiles liberados por el Ejército Rojo'+BR), L(C+'k_aldea_arde.mp4', 'volver a caer', dark=True)], {'shade': True}),
 6: ([L(P+'manstein.jpg', fy=0.2, who=MANSTEIN), L(C+'k_columna.mp4' if False else C+'c_columna.mp4', 'en mayo', cap='Columna alemana en el este'+BR)], {'side': 'right'}),
 7: ([L(P+'hitler.jpg', 'hitler firmo', fy=0.25, who=HITLER), L(C+'c_generales.mp4', 'un faro para el mundo', cap='Mandos alemanes'+BR)], {'side': 'right'}),
 8: ([L(I+'tiger_municion.jpg', cap='Cargando munición en un Tiger cerca de Bélgorod, 1943'), L(I+'panzer3.jpg', 'mayo, junio', cap='Carros alemanes en Kursk')], {'shade': True}),
 9: ([L(P+'guderian.jpg', 'heinz guderian', fx=0.83, fy=0.27, who=GUDERIAN), L(P+'hitler.jpg', 'se me revuelve el estomago', fy=0.25, dark=True)], {'side': 'right'}),
 10: ([L(I+'radio.jpg', cap='Radiotelegrafistas alemanes durante Ciudadela'), L(C+'k_generales.mp4', 'sus espias', cap='Mandos soviéticos ante el mapa'+BR)], {}),
 11: ([L(C+'k_mapa_kursk.mp4', clipStart=4, dark=True), L(I+'bletchley.jpg', 'bletchley park', cap='Bletchley Park, Inglaterra')], {'shade': True}),
 12: ([L(P+'zhukov.jpg', 'zhukov', fy=0.2, who=who('Gueorgui Zhúkov', 'Mariscal, subcomandante supremo soviético')), L(P+'vasilevsky.jpg', 'vasilevski', fy=0.2, who=who('Aleksandr Vasilevski', 'Jefe del Estado Mayor soviético'))], {'side': 'right'}),
 13: ([L(I+'minas.jpg', cap='Zapadores soviéticos retiran minas antitanque tras la batalla, agosto de 1943'), L(C+'k_ametralladora.mp4', 'canones antitanque', cap='Defensores soviéticos'+BR)], {'shade': True}),
 14: ([L(C+'k_jovenes.mp4', cap='Voluntarios soviéticos'+BR), L(C+'b_campesinos.mp4', 'muchos de ellos mujeres', cap='Campesinos soviéticos'+BR)], {'shade': True}),
 15: ([L(C+'k_partisano.mp4', cap='Un partisano soviético'+BR), L(C+'k_partisanos.mp4', 'guerra de los railes', cap='Partisanos'+BR), L(C+'k_partisano2.mp4', 'volaron vias', dark=True)], {'shade': True}),
 16: ([L(C+'k_carros_campo.mp4', clipStart=4, dark=True), L(I+'columna.jpg', 'al otro lado', cap='Columna alemana durante Ciudadela')], {}),
 17: ([L(I+'tiger.jpg', cap='Un Tiger I en Kursk, 1943'), L(I+'tiger2.jpg', 'y el panther', cap='Carros Tiger en la batalla de Kursk')], {'shade': True}),
 18: ([L(I+'panzer3.jpg', cap='Carros alemanes en Kursk'), L(I+'marder.jpg', 'muy pocos tiger', cap='Cazacarros Marder III durante Ciudadela')], {'shade': True}),
 19: ([L(C+'c_tanque.mp4', cap='Un T-34 soviético'+BR), L(C+'k_il2.mp4', 'shturmovik', cap='Un avión de ataque Il-2'+BR)], {'shade': True}),
 20: ([L(C+'c_aviones.mp4', cap='Aviones sobre el frente'+BR), L(C+'k_cielo.mp4', 'donde el blindaje', dark=True)], {'shade': True}),
 21: ([L(C+'k_artilleria.mp4', clipStart=3, cap='Fuego de artillería'+BR), L(I+'inicio.jpg', 'al amanecer', cap='5 de julio de 1943: empieza Ciudadela')], {'shade': True}),
 22: ([L(P+'model.jpg', 'walter model', fx=0.43, fy=0.45, who=MODEL), L(P+'rokossovsky.jpg', 'rokossovski', fy=0.25, who=who('Konstantín Rokossovski', 'Jefe del Frente Central soviético')), L(C+'k_explosion.mp4', 'poco mas de diez kilometros', dark=True)], {'side': 'right'}),
 23: ([L(C+'k_explosion.mp4', cap='Combates en la estepa'+BR), L(C+'c_canon.mp4', 'los canones antitanque', cap='Un cañón soviético'+BR), L(C+'k_cielo.mp4', 'desde el aire', cap='Combate aéreo'+BR)], {'shade': True}),
 24: ([L(I+'ferdinand.jpg', cap='Cazacarros Ferdinand'), L(C+'k_combate_humo.mp4', 'botellas de gasolina', cap='Infantería soviética al ataque'+BR)], {'shade': True}),
 25: ([L(C+'k_ataque.mp4', cap='Infantería al ataque'+BR), L(C+'k_soldado_campo.mp4', 'cambio de manos', dark=True), L(C+'c_bombardeo.mp4', 'el pequeno stalingrado', dark=True)], {'shade': True}),
 26: ([L(P+'manstein.jpg', 'lo dirigia manstein', fy=0.2, who=MANSTEIN), L(P+'vatutin.jpg', 'nikolai vatutin', fy=0.25, who=who('Nikolái Vatutin', 'Jefe del Frente de Vorónezh'))], {'side': 'right'}),
 27: ([L(C+'k_mapa_kursk.mp4', clipStart=2, cap='El frente de Kursk'+BR), L(C+'b_barbarroja_tanques.mp4', 'su reserva', cap='Blindados soviéticos'+BR)], {}),
 28: ([L(C+'k_trigo.mp4', cap='Campos de trigo en Rusia'+BR), L(C+'k_carros.mp4', 'a toda velocidad', clipStart=2, cap='Carros a la carga'+BR)], {'shade': True}),
 29: ([L(C+'k_polvo.mp4', cap='Polvo y explosiones'+BR), L(C+'c_estepa.mp4', 'a tiro de los canones', dark=True)], {'shade': True}),
 30: ([L(C+'k_carros_campo.mp4', clipStart=6, dark=True), L(I+'tiger2.jpg', 'la realidad', dark=True)], {}),
 31: ([L(I+'despues.jpg', cap='Carros destruidos tras la operación Ciudadela'), L(C+'k_combate_humo.mp4', 'un desastre sovietico', clipStart=4, dark=True)], {'shade': True}),
 32: ([L(C+'k_generales.mp4', clipStart=3, dark=True), L(I+'despues.jpg', 'se guardo en secreto', dark=True)], {'shade': True}),
 33: ([L(I+'soldados.jpg', cap='Tripulantes de carros alemanes descansan'), L(I+'comida.jpg', 'estaba agotada', cap='Soldados alemanes reciben comida')], {}),
 34: ([L(P+'hitler.jpg', fy=0.25, who=HITLER), L(I+'sicilia.jpg', 'sicilia', cap='Desembarco aliado en Sicilia, julio de 1943')], {'side': 'right'}),
 35: ([L(P+'manstein.jpg', fy=0.2, who=MANSTEIN), L(I+'infanteria.jpg', 'ya no habia tiempo', cap='Infantería alemana durante Ciudadela')], {'side': 'right'}),
 36: ([L(C+'b_contraofensiva.mp4', cap='Contraofensiva soviética'+BR), L(C+'k_ataque.mp4', 'rumiantsev', clipStart=3, dark=True)], {'shade': True}),
 37: ([L(C+'b_civiles_liberados.mp4', cap='Civiles liberados'+BR), L(C+'k_liberados.mp4', 'salvas de artilleria', clipStart=3, dark=True)], {'shade': True}),
 38: ([L(C+'k_refugiados.mp4', cap='Civiles vuelven a casa'+BR), L(I+'prisioneros.jpg', 'para siempre', cap='Prisioneros soviéticos durante Ciudadela')], {'shade': True}),
 39: ([L(I+'despues.jpg', dark=True), L(C+'k_polvo.mp4', 'cientos de miles', clipStart=2, dark=True)], {'shade': True}),
 40: ([L(C+'c_fabrica.mp4', cap='Fábrica soviética'+BR), L(C+'k_obuses.mp4', 'los urales', cap='Proyectiles en una fábrica'+BR)], {'shade': True}),
 41: ([L(C+'k_obuses.mp4', clipStart=3, dark=True), L(C+'c_columna.mp4', 'camiones, comida', clipStart=3, dark=True)], {'shade': True}),
 42: ([L(P+'guderian.jpg', fx=0.83, fy=0.27, who=GUDERIAN), L(I+'despues.jpg', 'fuera de combate', dark=True)], {'side': 'right'}),
 43: ([L(C+'b_contraofensiva.mp4', clipStart=4, dark=True), L(C+'k_avance.mp4', 'solo se retiro', cap='Avance soviético'+BR)], {'shade': True}),
 44: ([L(C+'c_mapa_41_43.mp4', clipStart=4, dark=True)], {}),
 45: ([L(C+'k_mapa_kursk.mp4', clipStart=5, dark=True), L(I+'sicilia.jpg', 'en italia', dark=True)], {}),
 46: ([L(I+'soldados.jpg', dark=True), L(C+'k_ametralladora.mp4', 'soldados sovieticos', clipStart=3, dark=True)], {'shade': True}),
 47: ([L(I+'enfermera.jpg', cap='Una sanitaria soviética atiende a un herido en el frente de Vorónezh, 1943'), L(C+'k_jovenes.mp4', 'algunas estuvieron en kursk', clipStart=3, dark=True)], {'shade': True}),
 48: ([L(C+'k_aldea_arde.mp4', cap='Una aldea en llamas'+BR), L(C+'k_refugiados.mp4', 'trabajos forzados', clipStart=3, dark=True)], {'shade': True}),
 49: ([L(C+'b_tierra_quemada.mp4', cap='Tierra quemada'+BR), L(C+'k_aldea_arde.mp4', 'millones de civiles', clipStart=4, dark=True)], {'shade': True}),
 50: ([L(P+'manstein.jpg', fy=0.2, who=who('Erich von Manstein', 'Condenado en 1949, libre en 1953')), L(C+'c_generales.mp4', 'escribio unas memorias', clipStart=3, dark=True)], {'side': 'right'}),
 51: ([L(P+'model.jpg', fx=0.43, fy=0.45, who=who('Walter Model', 'Se suicidó en 1945')), L(P+'vatutin.jpg', 'vatutin murio', fy=0.25, who=who('Nikolái Vatutin', 'Murió en 1944')), L(P+'zhukov.jpg', 'el desfile de la victoria', fy=0.2, dark=True)], {'shade': True}),
 52: ([L(I+'monumento.jpg', cap='El campanario del campo de Prójorovka, hoy'), L(I+'monumento2.jpg', 'restos de metralla', cap='Monumento de Prójorovka')], {'shade': True}),
 53: ([L(C+'k_carros.mp4', clipStart=4, dark=True), L(I+'tiger.jpg', 'supo esperar', dark=True)], {}),
 54: ([L(C+'k_combate_humo.mp4', clipStart=2, dark=True)], {}),
 55: ([L(I+'monumento.jpg', dark=True)], {}),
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
