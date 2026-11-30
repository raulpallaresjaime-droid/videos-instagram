# Imágenes y clips del capítulo 11 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: «Why We Fight» (US War Department), noticiarios Universal (juicio de Eichmann, Núremberg), película soviética de Auschwitz (1945).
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
DC = ' · «Why We Fight: Divide and Conquer» (1943)'
NS = ' · «Why We Fight: The Nazis Strike» (1943)'
UN = ' · Noticiario Universal'
AU = ' · Película soviética de la liberación de Auschwitz (1945)'
HEYDRICH = who('Reinhard Heydrich', 'Jefe de la Oficina Central de Seguridad del Reich')
EICHMANN = who('Adolf Eichmann', 'Jefe de la oficina de deportaciones de la Gestapo')
GORING = who('Hermann Göring', 'Número dos del régimen')
HITLER = who('Adolf Hitler', 'Führer de Alemania')
STUCKART = who('Wilhelm Stuckart', 'Secretario de Estado de Interior')
BUHLER = who('Josef Bühler', 'Secretario de Estado del Gobierno General (Polonia ocupada)')

M = {
 0: ([L(I+'villa.jpg', t=0, cap='La villa de Wannsee, Berlín'), L(C+'d_banquete.mp4', 'hay cafe', cap='Dirigentes nazis en una cena'+DC),
      L(I+'lista.jpg', '11 millones', cap='La lista del acta de Wannsee: los judíos de Europa, país por país')], {'shade': True}),
 1: ([L(C+'n_escritorio.mp4', cap='Funcionarios en un despacho'+NS), L(I+'villa_lago.jpg', 'la conferencia de wannsee', cap='La villa junto al lago Wannsee')], {'shade': True}),
 2: ([L(I+'villa2.jpg', cap='La villa Marlier, construida en 1914'), L(I+'villa_lago.jpg', 'jardines', dark=True), L(I+'villa.jpg', 'en 1940', cap='La villa, hoy Casa de la Conferencia de Wannsee')], {'shade': True}),
 3: ([L(C+'d_despacho.mp4', cap='Dirigentes nazis'+DC), L(C+'a_via_tren.mp4', 'ya habia empezado', cap='La vía del tren de Auschwitz-Birkenau'+AU)], {}),
 4: ([L(C+'v_anschluss.mp4', cap='Viena, 1938'+NS), L(C+'n_maletas.mp4', 'empujarlos a emigrar', cap='Familias obligadas a dejar su casa'+NS),
      L(C+'d_mapa_hombres.mp4', 'madagascar', cap='Planes sobre un mapa'+DC)], {'shade': True}),
 5: ([L(C+'n_himmler.mp4', dark=True), L(C+'d_civiles_miedo.mp4', 'fusilar', cap='Civiles bajo la ocupación alemana'+DC)], {'shade': True}),
 6: ([L(I+'babi_yar.jpg', cap='El barranco de Babi Yar, Kiev'), L(C+'d_mujeres.mp4', 'en solo dos dias', cap='Mujeres y niños bajo la ocupación'+DC)], {}),
 7: ([L(I+'chelmno.jpg', cap='Chelmno, hoy lugar de memoria'), L(C+'d_refugiados.mp4', 'en la polonia ocupada', dark=True)], {}),
 8: ([L(I+'dep_lodz.jpg', cap='Deportación de judíos al gueto de Lodz'), L(C+'n_maletines.mp4', 'algunos de esos trenes', dark=True), L(I+'dep_lodz2.jpg', 'fusilados', cap='Llegada al gueto de Lodz')], {'shade': True}),
 9: ([L(C+'d_mesa.mp4', cap='Dirigentes nazis reunidos'+DC), L(C+'n_firma.mp4', 'las leyes', cap='Un funcionario firma un documento'+NS),
      L(C+'d_papeles.mp4', 'los diplomaticos', cap='Diplomáticos y funcionarios'+DC)], {}),
 10: ([L(P+'goring.jpg', 'hermann goring', fy=0.2, who=GORING), L(I+'carta.jpg', 'solucion total', cap='Documento de Heydrich sobre la «solución final», 1942'),
       L(P+'heydrich.jpg', 'reinhard heydrich', fy=0.2, who=HEYDRICH)], {'shade': True}),
 11: ([L(P+'heydrich.jpg', fy=0.2, who=HEYDRICH), L(C+'n_ss_mapa.mp4', 'la gestapo', cap='Oficiales de las SS'+NS)], {'side': 'right'}),
 13: ([L(C+'d_pasillo.mp4', cap='Funcionarios del régimen'+DC), L(I+'invitacion.jpg', 'envio las invitaciones', cap='Invitación de Heydrich a la reunión, noviembre de 1941'), L(C+'d_edificio.mp4', 'el 9 de diciembre', cap='Un ministerio'+DC)], {'shade': True}),
 14: ([L(P+'hitler.jpg', 'hitler hablo', fy=0.25, who=HITLER), L(C+'d_goring.mp4', 'el diario de goebbels', cap='Hitler y su círculo'+DC)], {'side': 'right'}),
 12: ([L(P+'heydrich.jpg', fy=0.2, dark=True), L(P+'himmler.jpg', 'heinrich himmler', fy=0.2, who=who('Heinrich Himmler', 'Jefe de las SS')), L(C+'n_ss_mapa.mp4', 'diez anos despues', clipStart=4, dark=True)], {'side': 'right'}),
 15: ([L(I+'villa.jpg', cap='La villa de Wannsee'), L(C+'d_mesa.mp4', 'quince hombres', clipStart=6, cap='Altos cargos alrededor de una mesa'+DC), L(C+'d_generales_mapa.mp4', 'ocho eran altos cargos', clipStart=3, dark=True)], {}),
 16: ([L(C+'d_oficiales.mp4', cap='Oficiales de las SS y la policía'+DC), L(C+'d_generales_mapa.mp4', 'doctores en derecho', dark=True)], {'shade': True}),
 17: ([L(P+'eichmann.jpg', 'adolf eichmann', fy=0.2, who=EICHMANN), L(C+'n_escritorio.mp4', 'redacto el acta', clipStart=5, dark=True)], {'side': 'right'}),
 18: ([L(P+'eichmann.jpg', fy=0.2, dark=True), L(C+'v_anschluss.mp4', 'en 1938, en viena', clipStart=4, cap='Viena, 1938'+NS)], {'side': 'right'}),
 19: ([L(P+'heydrich.jpg', fy=0.2, who=HEYDRICH), L(C+'n_maletas.mp4', 'unos 537.000', clipStart=4, cap='Judíos obligados a emigrar'+NS)], {'side': 'right'}),
 20: ([L(C+'n_multitud.mp4', cap='Alemania, años treinta'+NS), L(C+'a_alambrada_pasillo.mp4', 'evacuacion', cap='Alambradas de Auschwitz'+AU)], {}),
 21: ([L(C+'d_mapa_hombres.mp4', clipStart=4, cap='Europa sobre el mapa'+DC), L(C+'d_refugiados2.mp4', 'guetos de transito', cap='Civiles desplazados'+DC)], {}),
 22: ([L(I+'lista.jpg', cap='La lista del acta de Wannsee')], {'shade': True}),
 23: ([L(I+'lista.jpg', dark=True), L(C+'d_multitud.mp4', 'y espana', cap='Civiles en la Europa de 1940'+DC)], {}),
 24: ([L(I+'lista.jpg', dark=True), L(C+'d_civiles_miedo.mp4', 'los einsatzgruppen', clipStart=4, dark=True)], {}),
 25: ([L(I+'salonica1.jpg', cap='Judíos de Salónica obligados a registrarse, julio de 1942'), L(I+'salonica2.jpg', 'entre marzo y agosto de 1943', cap='Salónica, 1942'), L(I+'salonica3.jpg', 'nada mas llegar', dark=True)], {'shade': True}),
 26: ([L(I+'sanz_briz.jpg', 'angel sanz briz', fy=0.2, who=who('Ángel Sanz Briz', 'Encargado de negocios de España en Budapest')), L(C+'d_madre_nino.mp4', 'salvo a unos 5.000', cap='Una madre con su hija'+DC)], {'shade': True}),
 27: ([L(C+'d_refugiados2.mp4', clipStart=6, cap='Columnas de civiles'+DC), L(I+'documento.jpg', 'una gran parte desaparecera', cap='El acta de la conferencia de Wannsee')], {}),
 28: ([L(I+'documento.jpg', dark=True), L(C+'a_sup_caras.mp4', 'nadie escribio', cap='Supervivientes de Auschwitz, 1945'+AU)], {}),
 29: ([L(C+'e_eichmann.mp4', cap='Eichmann, en su juicio en Jerusalén, 1961'+UN), L(C+'e_jueces.mp4', 'lenguaje de oficina', cap='El tribunal de Jerusalén'+UN)], {'side': 'right'}),
 30: ([L(I+'theresienstadt.jpg', cap='Theresienstadt'), L(C+'d_anciano.mp4', 'veteranos condecorados', cap='Un anciano'+DC), L(C+'n_madre.mp4', 'tranquilizar', dark=True)], {'shade': True}),
 31: ([L(I+'theresienstadt2.jpg', cap='Theresienstadt'), L(C+'a_anciano.mp4', 'unas 88.000', cap='Un superviviente'+AU)], {}),
 32: ([L(C+'d_mesa.mp4', clipStart=3, cap='Altos cargos reunidos'+DC), L(C+'d_nina.mp4', 'cuantos abuelos judios', cap='Una niña'+DC)], {}),
 33: ([L(P+'stuckart.jpg', 'wilhelm stuckart', fy=0.2, who=STUCKART), L(C+'n_firma.mp4', 'esterilizarlos', clipStart=4, dark=True)], {'side': 'right'}),
 34: ([L(P+'buhler.jpg', 'josef buhler', fy=0.25, who=BUHLER), L(P+'buhler_grupo.jpg', 'el transporte', cap='Bühler (derecha) con Himmler y Hans Frank en Cracovia'), L(C+'a_mujeres_salen.mp4', 'cuanto antes', dark=True)], {'side': 'right'}),
 35: ([L(C+'d_banquete.mp4', clipStart=4, cap='Dirigentes nazis'+DC), L(I+'villa_lago.jpg', 'junto a la chimenea', dark=True)], {}),
 36: ([L(I+'documento.jpg', cap='El acta de Wannsee'), L(C+'d_papeles.mp4', 'treinta copias', clipStart=4, cap='Funcionarios con documentos'+DC), L(C+'d_jovenes.mp4', 'se destruyeron', dark=True)], {'shade': True}),
 37: ([L(I+'invitacion.jpg', dark=True), L(C+'k_sala.mp4', 'en 1947', cap='La sala de los juicios de Núremberg'+UN)], {}),
 38: ([L(P+'kempner.jpg', 'robert kempner', fy=0.2, who=who('Robert Kempner', 'Fiscal estadounidense en Núremberg')), L(C+'k_fiscal.mp4', 'en 1948', cap='Un fiscal en la sala de Núremberg'+UN)], {'shade': True}),
 39: ([L(I+'treblinka.jpg', cap='Treblinka, hoy: una piedra por cada comunidad destruida'), L(I+'belzec.jpg', 'belzec', cap='Belzec, hoy lugar de memoria'), L(C+'a_birk_panorama.mp4', 'cerca de 1,7 millones', dark=True)], {}),
 40: ([L(C+'a_barracones_vista.mp4', cap='Auschwitz-Birkenau'+AU), L(C+'a_maletas.mp4', 'francia', cap='Maletas de los deportados'+AU)], {'shade': True}),
 42: ([L(C+'a_zapatos.mp4', cap='Zapatos de las víctimas'+AU), L(C+'a_ninos_salen.mp4', 'dos de cada tres', cap='Niños supervivientes de Auschwitz'+AU)], {}),
 41: ([L(C+'a_via_tren.mp4', cap='La vía de Birkenau'+AU), L(C+'n_maletines.mp4', 'tarifa de grupo', dark=True), L(C+'a_maletas.mp4', 'bienes robados', clipStart=6, cap='Maletas de los deportados'+AU)], {}),
 43: ([L(P+'heydrich.jpg', fy=0.2, who=HEYDRICH), L(I+'atentado.jpg', 'atacaron su coche', cap='El coche de Heydrich tras el atentado, Praga')], {'side': 'right'}),
 44: ([L(I+'lidice.jpg', cap='Lidice tras su destrucción, junio de 1942'), L(I+'lidice_ninos.jpg', 'operacion reinhard', cap='Memorial a los niños de Lidice')], {'shade': True}),
 45: ([L(P+'freisler.jpg', 'roland freisler', fy=0.2, who=who('Roland Freisler', 'Secretario de Estado de Justicia')), L(P+'meyer.jpg', 'alfred meyer', fy=0.2, who=who('Alfred Meyer', 'Secretario de Estado de los territorios del este')), L(C+'g_acusados.mp4', 'josef buhler', cap='Los acusados de Núremberg'+UN)], {'shade': True}),
 46: ([L(P+'stuckart.jpg', 'wilhelm stuckart', fy=0.2, who=STUCKART), L(P+'klopfer.jpg', 'gerhard klopfer', fy=0.2, who=who('Gerhard Klopfer', 'Representante del partido nazi')), L(C+'g_banquillo.mp4', 'asesor fiscal', cap='Banquillo de los acusados en Núremberg'+UN)], {'shade': True}),
 47: ([L(P+'eichmann.jpg', fy=0.2, who=EICHMANN), L(C+'e_cabina.mp4', 'en mayo de 1960', cap='Eichmann en la cabina de cristal, Jerusalén 1961'+UN), L(C+'e_publico.mp4', 'ahorcado en 1962', cap='El público del juicio'+UN)], {'side': 'right'}),
 48: ([L(C+'e_eichmann2.mp4', cap='Eichmann escucha la sentencia'+UN), L(I+'arendt.jpg', 'hannah arendt', fy=0.2, who=who('Hannah Arendt', 'Filósofa'))], {'side': 'right'}),
 49: ([L(I+'villa_hoy.jpg', cap='La Casa de la Conferencia de Wannsee, hoy museo'), L(I+'villa.jpg', 'un museo', dark=True)], {}),
 50: ([L(C+'n_firma.mp4', clipStart=5, cap='Firmar papeles'+NS), L(C+'d_pasillo.mp4', 'hombres en despachos', clipStart=4, cap='Funcionarios del régimen'+DC), L(C+'a_via_tren.mp4', 'los trenes salieran', dark=True)], {}),
 51: ([L(I+'villa_lago.jpg', dark=True)], {}),
 52: ([L(I+'villa2.jpg', dark=True)], {}),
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
