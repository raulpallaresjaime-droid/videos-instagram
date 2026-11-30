# Imágenes y clips del capítulo 20 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «Why We Fight» (US War Department, 1942-1945) y noticiarios de Núremberg; dominio público.
# Nada explícito: ni fusilamientos ni cadáveres.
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

WWF = ' · «Why We Fight» (1942-1945)'
HITLER = who('Adolf Hitler', 'Führer de Alemania')
HIMMLER = who('Heinrich Himmler', 'Jefe de las SS')

M = {
 0: ([L(I+'germania.jpg', cap='Maqueta de Germania, la nueva Berlín de Hitler y Speer'), L(C+'p_desfile.mp4', 'millones de eslavos', cap='Desfile nazi'+WWF), L(C+'d_papeles.mp4', 'por escrito', cap='Documentos'+WWF)], {'shade': True}),
 1: ([L(C+'n_escritorio.mp4', cap='Oficinas del Reich'+WWF), L(C+'d_mapa_hombres.mp4', 'los propios nazis', cap='Planes sobre un mapa'+WWF)], {'shade': True}),
 2: ([L(C+'d_despacho.mp4', cap='Despachos del Reich'+WWF), L(C+'varsovia_calle.mp4', 'ya habian empezado', cap='Varsovia, 1939'+WWF)], {'shade': True}),
 3: ([L(C+'p_rally.mp4', cap='Concentración nazi'+WWF), L(C+'w_cita.mp4', 'espacio vital', cap='Una cita de Hitler en «Why We Fight»'), L(C+'k_trigo.mp4', 'tierras en el este', cap='Campos del este'+WWF)], {'shade': True}),
 4: ([L(C+'k_campesino.mp4', cap='Un campesino ruso'+WWF), L(P+'hitler.jpg', 'hitler comparaba', fy=0.25, who=HITLER)], {'shade': True}),
 5: ([L(C+'c_mapa_41_43.mp4', cap='El frente del este'+WWF), L(C+'n_ss_mapa.mp4', 'todo lo que quedara', cap='Mandos alemanes ante un mapa'+WWF)], {'shade': True}),
 6: ([L(I+'generalplan3.jpg', cap='Himmler en la exposición «Planificación y construcción en el Este», 1941'), L(I+'generalplan4.jpg', 'generalplan ost', cap='Himmler ante una maqueta de colonización, 1941')], {'shade': True}),
 7: ([L(I+'mapa_colonos.jpg', cap='Mapa nazi de «planificación de asentamientos»'), L(C+'d_refugiados.mp4', 'mas de 30 millones', cap='Civiles expulsados'+WWF)], {'shade': True}),
 8: ([L(C+'varsovia_calle.mp4', clipStart=4, cap='Polonia, 1939'+WWF), L(C+'civiles_huyen.mp4', 'entre el 80 y el 85', cap='Civiles polacos'+WWF)], {'shade': True}),
 9: ([L(C+'d_refugiados2.mp4', cap='Refugiados'+WWF), L(C+'d_anciano.mp4', 'decenas de millones de vidas', cap='Un anciano'+WWF)], {'shade': True}),
 10: ([L(I+'colonos.jpg', cap='Colonos alemanes llegan a la Polonia ocupada, 1940'), L(I+'colonos3.jpg', 'campesinos soldado', cap='Colonos alemanes en camino')], {'shade': True}),
 11: ([L(C+'k_trigo.mp4', clipStart=5), L(C+'presa_dnieper.mp4', 'por una autopista', cap='Ucrania'+WWF)], {'shade': True}),
 12: ([L(P+'himmler.jpg', fy=0.3, who=HIMMLER), L(C+'p_escuela.mp4', 'contar hasta 500', cap='Una escuela'+WWF)], {'side': 'right'}),
 13: ([L(I+'bormann.jpg', 'martin bormann', fy=0.3, who=who('Martin Bormann', 'Secretario de Hitler')), L(C+'d_madre_nino.mp4', 'pocos hijos', cap='Una madre y su hijo'+WWF)], {'shade': True}),
 14: ([L(I+'generalplan3.jpg', 'cientificos'), L(C+'n_firma.mp4', 'en 2006')], {'shade': True}),
 15: ([L(C+'d_refugiados.mp4', clipStart=4), L(C+'d_nina.mp4', 'miles de ninos', cap='Una niña refugiada'+WWF)], {'shade': True}),
 16: ([L(C+'p_ninos.mp4', cap='Niños alemanes'+WWF), L(C+'w_juventud.mp4', 'nunca supieron', cap='Niños alemanes cantando'+WWF)], {'shade': True}),
 17: ([L(C+'b_campesinos.mp4', cap='Campesinos ucranianos'+WWF), L(C+'b_tierra_quemada.mp4', 'saqueado', cap='Ucrania arrasada'+WWF)], {'shade': True}),
 18: ([L(I+'trabajo2.jpg', cap='Trabajadoras forzosas del este rumbo a Alemania (foto de propaganda alemana)'), L(C+'n_maletas.mp4', 'ost', cap='Deportados'+WWF)], {'shade': True}),
 19: ([L(C+'civiles_huyen.mp4', clipStart=3), L(C+'n_escritorio.mp4', 'un papel decidia', clipStart=4)], {'shade': True}),
 20: ([L(C+'k_trigo.mp4', clipStart=2, cap='Trigo de Ucrania'+WWF), L(C+'d_papeles.mp4', 'millones y millones', clipStart=4)], {'shade': True}),
 21: ([L(C+'p_darre.mp4', cap='Ministerio de Agricultura del Reich (Darré, jefe de Backe)'+WWF), L(C+'racion_pan.mp4', 'sin comida', cap='Ración de pan'+WWF)], {'shade': True}),
 22: ([L(C+'c_prisioneros.mp4', cap='Prisioneros'+WWF), L(C+'prisioneros_columna.mp4', 'de hambre y frio', cap='Columna de prisioneros'+WWF)], {'shade': True}),
 23: ([L(I+'halder.jpg', 'franz halder', fy=0.3, who=who('Franz Halder', 'Jefe del Estado Mayor del ejército')), L(I+'halder2.jpg', 'arrasarlas', cap='Halder ante un mapa')], {'side': 'right'}),
 24: ([L(C+'leningrado_calle.mp4', cap='Leningrado sitiada'+WWF), L(C+'leningrado_agua.mp4', 'de hambre', cap='Agua del río helado'+WWF)], {'shade': True}),
 25: ([L(C+'n_himmler.mp4', cap='Himmler'+WWF), L(C+'n_maletas.mp4', 'unos 11 millones', clipStart=4)], {'shade': True}),
 26: ([L(C+'w_mapa2.mp4', cap='Mapa animado de los planes del Eje'+WWF), L(C+'d_multitud.mp4', 'la lista estaba hecha')], {'shade': True}),
 27: ([L(C+'w_mapa2.mp4', 'madagascar', clipStart=6)], {'shade': True}),
 28: ([L(C+'d_generales_mapa.mp4', cap='Generales alemanes'+WWF)], {'shade': True}),
 29: ([L(P+'churchill.jpg', 'winston churchill', fy=0.3, who=who('Winston Churchill', 'Primer ministro británico, n.º 1 de la lista')), L(C+'d_multitud.mp4', 'periodistas, sindicalistas', clipStart=2)], {'shade': True}),
 30: ([L(C+'d_multitud.mp4', clipStart=6), L(C+'d_refugiados2.mp4', 'en edad de luchar', clipStart=8)], {'shade': True}),
 31: ([L(P+'hitler.jpg', 'hitler queria', fy=0.25, who=HITLER)], {'side': 'right'}),
 32: ([L(C+'n_ss_mapa.mp4', clipStart=6, cap='Mandos alemanes'+WWF), L(C+'d_generales_mapa.mp4', 'operacion isabel', clipStart=8)], {'shade': True}),
 33: ([L(I+'himmler_franco.jpg', cap='Himmler con Franco en Madrid, octubre de 1940'), L(C+'w_mapa3.mp4', 'un pais satelite')], {'shade': True}),
 34: ([L(C+'w_mapa4.mp4', cap='Mapa animado de los planes alemanes'+WWF), L(C+'w_presupuesto.mp4', 'bombardero america', cap='El gasto militar alemán'+WWF)], {'shade': True}),
 35: ([L(C+'p_filas.mp4', clipStart=3), L(C+'d_generales_mapa.mp4', 'alsacia y lorena', clipStart=2)], {'shade': True}),
 36: ([L(P+'speer.jpg', 'albert speer', fy=0.3, who=who('Albert Speer', 'Arquitecto de Hitler')), L(I+'germania.jpg', 'germania')], {'side': 'right'}),
 37: ([L(I+'germania.jpg', cap='Maqueta de Germania: la gran avenida y la cúpula al fondo')], {'shade': True}),
 38: ([L(I+'mauthausen.jpg', cap='Cantera del campo de Mauthausen-Gusen'), L(I+'mauthausen2.jpg', 'republicanos espanoles', cap='Cantera de Mauthausen-Gusen')], {'shade': True}),
 39: ([L(I+'cilindro.jpg', cap='El «cuerpo de carga pesada» de Berlín, hoy')], {'shade': True}),
 40: ([L(C+'d_papeles.mp4', clipStart=2), L(C+'n_maletas.mp4', 'altaussee', clipStart=2)], {'shade': True}),
 41: ([L(C+'w_goebbels.mp4', cap='Goebbels, ministro de Propaganda'+WWF), L(C+'p_saludo.mp4', 'eutanasia', cap='Saludo nazi'+WWF)], {'shade': True}),
 42: ([L(P+'himmler.jpg', fy=0.3, who=HIMMLER), L(C+'p_filas.mp4', 'que la zanja se terminara', clipStart=6)], {'side': 'right'}),
 43: ([L(C+'w_desfile.mp4', cap='Desfile'+WWF), L(C+'d_refugiados2.mp4', 'a desaparecer', clipStart=4)], {'shade': True}),
 44: ([L(C+'k_aldea_arde.mp4', cap='Una aldea en llamas'+WWF), L(C+'k_refugiados.mp4', 'cientos de aldeas', cap='Civiles soviéticos'+WWF)], {'shade': True}),
 45: ([L(C+'a_via_tren.mp4', cap='La vía de Birkenau · película soviética de la liberación de Auschwitz (1945)'), L(C+'a_zapatos.mp4', 'no era una hipotesis', cap='Zapatos de las víctimas · película soviética (1945)')], {'shade': True}),
 46: ([L(C+'b_tierra_quemada.mp4', clipStart=4), L(C+'varsovia_calle.mp4', 'una sexta parte', clipStart=6)], {'shade': True}),
 47: ([L(C+'g_acusados.mp4', cap='Acusados en Núremberg · noticiario de EE. UU.'), L(C+'k_sala.mp4', 'catedratico en hannover')], {'shade': True}),
 48: ([L(C+'g_banquillo.mp4', cap='Núremberg · noticiario de EE. UU.'), L(P+'speer.jpg', 'albert speer', fy=0.3, who=who('Albert Speer', '20 años en la cárcel de Spandau'))], {'shade': True}),
 49: ([L(C+'w_mapa3.mp4', clipStart=5)], {'shade': True}),
 50: ([L(C+'d_papeles.mp4', clipStart=6)], {'shade': True}),
 51: ([L(C+'d_generales_mapa.mp4', clipStart=4)], {'shade': True}),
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
