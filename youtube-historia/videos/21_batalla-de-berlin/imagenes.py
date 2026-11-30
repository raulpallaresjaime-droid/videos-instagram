# Imágenes y clips del capítulo 21 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: filmaciones del Ejército de EE. UU. en Berlín (julio de 1945), «The War Ends in Europe» y «Why We Fight: The Battle of Russia».
# Nada explícito: ni cadáveres ni los niños de Goebbels.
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
HIMMLER = who('Heinrich Himmler', 'Jefe de las SS')

M = {
 0: ([L(C+'s_vuelo.mp4', cap='Berlín desde el aire, 1945'+B45), L(P+'hitler.jpg', 'adolf hitler', fy=0.15, who=HITLER), L(C+'s_reichstag.mp4', 'a pocos cientos de metros', cap='El Reichstag'+B45)], {'shade': True}),
 1: ([L(C+'c_color1.mp4', cap='Berlín en ruinas, 1945 (película en color)'), L(C+'s_brandeburgo.mp4', 'desde el bunker', cap='La puerta de Brandeburgo'+B45)], {'shade': True}),
 2: ([L(C+'tropas_sovieticas.mp4', cap='Tropas soviéticas'+BR), L(C+'c_tanque.mp4', 'cruzaban el rin', cap='Carros soviéticos'+BR)], {'shade': True}),
 3: ([L(I+'cancilleria2.jpg', cap='La Cancillería del Reich destruida, 1945 (Bundesarchiv)'), L(C+'s_vuelo2.mp4', 'varios metros de grosor', cap='El centro de Berlín'+B45)], {'shade': True}),
 4: ([L(P+'hitler.jpg', fy=0.15, who=who('Adolf Hitler', '55 años'))], {'side': 'right'}),
 5: ([L(I+'volkssturm2.jpg', cap='Jura del Volkssturm, noviembre de 1944 (Bundesarchiv)'), L(I+'berlin_feb45.jpg', 'algunos tenian doce anos')], {'shade': True}),
 6: ([L(C+'c_bombardeo.mp4', clipStart=3), L(P+'speer.jpg', 'albert speer', fy=0.3, who=who('Albert Speer', 'Ministro de Armamento'))], {'shade': True}),
 7: ([L(I+'volkssturm2.jpg', cap='Jura del Volkssturm, noviembre de 1944 (Bundesarchiv)')], {'shade': True}),
 8: ([L(C+'k_combate_humo.mp4', clipStart=4), L(C+'lucha_casas.mp4', 'ninguna importancia', clipStart=3)], {'shade': True}),
 9: ([L(C+'s_vuelo.mp4', clipStart=9), L(C+'k_carros.mp4', 'cientos murieron', clipStart=4)], {'shade': True}),
 10: ([L(C+'c_katiusha.mp4', cap='Lanzacohetes soviéticos'+BR), L(P+'zhukov.jpg', 'gueorgui zhukov', fy=0.2, who=who('Gueorgui Zhúkov', 'Mariscal, 1.er Frente Bielorruso'))], {'shade': True}),
 11: ([L(C+'tropas_sovieticas.mp4', clipStart=4)], {'shade': True}),
 12: ([L(C+'c_generales.mp4', cap='Mandos soviéticos'+BR)], {'shade': True}),
 13: ([L(C+'k_artilleria.mp4', cap='Artillería soviética'+BR), L(C+'b_artilleria.mp4', 'mas de cien reflectores')], {'shade': True}),
 14: ([L(C+'k_polvo.mp4', cap='Combates'+BR), L(C+'k_combate_humo.mp4', 'tres dias', cap='Combates'+BR)], {'shade': True}),
 15: ([L(P+'goring.jpg', 'goring y himmler', fy=0.3, who=who('Hermann Göring', 'Jefe de la Luftwaffe')), L(P+'himmler.jpg', 'se marcharon', fy=0.3, who=who('Heinrich Himmler', 'Jefe de las SS'))], {'side': 'right'}),
 16: ([L(P+'hitler.jpg', fy=0.15, who=HITLER)], {'side': 'right'}),
 17: ([L(P+'goring.jpg', fy=0.3, who=who('Hermann Göring', 'Destituido el 23 de abril'))], {'side': 'right'}),
 18: ([L(P+'speer.jpg', 'albert speer', fy=0.3, who=who('Albert Speer', 'Ministro de Armamento'))], {'side': 'right'}),
 19: ([L(C+'c_bombardeo.mp4', cap='Bombardeo'+BR), L(I+'torgau.jpg', 'torgau', cap='Soldados estadounidenses y soviéticos en el Elba, abril de 1945 (NARA)'), L(C+'w_torgau.mp4', 'partida en dos', cap='El encuentro en el Elba'+WE)], {'shade': True}),
 20: ([L(C+'k_polvo.mp4', clipStart=2), L(C+'w_torgau.mp4', 'abrir un pasillo', clipStart=9)], {'shade': True}),
 21: ([L(C+'c_color2.mp4', cap='Berlín, 1945 (película en color)'), L(C+'s_escombros2.mp4', 'sin agua corriente', clipStart=6, cap='Mujeres entre los escombros'+B45)], {'shade': True}),
 22: ([L(C+'lucha_casas.mp4', cap='Combate casa por casa'+BR), L(C+'k_carros.mp4', 'disparaban desde los tejados', cap='Carros soviéticos'+BR)], {'shade': True}),
 23: ([L(C+'c_color3.mp4', cap='Berlín, 1945 (película en color)')], {'shade': True}),
 24: ([L(C+'columna_humo.mp4', cap='Humo sobre la ciudad'+BR)], {'shade': True}),
 25: ([L(I+'cancilleria.jpg', cap='Jardín de la Cancillería en ruinas, 1945 (Bundesarchiv)'), L(C+'s_vuelo2.mp4', 'hasta el final', clipStart=9)], {'shade': True}),
 26: ([L(I+'cancilleria2.jpg', fx=0.3), L(C+'c_color4.mp4', 'traudl junge', clipStart=5)], {'shade': True}),
 27: ([L(P+'himmler.jpg', 'himmler', fy=0.3, who=who('Heinrich Himmler', 'Negoció a espaldas de Hitler'))], {'side': 'right'}),
 28: ([L(C+'c_color3.mp4', clipStart=8)], {'shade': True}),
 29: ([L(I+'cancilleria.jpg', fx=0.6), L(P+'hitler.jpg', 'dicto su testamento', fy=0.15)], {'shade': True}),
 30: ([L(C+'s_vuelo2.mp4', clipStart=2)], {'shade': True}),
 31: ([L(C+'c_color2.mp4', clipStart=9)], {'shade': True}),
 32: ([L(I+'cancilleria2.jpg', fx=0.7), L(C+'s_reichstag2.mp4', 'se disparo', clipStart=9)], {'shade': True}),
 33: ([L(I+'cancilleria.jpg', cap='El jardín de la Cancillería, donde quemaron los cuerpos (Bundesarchiv)')], {'shade': True}),
 34: ([L(I+'reichstag.jpg', cap='El Reichstag en ruinas, junio de 1945 (IWM)'), L(C+'s_reichstag.mp4', 'planta por planta', clipStart=4, cap='El Reichstag'+B45), L(C+'s_reichstag2.mp4', 'una bandera roja', clipStart=6)], {'shade': True}),
 35: ([L(C+'s_reichstag2.mp4', clipStart=3)], {'shade': True}),
 36: ([L(P+'goebbels.jpg', 'joseph goebbels', fy=0.2, who=who('Joseph Goebbels', 'Ministro de Propaganda')), L(P+'chuikov.jpg', 'intento negociar', fy=0.25, who=who('Vasili Chuikov', 'General soviético'))], {'side': 'right'}),
 37: ([L(C+'s_vuelo2.mp4', clipStart=4), L(C+'s_brandeburgo.mp4', 'martin bormann', clipStart=4)], {'shade': True}),
 38: ([L(C+'s_vuelo.mp4', clipStart=10)], {'shade': True}),
 39: ([L(I+'weidling.jpg', fy=0.3, who=who('Helmuth Weidling', 'Comandante de la defensa de Berlín')), L(C+'s_brandeburgo2.mp4', 'altavoces sovieticos', cap='La puerta de Brandeburgo'+B45)], {'side': 'right'}),
 40: ([L(I+'karlshorst.jpg', cap='Karlshorst, 8 de mayo de 1945: la rendición (Bundesarchiv)'), L(I+'karlshorst2.jpg', 'ante zhukov', cap='Zhúkov y Keitel en la firma (Bundesarchiv)'), L(C+'w_celebracion.mp4', 'ya era 9 de mayo', cap='Celebración del fin de la guerra'+WE)], {'shade': True}),
 41: ([L(C+'c_color4.mp4', cap='Berlín, 1945 (película en color)'), L(C+'s_vuelo2.mp4', 'decenas de miles de civiles', clipStart=6)], {'shade': True}),
 42: ([L(C+'s_escombros2.mp4', clipStart=4)], {'shade': True}),
 43: ([L(C+'s_escombros.mp4', cap='«Mujeres de los escombros»'+B45), L(C+'s_escombros2.mp4', 'mujeres de los escombros')], {'shade': True}),
 44: ([L(C+'s_brandeburgo.mp4', clipStart=6), L(C+'w_firma.mp4', 'potsdam')], {'shade': True}),
 45: ([L(I+'cancilleria.jpg', fx=0.4), L(C+'s_vuelo.mp4', 'por los dientes', clipStart=3)], {'shade': True}),
 46: ([L(C+'w_firma2.mp4', cap='La rendición alemana'+WE)], {'shade': True}),
 47: ([L(C+'c_color1.mp4', clipStart=3)], {'shade': True}),
 48: ([L(I+'cancilleria2.jpg', fx=0.5), L(I+'hoy.jpg', 'un aparcamiento', cap='El lugar del búnker, hoy (Richard Mortel)')], {'shade': True}),
 49: ([L(I+'hoy.jpg', fx=0.6)], {'shade': True}),
 50: ([L(C+'s_reichstag.mp4', clipStart=9), L(I+'pintadas.jpg', 'las pintadas', cap='Pintadas soviéticas en el Reichstag, junio de 1945 (IWM)')], {'shade': True}),
 51: ([L(C+'w_esvastica.mp4', cap='Los aliados vuelan la esvástica del estadio nazi de Núremberg, abril de 1945'+WE), L(C+'c_color3.mp4', 'duro doce', clipStart=6)], {'shade': True}),
 52: ([L(C+'c_color1.mp4', clipStart=6)], {'shade': True}),
 53: ([L(C+'s_vuelo2.mp4', clipStart=3)], {'shade': True}),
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
