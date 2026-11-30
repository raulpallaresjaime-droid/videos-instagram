# Imágenes y clips del capítulo 23 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: noticiarios y filmaciones del Ejército de EE. UU. del juicio (dominio público, copias en Wikimedia Commons).
# Norma: NUNCA fotos ni planos de los ejecutados, de cadáveres ni de las horcas.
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
GU = ' · noticiario «21 Nazi Chiefs Guilty» (Universal, 1946)'
FI = ' · últimas palabras de los acusados, agosto de 1946 (Ejército de EE. UU.)'
TR = ' · traductores en Núremberg, 1946 (Ejército de EE. UU.)'
KA = ' · juicio de Núremberg, diciembre de 1945 (Ejército de EE. UU.)'
BX = ' · declaración de Francisco Boix, enero de 1946 (Ejército de EE. UU.)'
GOR = who('Hermann Göring', 'Número dos del régimen nazi')
HESS = who('Rudolf Hess', 'Lugarteniente de Hitler')

M = {
 0: ([L(C+'g_palacio.mp4', cap='Núremberg, octubre de 1946'+GU), L(I+'palacio.jpg', 'uno a uno', cap='El Palacio de Justicia de Núremberg, noviembre de 1945 (Ejército de EE. UU.)'), L(C+'g_acusados.mp4', 'sus cuerpos', cap='Los acusados en el banquillo'+GU)], {'shade': True}),
 1: ([L(C+'f_sala.mp4', cap='La sala 600 del Palacio de Justicia'+FI), L(I+'acusados.jpg', 'que se dijo', cap='Göring, Hess, Ribbentrop y Keitel en el banquillo (Bundesarchiv)')], {'shade': True}),
 2: ([L(I+'potsdam.jpg', cap='Churchill, Truman y Stalin en Potsdam, julio de 1945 (NARA)'), L(P+'churchill.jpg', 'churchill', fy=0.2, who=who('Winston Churchill', 'Primer ministro británico'))], {'side': 'right'}),
 3: ([L(C+'k_fiscal.mp4', cap='La fiscalía presenta pruebas'+KA), L(C+'g_abogados.mp4', 'abogados defensores', cap='Abogados defensores'+GU)], {'shade': True}),
 4: ([L(I+'sala.jpg', cap='La sala del Tribunal Militar Internacional (NARA)'), L(C+'g_jueces.mp4', 'crimenes de guerra', cap='Los jueces del tribunal'+GU)], {'shade': True}),
 5: ([L(I+'palacio.jpg'), L(C+'g_palacio.mp4', 'la ciudad de los grandes congresos', clipStart=3)], {'shade': True}),
 6: ([L(I+'acusados3.jpg', cap='Los acusados en el banquillo (Ejército de EE. UU.)'), L(I+'ley.jpg', 'robert ley', fy=0.2, who=who('Robert Ley', 'Jefe del Frente del Trabajo')), L(I+'bormann.jpg', 'martin bormann', fy=0.2, who=who('Martin Bormann', 'Secretario de Hitler · juzgado en ausencia'))], {'side': 'right'}),
 7: ([L(C+'g_goring.mp4', cap='Hermann Göring y Rudolf Hess en el banquillo'+GU), L(P+'goring.jpg', 'hermann goring', fy=0.2, who=GOR), L(I+'ribbentrop.jpg', 'joachim von ribbentrop', fy=0.2, who=who('Joachim von Ribbentrop', 'Ministro de Exteriores')), L(C+'g_acusados3.mp4', 'keitel y jodl', cap='Los acusados'+GU)], {'shade': True}),
 8: ([L(I+'hess_celda.jpg', cap='Rudolf Hess en la prisión de Núremberg (Ejército de EE. UU.)'), L(C+'k_goring.mp4', 'goring saco', cap='Göring en la sala'+KA)], {'side': 'right'}),
 9: ([L(I+'speer_celda.jpg', cap='Albert Speer en su celda de Núremberg, 1945 (Ejército de EE. UU.)'), L(I+'ribbentrop.jpg', 'las luces', cap='Ribbentrop en su celda, 1945 (Ejército de EE. UU.)')], {'side': 'right'}),
 10: ([L(I+'hess_celda.jpg', fy=0.2, who=HESS), L(C+'g_goring2.mp4', 'el 30 de noviembre', cap='Göring y Hess en el banquillo'+GU)], {'side': 'right'}),
 11: ([L(C+'f_sala2.mp4', cap='La sala 600'+FI), L(C+'t_traductora.mp4', 'se traducia', cap='Una intérprete'+TR), L(C+'t_cabina.mp4', 'la primera vez', cap='Las cabinas de traducción'+TR)], {'shade': True}),
 12: ([L(I+'jackson.jpg', fy=0.2, who=who('Robert H. Jackson', 'Fiscal jefe de Estados Unidos'))], {'side': 'right'}),
 13: ([L(C+'g_banquillo.mp4', cap='El banquillo de los acusados'+GU), L(C+'k_acusados.mp4', 'toneladas de documentos', cap='Los acusados'+KA)], {'shade': True}),
 14: ([L(C+'k_sala.mp4', cap='La sala del tribunal'+KA), L(C+'g_acusados3.mp4', 'apartaron la vista', clipStart=2)], {'shade': True}),
 15: ([L(C+'m_tribunal.mp4', cap='La sala durante el testimonio de Boix'+BX), L(C+'boix_estrado.mp4', 'francisco boix', who=who('Francisco Boix', 'Fotógrafo español, preso en Mauthausen')), L(C+'boix_estrado2.mp4', 'sirvieron como prueba', cap='Francisco Boix declara'+BX)], {'shade': True}),
 16: ([L(I+'vaillant.jpg', fy=0.2, who=who('Marie-Claude Vaillant-Couturier', 'Superviviente de Auschwitz')), L(C+'m_tribunal2.mp4', 'al terminar', cap='La sala del tribunal'+BX)], {'side': 'right'}),
 17: ([L(P+'ohlendorf.jpg', fy=0.2, who=who('Otto Ohlendorf', 'Jefe del Einsatzgruppe D'))], {'side': 'right'}),
 18: ([L(P+'hoss_juicio.jpg', fy=0.2, who=who('Rudolf Höss', 'Excomandante de Auschwitz'))], {'side': 'right'}),
 19: ([L(C+'f_habla.mp4', cap='Un acusado toma la palabra'+FI), L(C+'g_publico.mp4', 'mas tarde', cap='Público y prensa en la sala'+GU)], {'shade': True}),
 20: ([L(I+'donitz.jpg', fy=0.2, who=who('Karl Dönitz', 'Almirante · sucesor de Hitler')), L(P+'nimitz.jpg', 'chester nimitz', fy=0.2, who=who('Chester Nimitz', 'Almirante de EE. UU.'))], {'side': 'right'}),
 21: ([L(C+'k_goring.mp4', clipStart=4), L(I+'maxwell.jpg', 'david maxwell fyfe', fy=0.2, who=who('David Maxwell Fyfe', 'Fiscal británico')), L(I+'goring_hess2.jpg', 'que conocia', cap='Göring y Hess en el juicio (Nationaal Archief)')], {'side': 'right'}),
 22: ([L(P+'speer.jpg', fy=0.2, who=who('Albert Speer', 'Ministro de Armamento')), L(C+'f_habla2.mp4', 'decadas despues', cap='Últimas palabras de los acusados'+FI)], {'side': 'right'}),
 23: ([L(C+'g_jueces.mp4', cap='El tribunal lee la sentencia'+GU), L(C+'g_acusados.mp4', 'doce acusados', clipStart=3), L(C+'g_sovieticos.mp4', 'tres fueron absueltos', cap='Los jueces soviéticos'+GU)], {'shade': True}),
 24: ([L(I+'acusados2.jpg', cap='Los acusados en el banquillo (Bundesarchiv)'), L(C+'g_goring2.mp4', 'cadena perpetua', clipStart=4)], {'shade': True}),
 25: ([L(I+'schacht.jpg', fy=0.2, who=who('Hjalmar Schacht', 'Banquero · absuelto')), L(C+'g_sovieticos.mp4', 'el juez sovietico', clipStart=4)], {'side': 'right'}),
 26: ([L(C+'f_habla3.mp4', cap='Últimas palabras de los acusados'+FI), L(I+'acusados.jpg', 'el tribunal se nego', zoom=1.2, fy=0.4)], {'shade': True}),
 27: ([L(I+'palacio.jpg', zoom=1.15), L(P+'goring.jpg', 'la celda de goring', fy=0.2, who=GOR)], {'side': 'right'}),
 28: ([L(I+'goring_hess.jpg', cap='Göring, Dönitz y Hess conversan en el banquillo (Ejército de EE. UU.)'), L(C+'g_goring.mp4', 'en 2005', clipStart=5)], {'shade': True}),
 29: ([L(I+'palacio.jpg', fy=0.3), L(I+'ribbentrop.jpg', 'ribbentrop', fy=0.2, who=who('Joachim von Ribbentrop', 'El primero en ser ejecutado'))], {'side': 'right'}),
 30: ([L(I+'streicher.jpg', 'julius streicher', fy=0.2, who=who('Julius Streicher', 'Editor de «Der Stürmer»'))], {'side': 'right'}),
 31: ([L(I+'palacio.jpg', zoom=1.3, fy=0.4)], {'shade': True}),
 32: ([L(C+'g_publico.mp4', clipStart=4), L(C+'s_vuelo.mp4', 'la ciudad dormia', cap='Una ciudad alemana en ruinas, 1945 (Ejército de EE. UU.)')], {'shade': True}),
 33: ([L(C+'f_final.mp4', cap='La sala 600, agosto de 1946'+FI)], {'shade': True}),
 34: ([L(C+'g_palacio.mp4', clipStart=5), L(I+'munich.jpg', 'su destino era munich', fy=0.4, cap='Ostfriedhof de Múnich, sala del crematorio (foto actual)')], {'shade': True}),
 35: ([L(I+'munich.jpg', cap='Ostfriedhof de Múnich (foto actual)'), L(I+'palacio.jpg', 'las cuatro potencias', zoom=1.2)], {'shade': True}),
 36: ([L(I+'isar.jpg', cap='El río Isar a su paso por Múnich (foto actual)'), L(I+'isar.jpg', 'ninguna tumba', zoom=1.3)], {'shade': True}),
 37: ([L(P+'himmler.jpg', fy=0.2, who=who('Heinrich Himmler', 'Jefe de las SS')), L(P+'eichmann.jpg', 'adolf eichmann', fy=0.2, who=who('Adolf Eichmann', 'Ahorcado en Israel en 1962'))], {'side': 'right'}),
 38: ([L(I+'spandau.jpg', cap='La prisión de Spandau, 1951 (Ejército de EE. UU.)'), L(I+'hess_celda.jpg', 'su unico preso', fy=0.2, who=HESS)], {'side': 'right'}),
 39: ([L(I+'spandau2.jpg', cap='La prisión de Spandau, 1983'), L(I+'wunsiedel.jpg', 'wunsiedel', cap='Wunsiedel (Baviera), foto actual')], {'shade': True}),
 40: ([L(I+'wunsiedel.jpg', zoom=1.2)], {'shade': True}),
 41: ([L(I+'bormann.jpg', fy=0.2, who=who('Martin Bormann', 'Condenado a muerte en ausencia')), L(C+'s_escombros.mp4', 'en 1972', cap='Berlín en ruinas, 1945 (Ejército de EE. UU.)')], {'side': 'right'}),
 42: ([L(I+'isar.jpg', fy=0.7)], {'shade': True}),
 43: ([L(I+'palacio.jpg', fy=0.6, zoom=1.1)], {'shade': True}),
 44: ([L(C+'f_habla4.mp4', cap='La sala 600'+FI), L(C+'t_cabina2.mp4', 'medicos, jueces', cap='Las cabinas de traducción'+TR)], {'shade': True}),
 45: ([L(C+'t_trad3.mp4', cap='Intérpretes en Núremberg'+TR), L(C+'k_acusados.mp4', 'nunca fueron juzgados', clipStart=5)], {'shade': True}),
 46: ([L(C+'f_sala.mp4', clipStart=6), L(I+'cpi.jpg', 'la corte penal internacional', cap='La Corte Penal Internacional, La Haya')], {'shade': True}),
 47: ([L(I+'memorium.jpg', cap='La sala 600 hoy (Memorium Nürnberger Prozesse)')], {'shade': True}),
 48: ([L(C+'t_trad4.mp4', cap='Intérpretes'+TR), L(C+'k_sala.mp4', 'pero por primera vez', clipStart=5)], {'shade': True}),
 49: ([L(I+'memorium.jpg', zoom=1.2)], {'shade': True}),
 50: ([L(C+'f_final.mp4', clipStart=6)], {'shade': True}),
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
