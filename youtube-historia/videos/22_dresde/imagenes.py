# Imágenes y clips del capítulo 22 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: película de la RAF sobre bombardeos nocturnos, «Bombing of Hamburg», película aérea SFP 186, «Why We Fight» y «The Battle of Midway».
# Nada explícito: ni cadáveres ni las piras del Mercado Viejo.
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
RAF = ' · película de la RAF sobre los bombardeos nocturnos (1943-1945)'
HAM = ' · «Bombing of Hamburg» (noticiario, 1943)'
SFP = ' · película aérea del Ejército de EE. UU. (1945)'
B45 = ' · Berlín, julio de 1945 (Ejército de EE. UU.)'
WWF = ' · «Why We Fight» (1942-1943)'
MID = ' · «The Battle of Midway» (1942)'
HARRIS = who('Arthur Harris', 'Jefe del Mando de Bombarderos de la RAF')
VON = who('Kurt Vonnegut', 'Prisionero de guerra en Dresde')
KLEM = who('Victor Klemperer', 'Profesor judío de Dresde')
CHUR = who('Winston Churchill', 'Primer ministro británico')
GOEB = who('Joseph Goebbels', 'Ministro de Propaganda nazi')

M = {
 0: ([L(C+'r_bengalas.mp4', cap='Bengalas sobre una ciudad alemana'+RAF), L(C+'r_fuego1.mp4', 'mar de fuego', cap='Incendios tras un bombardeo nocturno'+RAF)], {'shade': True}),
 1: ([L(I+'ruinas.jpg', cap='Dresde en ruinas, 1945 (Bundesarchiv)'), L(C+'s_vuelo.mp4', 'cuantos murieron', cap='Una ciudad alemana arrasada'+B45)], {'shade': True}),
 2: ([L(I+'frauenkirche_antes.jpg', cap='Dresde y la Frauenkirche hacia 1880'), L(I+'dresde_antes.jpg', 'su gran simbolo', cap='Dresde antes de la guerra (Deutsche Fotothek)'), L(I+'frauenkirche_antes2.jpg', 'una enorme cupula', cap='La Frauenkirche (Deutsche Fotothek)')], {'shade': True}),
 3: ([L(I+'zwinger_antes.jpg', cap='El Zwinger y la Sophienkirche hacia 1900 (Detroit Publishing Co.)'), L(I+'dresde_antes.jpg', 'corria incluso el rumor')], {'shade': True}),
 4: ([L(C+'h_aerea.mp4', cap='Ferrocarriles e industria vistos desde un bombardero'+HAM), L(C+'ciudad_bombardeada.mp4', 'decenas de fabricas', cap='Industria de guerra'+WWF)], {'shade': True}),
 5: ([L(C+'d_refugiados.mp4', cap='Civiles huyendo'+WWF), L(C+'k_refugiados.mp4', 'cientos de miles', cap='Refugiados'+WWF), L(C+'d_refugiados2.mp4', 'muchos dormian', cap='Refugiados'+WWF)], {'shade': True}),
 6: ([L(I+'klemperer.jpg', fy=0.2, cap='Victor Klemperer, uno de los judíos que seguían en Dresde (Bundesarchiv)')], {'side': 'right'}),
 7: ([L(I+'guernica.jpg', cap='Guernica tras el bombardeo, 1937 (Bundesarchiv)'), L(C+'blitz_casas.mp4', 'en 1940', cap='Londres bajo las bombas, 1940'+WWF), L(C+'san_pablo_humo.mp4', 'coventry', cap='Londres en llamas, 1940'+WWF)], {'shade': True}),
 8: ([L(I+'guernica.jpg', zoom=1.2, fy=0.4), L(C+'rotterdam_arde.mp4', 'ocho anos despues', cap='Rotterdam arde, 1940'+WWF)], {'shade': True}),
 9: ([L(I+'harris.jpg', fy=0.2, who=HARRIS), L(C+'raf_despegue.mp4', 'bombardeo de zona', cap='Bombarderos de la RAF'+WWF), L(C+'r_noche.mp4', 'de noche', cap='Bombardeo nocturno'+RAF)], {'side': 'right'}),
 10: ([L(I+'hamburgo.jpg', cap='Hamburgo destruida, 1943 (Bundesarchiv)'), L(C+'h_aerea2.mp4', 'colonia, berlin', cap='Hamburgo desde el aire'+HAM), L(I+'hamburgo2.jpg', 'la tecnica ya estaba', cap='Hamburgo, 1943 (Bundesarchiv)')], {'shade': True}),
 11: ([L(C+'s_escombros.mp4', cap='Mujeres retirando escombros'+B45), L(C+'londres_bombardeado.mp4', 'las bombas alemanas', cap='Londres bombardeado'+WWF)], {'shade': True}),
 12: ([L(P+'churchill.jpg', fy=0.2, who=CHUR), L(C+'h_formacion.mp4', 'dresde estaba en la lista', cap='Bombarderos en formación'+HAM)], {'side': 'right'}),
 13: ([L(C+'h_tripulacion.mp4', cap='Tripulaciones de bombarderos'+HAM), L(I+'lancaster.jpg', 'el objetivo era golpear', cap='Un bombardero Lancaster (Museo de la RAF, Londres)')], {'shade': True}),
 14: ([L(C+'r_bengalas.mp4', clipStart=6), L(I+'lancaster.jpg', 'lancaster', zoom=1.2)], {'shade': True}),
 15: ([L(C+'r_estallido.mp4', cap='Explosiones vistas desde un bombardero'+RAF), L(C+'sb_bombas.mp4', 'bombas incendiarias', cap='Bombas cayendo sobre una ciudad'+SFP)], {'shade': True}),
 16: ([L(C+'antiaereo.mp4', cap='Artillería antiaérea'+WWF), L(I+'ruinas2.jpg', 'los refugios eran sotanos', cap='Dresde, 1945 (Bundesarchiv)')], {'shade': True}),
 17: ([L(C+'r_fuego2.mp4', cap='Una ciudad ardiendo vista desde el aire'+RAF), L(C+'r_fuego3.mp4', 'la segunda oleada', cap='Incendios'+RAF)], {'shade': True}),
 18: ([L(C+'c_ciudad_arde.mp4', cap='Una ciudad en llamas'+WWF), L(C+'r_fuego1.mp4', 'tambien alcanzo el parque', clipStart=4)], {'shade': True}),
 19: ([L(C+'r_fuego3.mp4', clipStart=6), L(C+'c_ciudad_arde.mp4', 'vientos huracanados', clipStart=5)], {'shade': True}),
 20: ([L(C+'s_vuelo2.mp4', clipStart=4), L(C+'r_noche.mp4', 'otras murieron', clipStart=6)], {'shade': True}),
 21: ([L(C+'f_b17_tripulacion.mp4', cap='Tripulantes de un bombardero'+MID), L(C+'r_fuego2.mp4', 'una alfombra de fuego', clipStart=6)], {'shade': True}),
 22: ([L(C+'f_b17.mp4', cap='Bombarderos B-17 estadounidenses'+MID), L(C+'sb_cielo.mp4', 'al dia siguiente', cap='Bombarderos sobre Alemania'+SFP), L(C+'sb_ciudad.mp4', 'mas de mil', cap='Una ciudad alemana desde el aire'+SFP)], {'shade': True}),
 23: ([L(C+'formacion_nubes.mp4', cap='Aviones en vuelo'+WWF), L(C+'sb_ciudad.mp4', 'los historiadores')], {'shade': True}),
 24: ([L(I+'frauenkirche_antes2.jpg'), L(I+'frauenkirche_ruinas.jpg', 'la gran cupula', cap='Las ruinas de la Frauenkirche (Bundesarchiv)')], {'shade': True}),
 25: ([L(C+'s_vuelo2.mp4', cap='Una ciudad alemana arrasada'+B45), L(I+'ruinas.jpg', 'la opera semper', zoom=1.15)], {'shade': True}),
 26: ([L(C+'s_escombros2.mp4', cap='Desescombro en una ciudad alemana'+B45), L(I+'ruinas4.jpg', 'muchas victimas', cap='Escombros en el centro de Dresde, 1949 (Bundesarchiv)')], {'shade': True}),
 27: ([L(I+'ruinas5.jpg', cap='Una calle de Dresde entre ruinas, 1949 (Bundesarchiv)'), L(C+'s_vuelo.mp4', 'la union sovietica', clipStart=6)], {'shade': True}),
 28: ([L(I+'vonnegut.jpg', fy=0.2, who=VON), L(C+'h_tripulacion.mp4', 'un antiguo matadero')], {'side': 'right'}),
 29: ([L(C+'s_escombros.mp4', clipStart=3), L(I+'vonnegut.jpg', 'matadero cinco', fy=0.2, who=who('Kurt Vonnegut', 'Autor de «Matadero cinco» (1969)'))], {'side': 'right'}),
 30: ([L(I+'klemperer.jpg', fy=0.2, who=KLEM)], {'side': 'right'}),
 31: ([L(C+'r_fuego1.mp4', clipStart=8), L(I+'klemperer.jpg', 'sus diarios', fy=0.2, who=who('Victor Klemperer', 'Autor de unos diarios clave del nazismo'))], {'side': 'right'}),
 32: ([L(P+'goebbels.jpg', fy=0.12, fx=0.45, zoom=2.0, who=GOEB), L(I+'ruinas.jpg', 'mas de 200.000', zoom=1.2, fy=0.6)], {'side': 'right'}),
 33: ([L(P+'goebbels.jpg', fy=0.12, fx=0.45, zoom=2.0), L(C+'s_escombros.mp4', 'la guerra fria', clipStart=6)], {'side': 'right'}),
 34: ([L(C+'s_vuelo2.mp4', clipStart=2), L(I+'ruinas4.jpg', 'un tribunal britanico', zoom=1.2)], {'shade': True}),
 35: ([L(I+'frauenkirche_ruinas.jpg', zoom=1.2), L(C+'sb_ciudad.mp4', 'en 2010', clipStart=4)], {'shade': True}),
 36: ([L(I+'hamburgo2.jpg', zoom=1.15), L(C+'s_vuelo2.mp4', 'extrema derecha', clipStart=6)], {'shade': True}),
 37: ([L(C+'h_aerea.mp4', clipStart=4), L(C+'ciudad_bombardeada.mp4', 'que alemania habia empezado', clipStart=3)], {'shade': True}),
 38: ([L(C+'d_refugiados2.mp4', clipStart=4), L(I+'ruinas5.jpg', 'castigo desproporcionado', zoom=1.2)], {'shade': True}),
 39: ([L(P+'churchill.jpg', fy=0.2, who=CHUR), L(C+'churchill_1940.mp4', 'le pidieron', cap='Winston Churchill'+WWF)], {'side': 'right'}),
 40: ([L(I+'harris.jpg', fy=0.2, who=HARRIS)], {'side': 'right'}),
 41: ([L(C+'raf_despegue.mp4'), L(C+'h_formacion.mp4', 'casi la mitad', clipStart=2)], {'shade': True}),
 42: ([L(I+'recuerdo1990.jpg', cap='Las ruinas de la Frauenkirche, 1990 (Bundesarchiv)'), L(C+'s_escombros2.mp4', 'cada 13 de febrero', clipStart=5)], {'shade': True}),
 43: ([L(I+'coventry.jpg', cap='Las ruinas de la catedral de Coventry (foto actual)'), L(I+'semperoper.jpg', 'la opera semper', cap='La ópera Semper, reconstruida (foto actual)')], {'shade': True}),
 44: ([L(I+'frauenkirche_hoy.jpg', cap='La Frauenkirche reconstruida (2023)'), L(I+'frauenkirche_ruinas.jpg', 'piedras oscuras', zoom=1.3)], {'shade': True}),
 45: ([L(I+'cruz.jpg', fy=0.3, cap='La cruz de la cúpula, regalo de ciudadanos británicos (foto actual)'), L(I+'cruz_vieja.jpg', 'la iglesia volvio', cap='La cruz original, quemada en 1945, hoy dentro de la iglesia (foto actual)')], {'shade': True}),
 46: ([L(I+'neumarkt.jpg', cap='El Neumarkt reconstruido (foto actual)'), L(I+'frauenkirche_hoy.jpg', 'menos de veinte', fy=0.7)], {'shade': True}),
 47: ([L(I+'cadena.jpg', cap='La cadena humana del 13 de febrero, Dresde, 2012 (foto actual)'), L(I+'frauenkirche_hoy.jpg', 'extrema derecha', zoom=1.15, fy=0.5)], {'shade': True}),
 48: ([L(C+'r_fuego2.mp4', clipStart=3), L(I+'ruinas.jpg', 'un arma', zoom=1.25)], {'shade': True}),
 49: ([L(I+'recuerdo1988.jpg', cap='Dresde junto al Elba, 1988 (Bundesarchiv)')], {'shade': True}),
 50: ([L(C+'r_fuego3.mp4', clipStart=2), L(I+'frauenkirche_hoy.jpg', 'suscribete', zoom=1.1)], {'shade': True}),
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
