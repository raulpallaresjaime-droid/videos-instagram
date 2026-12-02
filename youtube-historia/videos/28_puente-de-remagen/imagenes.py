# Imágenes y clips del capítulo 28 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «The True Glory» (1945) y la película del 291.º Batallón de Ingenieros en Remagen (US Army, NARA), dominio público.
# Nada de heridos en camilla ni cadáveres (se descartan los últimos segundos de la película del 291.º).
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
R291 = ' · 291.º Batallón de Ingenieros, marzo de 1945 (US Army)'
SC = ' (US Army)'
TIMM = who('Karl Timmermann', 'Teniente · compañía A, 27.º Batallón')

M = {
 0: ([L(C+'re_puente.mp4', cap='El puente de Remagen'+TG), L(I+'puente2.jpg', 'todos los puentes', cap='El puente Ludendorff visto desde la Erpeler Ley, 1945'+SC), L(C+'re_niebla.mp4', 'y sigue en pie')], {'shade': True}),
 1: ([L(C+'re_cruce.mp4', cap='Vehículos cruzando el puente'+TG), L(I+'timmermann.jpg', 'un teniente', fy=0.2, who=TIMM)], {'shade': True}),
 2: ([L(C+'re_aerea.mp4', cap='El Rin desde el aire'+TG), L(C+'re_vista.mp4', 'la frontera natural', cap='El valle del Rin'+TG)], {'shade': True}),
 3: ([L(C+'re_lanchas.mp4', cap='Preparativos para cruzar el Rin'+TG), L(C+'re_anfibio.mp4', 'muchisimas vidas', cap='Vehículos anfibios'+TG)], {'shade': True}),
 4: ([L(C+'re_colonia.mp4', cap='Colonia, marzo de 1945'+TG), L(C+'c_colonia.mp4', 'volaban los puentes', cap='Combates en Colonia, marzo de 1945'+TG)], {'shade': True}),
 5: ([L(P+'hitler.jpg', fy=0.15, who=who('Adolf Hitler', 'Führer de Alemania'))], {'side': 'right'}),
 6: ([L(I+'puente.jpg', cap='El puente Ludendorff, marzo de 1945'+SC), L(C+'re_niebla.mp4', 'hasta el ultimo segundo', clipStart=2)], {'shade': True}),
 7: ([L(I+'puente.jpg', zoom=1.2, fx=0.6), L(C+'re_puente.mp4', 'puente ludendorff', clipStart=4)], {'shade': True}),
 8: ([L(I+'torres_hoy.jpg', cap='Las torres del puente (foto actual)'), L(I+'puente2.jpg', 'la erpeler ley', zoom=1.2)], {'shade': True}),
 9: ([L(C+'re_torres.mp4', cap='Las torres del puente'+TG) if False else L(C+'re_cruce.mp4', clipStart=4), L(I+'puente_antes.jpg', 'un gran crater', cap='El tablero del puente, marzo de 1945 (NARA)')], {'shade': True}),
 10: ([L(I+'soldados_alemanes.jpg', cap='Soldados alemanes muy jóvenes, 1944 (Bundesarchiv)'), L(C+'re_prisioneros.mp4', 'faltaban explosivos', cap='Soldados alemanes'+TG)], {'shade': True}),
 11: ([L(C+'re_avance.mp4', clipStart=4), L(I+'puente2.jpg', 'cientos de civiles', zoom=1.3, fx=0.7)], {'shade': True}),
 12: ([L(I+'puente.jpg', fy=0.4, zoom=1.3), L(C+'re_soldado.mp4', 'hans scheller', cap='El puente en marzo de 1945'+TG)], {'shade': True}),
 13: ([L(C+'r_camiones.mp4', cap='Columnas estadounidenses hacia el Rin'+R291), L(C+'c_campo.mp4', 'el puente seguia alli', cap='Infantería y tanques estadounidenses hacia el Rin'+TG)], {'shade': True}),
 14: ([L(C+'c_prismaticos.mp4', cap='Un oficial estadounidense observa'+TG), L(C+'re_soldados.mp4', 'habia que intentarlo', cap='Soldados estadounidenses'+TG)], {'shade': True}),
 15: ([L(I+'timmermann.jpg', fy=0.2, who=TIMM)], {'side': 'right'}),
 16: ([L(I+'timmermann.jpg', fy=0.25, zoom=1.2), L(C+'re_caras.mp4', 'pais donde nacio', cap='Soldados estadounidenses en el Rin'+TG)], {'side': 'right'}),
 17: ([L(C+'re_soldados.mp4', clipStart=2), L(C+'c_humo.mp4', 'una gran explosion')], {'shade': True}),
 18: ([L(I+'puente_antes.jpg', zoom=1.2), L(C+'re_niebla.mp4', 'encender la mecha', clipStart=1)], {'shade': True}),
 19: ([L(C+'re_puente.mp4', clipStart=2), L(I+'puente_antes.jpg', 'danado', cap='El puente dañado, marzo de 1945 (NARA)')], {'shade': True}),
 20: ([L(I+'puente.jpg', zoom=1.4, fx=0.3), L(C+'re_cruce.mp4', 'cruzar corriendo', clipStart=2)], {'shade': True}),
 21: ([L(C+'re_soldado.mp4', clipStart=1), L(C+'re_cruce.mp4', 'cortando a toda prisa', clipStart=6)], {'shade': True}),
 22: ([L(C+'re_caras.mp4', clipStart=3), L(I+'torres_hoy.jpg', 'subieron a las torres', zoom=1.3)], {'shade': True}),
 23: ([L(C+'re_cruce.mp4', cap='Vehículos cruzando el puente de Remagen'+TG)], {'shade': True}),
 24: ([L(C+'re_cartel.mp4', cap='El cartel de la torre: «Cruce el Rin sin mojarse los pies»'+TG)], {'shade': True}),
 25: ([L(I+'bradley.jpg', fy=0.2, cap='El general Omar Bradley (US Army)'), L(I+'eisenhower.jpg', 'eisenhower ordeno', fy=0.2, who=who('Dwight D. Eisenhower', 'Comandante supremo aliado'))], {'side': 'right'}),
 26: ([L(I+'cartel.jpg', cap='«La cabeza de puente de Remagen», cartel del ejército de EE. UU.'), L(C+'re_avance.mp4', 'demasiado buena', clipStart=6)], {'shade': True}),
 27: ([L(I+'eisenhower.jpg', fy=0.2, zoom=1.2), L(C+'re_cruce.mp4', 'desde napoleon', clipStart=8)], {'side': 'right'}),
 28: ([L(I+'prisioneros_alemanes.jpg', cap='Prisioneros alemanes en las Ardenas, 1944-1945 (Bundesarchiv)'), L(C+'p_grupo.mp4', 'tuvo que explicar', cap='Prisioneros alemanes'+TG)], {'shade': True}),
 29: ([L(P+'hitler.jpg', fy=0.15, zoom=1.2), L(C+'re_prisioneros.mp4', 'cuatro de ellos', clipStart=3)], {'side': 'right'}),
 30: ([L(C+'c_ruinas.mp4', cap='Ruinas en Renania, marzo de 1945'+TG), L(I+'puente.jpg', 'la culpa nunca era suya', fy=0.6)], {'shade': True}),
 31: ([L(I+'kesselring.jpg', fy=0.2, who=who('Albert Kesselring', 'Nuevo jefe alemán en el oeste'))], {'side': 'right'}),
 32: ([L(I+'bombas.jpg', cap='Bombas alemanas junto al puente'+SC), L(C+'r_explosion.mp4', 'la artilleria', cap='Un camión alcanzado en Remagen'+R291)], {'shade': True}),
 33: ([L(C+'c_bandera.mp4', cap='Banderas blancas en un pueblo alemán, 1945'+TG), L(C+'c_tanque.mp4', 'quedaron destrozados')], {'shade': True}),
 34: ([L(C+'r_ametralladora.mp4', clipStart=2), L(I+'ceremonia.jpg', 'decenas de aviones', cap='Ceremonia de condecoraciones en la cabeza de puente, 24 de marzo de 1945'+SC)], {'shade': True}),
 35: ([L(C+'re_lanchas.mp4', clipStart=4), L(C+'re_vista.mp4', 'los capturaron', clipStart=2)], {'shade': True}),
 36: ([L(C+'v_despegue.mp4', cap='Lanzamiento de un cohete V-2 (película de EE. UU., 1947)'), L(C+'v_estela.mp4', 'ninguno lo alcanzo', cap='Un V-2 en vuelo')], {'shade': True}),
 37: ([L(C+'r_pontones.mp4', cap='Ingenieros tendiendo un puente de pontones'+R291), L(C+'r_trabajo.mp4', 'por si acababa cayendo', cap='Puente de pontones sobre el Rin'+R291), L(C+'r_martillo.mp4', 'cayendo')], {'shade': True}),
 38: ([L(I+'hundido.jpg', cap='El puente de Remagen tras derrumbarse, 17 de marzo de 1945'+SC)], {'shade': True}),
 39: ([L(I+'hundido.jpg', zoom=1.3, fx=0.6), L(C+'re_vista.mp4', 'no aguanto mas')], {'shade': True}),
 40: ([L(C+'r_trabajo.mp4', clipStart=4), L(C+'re_pontones.mp4', 'decenas de miles', cap='Un puente de pontones sobre el Rin'+TG)], {'shade': True}),
 41: ([L(C+'t_tanques.mp4', cap='Tanques aliados al este del Rin'+TG), L(C+'re_lanchas.mp4', 'miles de paracaidistas', clipStart=6)], {'shade': True}),
 42: ([L(P+'hitler.jpg', fy=0.15, who=who('Adolf Hitler', '19 de marzo: la orden Nerón')), L(C+'re_colonia.mp4', 'puentes, fabricas', clipStart=3)], {'side': 'right'}),
 43: ([L(P+'speer.jpg', fy=0.2, who=who('Albert Speer', 'Ministro de Armamento'))], {'side': 'right'}),
 44: ([L(C+'p_masa.mp4', cap='Soldados alemanes se rinden en masa, 1945'+TG), L(C+'p_columna.mp4', 'mas de 300.000')], {'shade': True}),
 45: ([L(C+'w_torgau.mp4', cap='Encuentro en Torgau, 25 de abril de 1945 («The War Ends in Europe»)'), L(I+'torgau.jpg', 'alemania quedaba partida', cap='Soldados estadounidenses y soviéticos en Torgau (NARA)')], {'shade': True}),
 46: ([L(C+'t_columna.mp4', cap='Columna de tanques aliados, primavera de 1945'+TG), L(C+'re_pontones.mp4', 'desequilibro', clipStart=4)], {'shade': True}),
 47: ([L(I+'timmermann.jpg', fy=0.2, who=who('Karl Timmermann', 'Muere en 1951, con 29 años'))], {'side': 'right'}),
 48: ([L(C+'p_alambrada.mp4', cap='Prisioneros alemanes tras una alambrada, 1945'+TG)], {'shade': True}),
 49: ([L(I+'torres_hoy.jpg', cap='Las torres del puente Ludendorff (foto actual)')], {'shade': True}),
 50: ([L(I+'museo.jpg', cap='El Museo de la Paz de Remagen (foto actual)')], {'shade': True}),
 51: ([L(I+'puente2.jpg', zoom=1.3, fy=0.4), L(C+'re_tanque.mp4', 'los tanques sovieticos') if False else L(C+'re_cruce.mp4', 'los tanques sovieticos', clipStart=3)], {'shade': True}),
 52: ([L(C+'re_soldado.mp4'), L(I+'timmermann.jpg', 'un teniente de 22 anos', fy=0.2)], {'shade': True}),
 53: ([L(I+'torres_hoy.jpg', zoom=1.2)], {'shade': True}),
 54: ([L(C+'re_puente.mp4', clipStart=6)], {'shade': True}),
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
