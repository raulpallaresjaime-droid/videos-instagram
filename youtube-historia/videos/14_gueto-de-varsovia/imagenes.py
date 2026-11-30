# Imágenes y clips del capítulo 14 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Del gueto no hay película estadounidense de dominio público: los clips de Varsovia son del asedio de 1939 (Julien Bryan, en «Why We Fight»);
# los del gueto son fotos (Bundesarchiv en Commons e informe Stroop, dominio público en EE. UU.). Nada de cadáveres.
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
NS = ' · «Why We Fight: The Nazis Strike» (1943), imágenes de Julien Bryan'
DC = ' · «Why We Fight: Divide and Conquer» (1943)'
UN = ' · Noticiario Universal'
AU = ' · Película soviética de la liberación de Auschwitz (1945)'
ST = ' · Informe Stroop, 1943'
STROOP = who('Jürgen Stroop', 'General de las SS, jefe de la destrucción del gueto')
KORCZAK = who('Janusz Korczak', 'Médico, escritor y director de un orfanato')
SZPILMAN = who('Wladyslaw Szpilman', 'Pianista')

M = {
 0: ([L(I+'s1.jpg', t=0, cap='El gueto en llamas, abril de 1943'+ST), L(I+'s3.jpg', 'unos 700 jovenes', cap='Judíos capturados durante el levantamiento'+ST),
      L(C+'w_humo.mp4', 'y aun asi disparan', cap='Humo sobre Varsovia'+NS)], {'shade': True}),
 1: ([L(I+'muro_mon.jpg', cap='Un fragmento del muro del gueto que sigue en pie, calle Sienna'), L(I+'calle2.jpg', 'el gueto de varsovia', cap='Una calle del gueto, 1941'), L(C+'w_nina_llora.mp4', 'morir luchando', dark=True)], {'shade': True}),
 2: ([L(I+'rezo.jpg', cap='Oración en el gueto de Varsovia, 1941'), L(C+'w_plaza.mp4', 'casi un tercio', cap='Varsovia en 1939'+NS)], {'shade': True}),
 3: ([L(C+'w_aerea.mp4', cap='Varsovia tras los bombardeos, septiembre de 1939'+NS), L(C+'w_corren.mp4', 'bajo las bombas', cap='Civiles bajo las bombas'+NS),
      L(C+'w_vehiculos.mp4', 'se rindio', cap='Tropas alemanas en Varsovia'+NS)], {'shade': True}),
 4: ([L(I+'brazalete.jpg', cap='Mujeres judías con el brazalete obligatorio, Varsovia'), L(I+'tranvia.jpg', 'el tranvia', cap='Tranvía «solo para judíos», Varsovia'), L(C+'w_soldados.mp4', 'golpearlos o humillarlos', cap='Soldados alemanes en Varsovia'+NS)], {'shade': True}),
 5: ([L(C+'w_mujer_fardo.mp4', cap='Una mujer con sus pertenencias'+NS), L(C+'n_maletas.mp4', 'tuvieron que entrar', cap='Familias obligadas a dejar su casa · «Why We Fight: The Nazis Strike» (1943)'), L(I+'cola.jpg', 'lo que pudieran cargar', cap='Cola de civiles en Varsovia')], {'shade': True}),
 6: ([L(I+'muro.jpg', cap='El muro del gueto de Varsovia, 1941'), L(I+'alambrada.jpg', 'alambre', cap='Alambrada en el límite del gueto'), L(C+'w_ruinas_gente.mp4', 'tuvieron que pagar', dark=True)], {'shade': True}),
 7: ([L(I+'calle.jpg', cap='Una calle del gueto de Varsovia, 1941'), L(C+'d_multitud.mp4', 'siete u ocho personas', dark=True)], {'shade': True}),
 8: ([L(I+'puente1942.jpg', cap='El puente de madera sobre la calle Chlodna, 1942'), L(I+'puente.jpg', 'la ciudad libre', cap='El «puente de la memoria», hoy, en el mismo lugar')], {'shade': True}),
 9: ([L(I+'mendigos.jpg', cap='Niños mendigando en el gueto, 1941'), L(C+'d_anciano.mp4', 'matar sin disparar', dark=True)], {}),
 10: ([L(I+'ninos2.jpg', cap='Niños del gueto, junio de 1941'), L(C+'w_chico.mp4', 'eran ninos', cap='Un chico de Varsovia'+NS), L(C+'w_nino.mp4', 'los mataban alli mismo', dark=True)], {'shade': True}),
 11: ([L(I+'ninos.jpg', cap='Una anciana da una moneda a un niño, gueto de Varsovia, 1941'), L(C+'a_anciano.mp4', 'el tifus', dark=True)], {}),
 12: ([L(C+'d_anciano.mp4', clipStart=4, cap='Un anciano'+DC), L(I+'vendedora.jpg', 'durante meses', cap='Vendedora ambulante en el gueto, 1941')], {}),
 13: ([L(I+'taller.jpg', cap='Taller de costura en el gueto, 1941'), L(I+'teatro.jpg', 'conciertos', cap='Una función en el gueto, 1941'), L(C+'d_nina.mp4', 'una forma de resistir', cap='Una niña'+DC)], {'shade': True}),
 14: ([L(I+'calle3.jpg', cap='Una calle del gueto, 1941'), L(C+'w_rezan.mp4', 'algun dia', cap='Mujeres de Varsovia'+NS)], {'side': 'right'}),
 15: ([L(P+'szpilman.jpg', 'wladyslaw szpilman', fy=0.25, who=SZPILMAN), L(I+'teatro2.jpg', 'el pianista', cap='Un espectáculo en el gueto, 1941')], {'side': 'right'}),
 16: ([L(C+'d_refugiados2.mp4', cap='Civiles'+DC), L(I+'calle4.jpg', 'memoria del mundo', dark=True)], {'shade': True}),
 17: ([L(I+'policia.jpg', cap='Policía judía del gueto junto a un tranvía, 1941'), L(C+'d_civiles_miedo.mp4', 'una posicion imposible', dark=True)], {'side': 'right'}),
 18: ([L(I+'umschlagplatz.jpg', cap='Monumento de la Umschlagplatz, hoy'), L(C+'a_via_tren.mp4', 'los trenes', cap='Una vía de deportación'+AU)], {'shade': True}),
 19: ([L(C+'d_madre_nino.mp4', cap='Una madre con su hija'+DC), L(C+'n_madre.mp4', 'se quito la vida', dark=True)], {'side': 'right'}),
 20: ([L(C+'a_via_tren.mp4', clipStart=2, dark=True), L(I+'treblinka.jpg', 'iban a treblinka', cap='Treblinka, hoy: una piedra por cada comunidad destruida')], {'shade': True}),
 21: ([L(P+'korczak.jpg', 'janusz korczak', fy=0.25, who=KORCZAK), L(I+'ninos2.jpg', 'director de un orfanato', dark=True)], {'side': 'right'}),
 22: ([L(I+'ninos.jpg', dark=True), L(C+'a_ninos_salen.mp4', 'unos 190 huerfanos', dark=True), L(I+'umschlagplatz.jpg', 'con su ropa mas limpia', dark=True)], {'shade': True}),
 23: ([L(I+'treblinka.jpg', dark=True), L(C+'a_zapatos.mp4', 'unos 4.000 ninos', cap='Zapatos de víctimas, Auschwitz'+AU)], {}),
 24: ([L(P+'szpilman.jpg', fy=0.25, who=SZPILMAN), L(C+'w_ruinas.mp4', 'ruinas de varsovia', cap='Ruinas de Varsovia'+NS)], {'side': 'right'}),
 25: ([L(C+'a_maletas.mp4', cap='Maletas de los deportados'+AU), L(I+'umschlagplatz.jpg', 'otras 35.000', dark=True)], {'shade': True}),
 26: ([L(C+'d_jovenes.mp4', cap='Jóvenes'+DC), L(I+'s2.jpg', 'moririan luchando', cap='Combatientes judías capturadas'+ST)], {}),
 27: ([L(I+'anielewicz.jpg', 'mordejai anielewicz', cap='Estatua de Mordejai Anielewicz en el kibutz Yad Mordejai (Israel)'), L(C+'d_jovenes.mp4', 'union militar judia', clipStart=5, dark=True)], {'side': 'right'}),
 28: ([L(I+'s10.jpg', cap='Combatientes capturados'+ST), L(C+'w_humo.mp4', 'cocteles molotov', clipStart=2, dark=True)], {'shade': True}),
 29: ([L(C+'w_soldados.mp4', clipStart=2, cap='Soldados alemanes en Varsovia'+NS), L(I+'s4.jpg', 'disparando', cap='Tropas alemanas en el gueto'+ST)], {'shade': True}),
 30: ([L(I+'s9.jpg', cap='Ruinas del gueto'+ST), L(C+'w_ruinas_gente.mp4', 'bunkeres', clipStart=2, dark=True)], {}),
 31: ([L(P+'himmler.jpg', 'himmler ordeno', fy=0.2, who=who('Heinrich Himmler', 'Jefe de las SS')), L(P+'stroop.jpg', 'jurgen stroop', fy=0.25, who=STROOP)], {'side': 'right'}),
 32: ([L(I+'s7.jpg', cap='Combates en las calles del gueto'+ST), L(C+'w_humo.mp4', 'tuvieron que retirarse', clipStart=3, dark=True), L(C+'w_soldados.mp4', 'echaban a las ss', clipStart=3, dark=True)], {'shade': True}),
 33: ([L(I+'anielewicz.jpg', dark=True), L(I+'s1.jpg', 'el sueno de su vida', dark=True)], {'side': 'right'}),
 34: ([L(I+'monumento2.jpg', cap='Monumento a los héroes del gueto'), L(C+'w_rezan.mp4', 'los varsovianos', clipStart=2, dark=True)], {'shade': True}),
 35: ([L(I+'s1.jpg', cap='Edificios incendiados en el gueto'+ST), L(C+'w_humo.mp4', 'edificio por edificio', dark=True)], {'shade': True}),
 36: ([L(I+'s8.jpg', cap='Judíos capturados, custodiados en la calle'+ST), L(I+'s5.jpg', 'con las manos en alto', cap='Capturados contra un muro'+ST)], {'shade': True}),
 37: ([L(I+'s4.jpg', cap='Stroop (centro) con sus oficiales en el gueto'+ST), L(C+'k_sala.mp4', 'como prueba', cap='La sala de los juicios de Núremberg'+UN)], {'shade': True}),
 38: ([L(I+'nino.jpg', cap='La foto del niño del gueto de Varsovia'+ST)], {'shade': True}),
 39: ([L(I+'s6.jpg', cap='Búnker en el gueto'+ST), L(I+'mila18.jpg', 'mila, numero 18', cap='Monumento de Mila 18, hoy')], {'shade': True}),
 40: ([L(I+'s9.jpg', cap='Ruinas del gueto'+ST), L(P+'edelman.jpg', 'marek edelman', fy=0.25, who=who('Marek Edelman', 'Uno de los jefes del levantamiento'))], {'shade': True}),
 41: ([L(I+'sinagoga.jpg', cap='La Gran Sinagoga de Varsovia antes de la guerra'), L(C+'w_ruinas.mp4', 'casi un mes', dark=True)], {'shade': True}),
 42: ([L(I+'s3.jpg', dark=True), L(C+'w_prisioneros.mp4', 'treblinka', dark=True)], {}),
 43: ([L(C+'a_birk_panorama.mp4', cap='Un campo de concentración'+AU), L(C+'a_sup_caras.mp4', 'unos 42.000', dark=True)], {}),
 44: ([L(I+'calle5.jpg', cap='Una calle de Varsovia junto al gueto, 1941'), L(C+'w_mujeres.mp4', 'arriesgaba la vida', cap='Mujeres de Varsovia'+NS)], {'shade': True}),
 45: ([L(P+'sendler.jpg', 'irena sendler', fy=0.25, who=who('Irena Sendler', 'Miembro de Zegota (foto de 2005)')), L(C+'n_madre.mp4', 'cientos de ninos', dark=True)], {'side': 'right'}),
 46: ([L(I+'mercado.jpg', cap='Un mercado del gueto, 1941'), L(P+'sendler.jpg', 'justa entre las naciones', fy=0.25, dark=True)], {'shade': True}),
 47: ([L(I+'calle6.jpg', dark=True), L(C+'w_ruinas_gente.mp4', 'en marzo de 1944', clipStart=3, dark=True)], {'side': 'right'}),
 48: ([L(C+'w_aerea.mp4', clipStart=5, cap='Varsovia destruida'+NS), L(C+'w_ruinas.mp4', 'arrasaron la ciudad', clipStart=2, dark=True)], {'shade': True}),
 49: ([L(P+'stroop.jpg', fy=0.25, who=STROOP), L(C+'g_acusados.mp4', 'juzgado dos veces', cap='Acusados nazis'+UN)], {'side': 'right'}),
 50: ([L(P+'edelman.jpg', fy=0.25, who=who('Marek Edelman', 'Cardiólogo, superviviente del levantamiento')), L(I+'monumento.jpg', 'elegir como morir', dark=True)], {'side': 'right'}),
 51: ([L(I+'monumento.jpg', cap='Monumento a los héroes del gueto, Varsovia'), L(I+'brandt.jpg', 'se arrodillo', cap='Monumento que recuerda el gesto de Willy Brandt, Varsovia')], {'shade': True}),
 52: ([L(I+'puente.jpg', cap='El trazado del gueto, hoy'), L(I+'polin.jpg', 'museo de la historia', cap='Museo POLIN de la Historia de los Judíos Polacos')], {'shade': True}),
 53: ([L(I+'s2.jpg', dark=True), L(C+'w_nina_llora.mp4', 'elegir, al menos', clipStart=2, dark=True)], {}),
 54: ([L(I+'monumento2.jpg', dark=True)], {}),
 55: ([L(C+'w_vehiculos.mp4', clipStart=2, dark=True), L(I+'panadero.jpg', 'kursk', dark=True)], {}),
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
