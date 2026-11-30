# Imágenes y clips del capítulo 13 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Enfoque crítico: los desfiles y mítines vienen de «Why We Fight» (US War Department), que los mostraba para denunciar el régimen,
# y aquí siempre van con la explicación de la voz. Nada de cadáveres.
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
PW = ' · «Why We Fight: Prelude to War» (1942)'
NS = ' · «Why We Fight: The Nazis Strike» (1943)'
DC = ' · «Why We Fight: Divide and Conquer» (1943)'
UN = ' · Noticiario Universal'
AU = ' · Película soviética de la liberación de Auschwitz (1945)'
HIMMLER = who('Heinrich Himmler', 'Jefe de las SS (Reichsführer-SS)')
GRONING = who('Oskar Gröning', 'SS en Auschwitz, juzgado en 2015')

M = {
 0: ([L(C+'k_sala.mp4', t=0, cap='Una sala de justicia alemana: los juicios a nazis empezaron en Núremberg'+UN), L(I+'luneburg.jpg', 'se llama oskar groning', cap='Lüneburg: el edificio donde se juzgó a Gröning en 2015'),
      L(C+'a_maletas.mp4', 'contaba el dinero', cap='Maletas robadas a los deportados en Auschwitz'+AU)], {'shade': True}),
 1: ([L(C+'p_escuela.mp4', cap='Escolares alemanes en los años treinta'+PW), L(C+'p_filas.mp4', 'las ss por dentro', cap='Formaciones en un congreso del partido nazi'+PW)], {'shade': True}),
 2: ([L(C+'p_saludo.mp4', cap='Mitin nazi de los años veinte y treinta'+PW), L(I+'origen.jpg', 'en enero de 1929', cap='Himmler (centro) con Kurt Daluege y Ernst Röhm, 1933')], {'shade': True}),
 3: ([L(P+'himmler.jpg', 'himmler', fy=0.2, who=HIMMLER), L(C+'n_himmler.mp4', 'la raza', cap='Heinrich Himmler'+NS)], {'side': 'right'}),
 4: ([L(C+'p_negros.mp4', cap='Desfile de uniformados'+PW), L(C+'p_desfile.mp4', 'mas de 200.000', dark=True), L(C+'n_marcha.mp4', 'los campos de concentracion', dark=True)], {}),
 5: ([L(I+'rohm.jpg', cap='Ernst Röhm, jefe de las SA'), L(C+'p_orador.mp4', 'hombres de las ss', dark=True)], {'shade': True}),
 6: ([L(I+'origen.jpg', 'ernst rohm', cap='Röhm (derecha), con Himmler, meses antes de ser asesinado'), L(P+'hitler.jpg', 'matarian a quien el senalara', fy=0.25, who=who('Adolf Hitler', 'Ordenó la purga'))], {}),
 7: ([L(I+'documentos.jpg', cap='Documentos de ascendencia exigidos por el régimen'), L(C+'d_papeles.mp4', 'desde 1750', cap='Funcionarios revisando papeles'+DC)], {'shade': True}),
 8: ([L(C+'p_cascos.mp4', cap='Soldados alemanes'+PW), L(C+'p_desfile.mp4', 'algo superior', clipStart=4, cap='Desfile de uniformados'+PW)], {}),
 9: ([L(C+'p_darre.mp4', 'una oficina racial', cap='Walther Darré, jefe de la Oficina de Raza de las SS hasta 1938'+PW), L(I+'lebensborn.jpg', 'lebensborn', cap='Bautizo en un hogar Lebensborn'), L(I+'lebensborn2.jpg', 'racialmente valiosos', cap='Sala de bebés de un hogar Lebensborn')], {'shade': True}),
 10: ([L(C+'d_despacho.mp4', cap='Dirigentes y funcionarios del régimen'+DC), L(C+'d_oficiales.mp4', 'prestigio', cap='Oficiales'+DC)], {}),
 11: ([L(C+'p_calle.mp4', cap='Alemania en los años treinta'+PW), L(C+'p_filas.mp4', 'sus amigos ya estaban dentro', clipStart=2, cap='Congreso del partido nazi'+PW)], {'shade': True}),
 12: ([L(C+'p_calle.mp4', clipStart=3, cap='Alemania, años treinta'+PW), L(C+'p_cascos.mp4', 'la disciplina', clipStart=4, dark=True)], {'side': 'right'}),
 13: ([L(I+'escuela.jpg', cap='Clase en la escuela de oficiales de las SS de Bad Tölz'), L(C+'p_escuela.mp4', 'una lucha a muerte', clipStart=5, cap='El adoctrinamiento empezaba en la escuela'+PW), L(C+'p_orador.mp4', 'no personas', clipStart=3, cap='Un orador nazi'+PW)], {'shade': True}),
 14: ([L(C+'p_dibujo.mp4', cap='Un niño dibuja en una escuela alemana'+PW), L(C+'p_saludo.mp4', 'preparaba la mente', clipStart=4, dark=True)], {}),
 15: ([L(C+'p_rally.mp4', cap='Campamento juvenil nazi, 1935'+PW), L(C+'p_filas.mp4', 'obedecer sin preguntar', clipStart=5, dark=True)], {'shade': True}),
 16: ([L(C+'n_marcha.mp4', clipStart=4, dark=True), L(C+'p_cascos.mp4', 'la compasion', clipStart=7, dark=True)], {}),
 17: ([L(I+'dachau.jpg', cap='Guardias de las SS en Dachau, 1933'), L(P+'eicke.jpg', 'theodor eicke', fy=0.22, who=who('Theodor Eicke', 'Comandante de Dachau desde 1933')), L(C+'a_alambrada_pasillo.mp4', 'se copio en todos', cap='Alambradas de un campo'+AU)], {'shade': True}),
 18: ([L(I+'guardias.jpg', cap='Guardias de las SS en Dachau'), L(I+'dachau2.jpg', 'los vigilantes aprendian', cap='Presos de Dachau en trabajos forzados, 1933'), L(C+'a_sup_caras.mp4', 'gesto de humanidad', cap='Presos'+AU)], {'shade': True}),
 19: ([L(P+'hoss.jpg', 'rudolf hoss', fy=0.2, who=who('Rudolf Höss', 'Guardia en Dachau desde 1934; después, comandante de Auschwitz')), L(C+'a_via_tren.mp4', 'en sus memorias', dark=True)], {'side': 'right'}),
 20: ([L(I+'guardias.jpg', dark=True), L(I+'dachau.jpg', 'lo aprendido', dark=True)], {'shade': True}),
 21: ([L(C+'n_prisioneros.mp4', cap='Prisioneros de guerra en 1939-1940'+NS), L(C+'d_oficiales.mp4', '97 soldados britanicos', clipStart=5, dark=True)], {'shade': True}),
 22: ([L(I+'escuela2.jpg', cap='Clase en la escuela de oficiales de las SS de Bad Tölz'), L(C+'n_ss_mapa.mp4', 'tactica y mando', cap='Mandos alemanes ante un mapa'+NS)], {'shade': True}),
 23: ([L(I+'wewelsburg.jpg', cap='El castillo de Wewelsburg'), L(C+'a_alambrada_pasillo.mp4', 'presos de un campo', clipStart=3, cap='Alambradas de un campo'+AU)], {'shade': True}),
 24: ([L(C+'n_escritorio.mp4', cap='Una oficina'+NS), L(C+'a_barracones_vista.mp4', 'mano de obra gratuita', clipStart=5, cap='Barracones de un campo'+AU)], {'shade': True}),
 25: ([L(I+'guardianas.jpg', cap='Vigilantes de Bergen-Belsen detenidas por los británicos, 1945'), L(C+'a_sup_caras.mp4', 'un sueldo mejor', clipStart=5, dark=True)], {'shade': True}),
 26: ([L(C+'n_marcha.mp4', clipStart=3, cap='Tropas alemanas desfilando'+NS), L(C+'p_cascos.mp4', 'cientos de miles', clipStart=2, dark=True)], {'shade': True}),
 27: ([L(C+'n_prisioneros.mp4', clipStart=4, dark=True), L(I+'oradour2.jpg', 'los hechos dicen otra cosa', cap='Oradour-sur-Glane: la iglesia, hoy')], {}),
 28: ([L(I+'oradour.jpg', cap='Oradour-sur-Glane, conservado en ruinas desde 1944'), L(I+'oradour2.jpg', 'en la iglesia', dark=True)], {'shade': True}),
 29: ([L(C+'n_prisioneros.mp4', clipStart=2, dark=True), L(C+'p_cascos.mp4', 'mas de 80 soldados', clipStart=5, cap='Soldados alemanes'+PW)], {'shade': True}),
 30: ([L(C+'p_anciana.mp4', cap='Civiles de Europa del Este'+PW), L(C+'a_sup_caras.mp4', 'cientos de miles', clipStart=8, dark=True)], {'shade': True}),
 31: ([L(P+'ohlendorf.jpg', 'otto ohlendorf', fy=0.2, who=who('Otto Ohlendorf', 'Jefe del Einsatzgruppe D')), L(I+'ohlendorf_juicio.jpg', 'en su juicio', cap='Ohlendorf se declara inocente en el juicio de los Einsatzgruppen, 1947')], {'side': 'right'}),
 32: ([L(I+'juicio_eg.jpg', cap='Los jueces del juicio de los Einsatzgruppen, Núremberg 1947-1948'), L(C+'g_banquillo.mp4', '14 condenas', cap='Acusados nazis en Núremberg'+UN)], {'shade': True}),
 33: ([L(P+'himmler.jpg', 'himmler', fy=0.2, who=HIMMLER), L(C+'n_himmler.mp4', 'no paro la matanza', clipStart=3, dark=True)], {'side': 'right'}),
 34: ([L(C+'a_alambrada_pasillo.mp4', clipStart=4, cap='Alambradas de Auschwitz'+AU), L(C+'a_maletas.mp4', 'las victimas nunca importaron', clipStart=6, cap='Maletas de los deportados'+AU)], {'shade': True}),
 35: ([L(C+'p_calle.mp4', clipStart=5, dark=True), L(P+'browning.jpg', 'christopher browning', fy=0.25, who=who('Christopher Browning', 'Historiador, autor de «Aquellos hombres grises»'))], {}),
 36: ([L(C+'p_calle.mp4', clipStart=5, cap='Hombres corrientes'+PW), L(I+'batallon.jpg', 'gente corriente', dark=True)], {'shade': True}),
 37: ([L(I+'jozefow_panel.jpg', cap='Panel en el bosque de Józefów, lugar de la matanza'), L(I+'batallon.jpg', 'podia apartarse', cap='Monumento a las víctimas de Józefów')], {'shade': True}),
 38: ([L(I+'batallon.jpg', dark=True), L(C+'p_anciana.mp4', 'entre 1.300 y 1.500', clipStart=3, dark=True)], {}),
 39: ([L(C+'d_oficiales.mp4', clipStart=3, dark=True), L(C+'p_filas.mp4', 'la costumbre', clipStart=3, dark=True)], {'shade': True}),
 40: ([L(C+'k_fiscal.mp4', cap='Juicio de posguerra'+UN), L(C+'g_acusados.mp4', 'se podia decir que no', dark=True)], {}),
 41: ([L(P+'milgram.jpg', 'stanley milgram', fy=0.2, who=who('Stanley Milgram', 'Psicólogo, Universidad de Yale')), L(I+'milgram.jpg', 'descargas electricas', cap='Esquema del experimento de Milgram')], {'side': 'right'}),
 42: ([L(I+'milgram.jpg', dark=True), L(C+'d_despacho.mp4', 'la obediencia a la autoridad', clipStart=5, dark=True)], {}),
 43: ([L(P+'himmler.jpg', fy=0.2, who=HIMMLER), L(C+'n_himmler.mp4', 'se grabo', clipStart=5, dark=True)], {'side': 'right'}),
 44: ([L(I+'posen.jpg', cap='Documento del discurso de Posen (prueba 1919-PS en Núremberg)'), L(C+'k_sala.mp4', 'nunca se escribiria', clipStart=6, dark=True)], {'shade': True}),
 45: ([L(C+'n_escritorio.mp4', clipStart=5, dark=True), L(C+'d_despacho.mp4', 'no se veian como monstruos', clipStart=3, dark=True), L(C+'d_papeles.mp4', 'el mal es un deber', clipStart=5, dark=True)], {'shade': True}),
 46: ([L(C+'a_barracones_vista.mp4', clipStart=3, cap='Auschwitz'+AU), L(C+'a_maletas.mp4', 'contaba billetes', cap='Maletas de los deportados'+AU)], {'side': 'right'}),
 47: ([L(C+'a_via_tren.mp4', clipStart=2, cap='La rampa de Birkenau'+AU), L(C+'a_barracones_vista.mp4', 'pidio el traslado', cap='Barracones de Birkenau'+AU)], {'shade': True}),
 48: ([L(C+'a_alambrada_pasillo.mp4', clipStart=2, dark=True), L(C+'g_acusados.mp4', 'unos 800', clipStart=4, cap='Banquillo en un juicio de posguerra'+UN)], {'shade': True}),
 49: ([L(C+'d_papeles.mp4', clipStart=2, cap='Oficinistas'+DC), L(C+'k_fiscal.mp4', 'negaban el holocausto', clipStart=5, dark=True)], {'side': 'right'}),
 50: ([L(I+'luneburg.jpg', dark=True), L(C+'k_sala.mp4', 'hacian funcionar la maquinaria', clipStart=3, dark=True)], {'shade': True}),
 51: ([L(C+'g_banquillo.mp4', clipStart=4, cap='Juicios de Núremberg'+UN), L(C+'k_goring.mp4', 'organizacion criminal', cap='Göring en el banquillo de Núremberg'+UN)], {'shade': True}),
 52: ([L(P+'himmler.jpg', fy=0.2, who=HIMMLER), L(C+'g_banquillo.mp4', 'se suicido', clipStart=7, cap='Los jefes nazis supervivientes, en Núremberg'+UN)], {'side': 'right'}),
 53: ([L(C+'p_filas.mp4', clipStart=6, dark=True), L(C+'p_saludo.mp4', 'paso a paso', clipStart=6, dark=True), L(C+'p_escuela.mp4', 'lo impensable', clipStart=8, dark=True)], {}),
 54: ([L(I+'batallon.jpg', dark=True)], {}),
 55: ([L(I+'jozefow_panel.jpg', dark=True)], {}),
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
