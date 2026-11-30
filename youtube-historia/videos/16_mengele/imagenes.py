# Imágenes y clips del capítulo 16 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: película soviética de la liberación de Auschwitz (1945), noticiarios del juicio de Eichmann (Universal, 1961), Núremberg y «Why We Fight».
# Nada de cadáveres ni detalles de los experimentos: se cuenta desde las víctimas.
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

SOV = ' · Película soviética de la liberación de Auschwitz (1945)'
EICH = ' · Universal Newsreel (1961)'
ALB = ' · Álbum de Auschwitz, 1944'
MENGELE = who('Josef Mengele', 'Médico de las SS en Auschwitz')
EVA = who('Eva Mozes Kor', 'Superviviente de los experimentos de Mengele')

M = {
 0: ([L(I+'playa.jpg', cap='Playa de Bertioga (Brasil), hoy'), L(I+'rampa.jpg', 'el criminal nazi', cap='La rampa de Birkenau'+ALB)], {'shade': True}),
 1: ([L(P+'mengele.jpg', 'josef mengele', fy=0.3, who=MENGELE), L(C+'a_via_tren.mp4', 'en la rampa', cap='La vía de Birkenau'+SOV)], {'side': 'right'}),
 2: ([L(I+'gunzburg.jpg', cap='Günzburg (Baviera), hoy'), L(I+'gunzburg2.jpg', 'su padre tenia', cap='La plaza de Günzburg')], {}),
 3: ([L(C+'n_escritorio.mp4', cap='Alemania, años treinta · «Why We Fight: The Nazis Strike» (1943)'), L(C+'d_papeles.mp4', 'higiene racial', cap='Documentos · «Why We Fight: Divide and Conquer» (1943)')], {'shade': True}),
 4: ([L(C+'d_despacho.mp4', cap='«Why We Fight: Divide and Conquer» (1943)')], {'shade': True}),
 5: ([L(P+'mengele.jpg', 'se afilio', fy=0.3, who=who('Josef Mengele', 'SS desde 1938')), L(C+'f_columna.mp4', 'frente del este', cap='Tropas alemanas en el este · «Why We Fight: The Battle of Russia» (1943)')], {'side': 'right'}),
 6: ([L(C+'a_via_tren.mp4', clipStart=2, cap='Entrada de Birkenau'+SOV), L(I+'aereo.jpg', 'un laboratorio', cap='Auschwitz-Birkenau desde el aire, 1944')], {'shade': True}),
 7: ([L(C+'a_birk_panorama.mp4', cap='Birkenau'+SOV), L(I+'llegada_hungria.jpg', 'casi todas judias', cap='Llegada de judíos húngaros a Auschwitz, 1944')], {'shade': True}),
 8: ([L(P+'mengele_grupo.jpg', 'impecable', who=who('Josef Mengele', 'Con otros SS de Auschwitz, 1944')), L(I+'ss_rampa.jpg', 'silbaba', cap='SS en la rampa'+ALB)], {'shade': True}),
 9: ([L(I+'rampa.jpg', cap='Selección en la rampa'+ALB), L(I+'seleccion_medico.jpg', 'con un gesto de la mano', cap='Un médico de las SS selecciona en la rampa'+ALB)], {'shade': True}),
 10: ([L(I+'mujeres_ninos.jpg', cap='Mujeres y niños en la rampa'+ALB), L(I+'seleccion2.jpg', 'por turnos', cap='Selección'+ALB)], {'shade': True}),
 11: ([L(I+'llegada_mayo.jpg', cap='Mayo de 1944: llegan judíos de Hungría'+ALB), L(I+'hombres_anden.jpg', 'unos 430.000', cap='Hombres en el andén'+ALB), L(I+'ninos_camino.jpg', 'la gran mayoria', cap='Niños camino de las cámaras de gas'+ALB)], {'shade': True}),
 12: ([L(I+'madre_hijo.jpg', cap='Una madre y su hijo en el andén'+ALB), L(C+'a_ninos_salen2.mp4', 'gemelos', cap='Niños supervivientes'+SOV)], {'shade': True}),
 13: ([L(I+'lib_ninos.jpg', cap='Niños supervivientes de Auschwitz, 1945'), L(C+'a_sup_caras.mp4', 'tio mengele', cap='Supervivientes'+SOV)], {'shade': True}),
 14: ([L(C+'a_literas.mp4', cap='Barracones de Birkenau'+SOV), L(C+'a_barracones_nieve.mp4', 'muchos murieron', cap='Birkenau en la nieve'+SOV)], {'shade': True}),
 15: ([L(C+'a_alambrada_pasillo.mp4', cap='Alambradas de Auschwitz'+SOV), L(C+'d_papeles.mp4', 'enviaba muestras', clipStart=4)], {'shade': True}),
 16: ([L(C+'a_sup_multitud.mp4', cap='Supervivientes'+SOV), L(C+'a_anciano.mp4', 'casos interesantes', cap='Un superviviente'+SOV)], {'shade': True}),
 17: ([L(I+'presas.jpg', cap='Presas en Birkenau'+ALB), L(C+'a_dos_mujeres.mp4', 'marcadas para siempre', cap='Supervivientes'+SOV)], {'shade': True}),
 18: ([L(C+'a_sup_rayas.mp4', cap='Presos con el uniforme de rayas'+SOV), L(I+'barracon.jpg', 'escribio un libro', cap='Barracón de Birkenau')], {'shade': True}),
 19: ([L(I+'sinti_mujer.jpg', cap='Mujeres y niños sinti'), L(I+'sinti_ninos.jpg', 'alli vivian ninos', cap='Deportación de sinti y romaníes, 1940')], {'shade': True}),
 20: ([L(I+'torre.jpg', cap='Birkenau, hoy'), L(I+'memorial.jpg', 'hoy el 2 de agosto', cap='Memorial de Birkenau')], {'shade': True}),
 21: ([L(C+'a_mujeres_salen.mp4', cap='Supervivientes, enero de 1945'+SOV), L(I+'lib_1945.jpg', 'diez dias antes', cap='Supervivientes de Auschwitz tras la liberación')], {'shade': True}),
 22: ([L(I+'pow.jpg', cap='Campo de prisioneros alemanes bajo control de EE. UU., 1945'), L(P+'mengele.jpg', 'no sabian quien era', fy=0.3, who=MENGELE)], {'shade': True}),
 23: ([L(C+'k_sala.mp4', 'en nuremberg', cap='La sala del tribunal de Núremberg · noticiario de EE. UU.')], {'shade': True}),
 24: ([L(I+'juicio.jpg', cap='El juicio de los médicos, Núremberg (1946-1947)'), L(I+'juicio_sentencia.jpg', 'siete de ellos', cap='Un acusado escucha su sentencia')], {'shade': True}),
 25: ([L(C+'m_tribunal.mp4', cap='El tribunal de Núremberg · noticiario de EE. UU.'), L(C+'k_fiscal.mp4', 'consentimiento voluntario', cap='Núremberg · noticiario de EE. UU.')], {'shade': True}),
 26: ([L(C+'d_papeles.mp4', 'un pasaporte', clipStart=8, cap='Documentos · «Why We Fight: Divide and Conquer» (1943)'), L(I+'buenosaires.jpg', 'embarco hacia argentina', cap='Buenos Aires, hacia 1950')], {'shade': True}),
 27: ([L(I+'peron.jpg', 'la argentina de peron', fy=0.3, who=who('Juan Domingo Perón', 'Presidente de Argentina (1946-1955)')), L(I+'buenosaires.jpg', 'buenos aires', cap='Buenos Aires, hacia 1950')], {'side': 'right'}),
 28: ([L(I+'buenosaires.jpg', cap='Buenos Aires, años cincuenta'), L(I+'mengele_1956.jpg', 'recupero su nombre', fy=0.35, who=who('Josef Mengele', 'Foto de un documento argentino, 1956'))], {'shade': True}),
 29: ([L(C+'n_escritorio.mp4', 'una orden de detencion', clipStart=2, cap='«Why We Fight: The Nazis Strike» (1943)'), L(I+'mengele_1956.jpg', 'mengele huyo a paraguay', fy=0.35)], {'shade': True}),
 30: ([L(C+'e_eichmann.mp4', 'adolf eichmann', cap='Eichmann en Jerusalén'+EICH), L(P+'eichmann.jpg', 'en la lista', fy=0.25, who=who('Adolf Eichmann', 'Secuestrado en Buenos Aires en 1960')), L(C+'e_jueces.mp4', 'llegaron a buscarlo', cap='El tribunal de Jerusalén'+EICH)], {'shade': True}),
 31: ([L(I+'saopaulo.jpg', cap='São Paulo, 1970'), L(C+'a_alambrada_pasillo.mp4', 'se volvio paranoico', clipStart=3)], {'shade': True}),
 32: ([L(C+'e_publico.mp4', cap='Juicio de Eichmann'+EICH), L(I+'wiesenthal.jpg', 'simon wiesenthal', fy=0.3, who=who('Simon Wiesenthal', 'Cazador de nazis'))], {'shade': True}),
 33: ([L(I+'saopaulo.jpg', 'a pocos kilometros de sao paulo', cap='São Paulo, 1970')], {'shade': True}),
 34: ([L(I+'playa.jpg', 'wolfgang gerhard'), L(C+'d_papeles.mp4', 'un viejo amigo', clipStart=6)], {'shade': True}),
 35: ([L(C+'n_escritorio.mp4', 'cartas y diarios', clipStart=4)], {'shade': True}),
 36: ([L(I+'mengele_1956.jpg', 'su hijo rolf', fy=0.35), L(C+'a_sup_rayas.mp4', 'no habia hecho dano', clipStart=4, cap='Supervivientes de Auschwitz'+SOV)], {'shade': True}),
 37: ([L(I+'playa.jpg', 'en la playa de bertioga')], {'shade': True}),
 38: ([L(C+'a_sup_multitud.mp4', 'liberacion de auschwitz', clipStart=6)], {'shade': True}),
 39: ([L(C+'d_papeles.mp4', 'encontro cartas', clipStart=3), L(I+'embu.jpg', 'en embu', cap='Embu das Artes (São Paulo), hoy')], {'shade': True}),
 40: ([L(I+'embu.jpg', cap='Embu das Artes, hoy'), L(P+'mengele.jpg', 'el angel de la muerte', fy=0.3, who=who('Josef Mengele', 'Identificado por ADN en 1992'))], {'shade': True}),
 41: ([L(C+'a_ninos_salen.mp4', cap='Niños supervivientes'+SOV), L(I+'eva_kor.jpg', 'eva mozes', fy=0.3, who=EVA)], {'shade': True}),
 42: ([L(I+'madre_hijo.jpg', 'en la rampa'), L(I+'mujeres_ninos.jpg', 'ella se juro', cap='Madres y niños en la rampa'+ALB)], {'shade': True}),
 43: ([L(C+'a_ninos_salen.mp4', 'una pelicula sovietica', clipStart=6, cap='Niños supervivientes de Auschwitz'+SOV), L(C+'a_tatuaje.mp4', 'numeros tatuados', cap='Números tatuados'+SOV), L(I+'gemelas_liberacion.jpg', 'eva y miriam', cap='Eva y Miriam Mozes, entre los niños liberados, 1945')], {'shade': True}),
 44: ([L(I+'eva_charla.jpg', 'eva fundo', cap='Eva Mozes Kor con estudiantes, 2011')], {'shade': True}),
 45: ([L(I+'birkenau.jpg', 'en 1995', cap='Birkenau, hoy'), L(I+'eva_kor.jpg', 'murio en 2019', fy=0.3, who=who('Eva Mozes Kor', '1934-2019'))], {'shade': True}),
 46: ([L(C+'a_birk_panorama.mp4', 'aquel mismo dia', clipStart=6), L(C+'a_barracones_nieve.mp4', 'firmo un documento', clipStart=4)], {'shade': True}),
 47: ([L(C+'d_despacho.mp4', 'otmar von verschuer', clipStart=4), L(C+'n_escritorio.mp4', 'muchos medicos', clipStart=6)], {'shade': True}),
 48: ([L(I+'frankfurt.jpg', 'en frankfurt', cap='Saalbau Gallus (Frankfurt), sede del juicio de Auschwitz'), L(I+'gunzburg2.jpg', 'su familia', cap='Günzburg, hoy')], {'shade': True}),
 49: ([L(I+'torre.jpg', 'los huesos')], {'shade': True}),
 50: ([L(P+'mengele.jpg', fy=0.3, who=who('Josef Mengele', '1911-1979 · nunca fue juzgado')), L(C+'a_ninos_salen2.mp4', 'gracias a victimas como eva', clipStart=6)], {'side': 'right'}),
 51: ([L(C+'a_via_tren.mp4', clipStart=3)], {'shade': True}),
 52: ([L(C+'a_mujeres_salen.mp4', clipStart=6)], {'shade': True}),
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
