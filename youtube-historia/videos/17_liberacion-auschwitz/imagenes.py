# Imágenes y clips del capítulo 17 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Clips: película soviética de la liberación (Auschwitz (Oświęcim), 1945, copia del Ejército de EE. UU. en NARA) y «Why We Fight».
# Nada de cadáveres, fosas ni cuerpos desnudos: solo supervivientes, objetos y lugares.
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
ALB = ' · Álbum de Auschwitz, 1944'
BR = ' · «Why We Fight: The Battle of Russia» (1943)'
LEVI = who('Primo Levi', 'Químico italiano, preso en Monowitz')

M = {
 0: ([L(C+'a_sup_nieve.mp4', cap='Auschwitz, enero de 1945'+SOV), L(C+'a_alambrada_pasillo.mp4', 'hacia unas alambradas'), L(C+'a_birk_panorama.mp4', 'el mayor lugar de asesinato')], {'shade': True}),
 1: ([L(C+'a_arbeit_puerta.mp4', cap='La puerta de Auschwitz I'+SOV), L(C+'r_caras.mp4', 'los que seguian vivos', cap='Supervivientes'+SOV)], {'shade': True}),
 2: ([L(C+'f_contraofensiva.mp4', cap='Ofensiva soviética de invierno'+BR), L(C+'f_avance.mp4', 'a toda velocidad', cap='Tropas soviéticas'+BR)], {'shade': True}),
 3: ([L(I+'aereo.jpg', cap='Auschwitz-Birkenau desde el aire, 1944'), L(C+'r_monowitz.mp4', 'monowitz', cap='La fábrica de IG Farben en Monowitz'+SOV)], {'shade': True}),
 4: ([L(I+'rampa.jpg', cap='Selección en la rampa de Birkenau'+ALB), L(C+'a_via_tren.mp4', 'tambien murieron', cap='La vía de Birkenau'+SOV)], {'shade': True}),
 5: ([L(C+'a_barracones_nieve.mp4', cap='Birkenau'+SOV)], {'shade': True}),
 6: ([L(I+'pruebas.jpg', cap='Documentos del campo · Museo de Auschwitz'), L(C+'r_fotos.mp4', 'quemaron montanas', cap='Fotos y papeles hallados en el campo'+SOV)], {'shade': True}),
 7: ([L(I+'ruinas.jpg', 'incendiaron el crematorio iv', cap='Ruinas de un crematorio de Birkenau')], {'shade': True}),
 8: ([L(I+'ruinas.jpg', cap='Ruinas de los crematorios de Birkenau'), L(I+'pruebas.jpg', 'aparecieron despues')], {'shade': True}),
 9: ([L(C+'a_literas.mp4', cap='Barracones de Birkenau'+SOV), L(C+'a_sup_multitud.mp4', 'empezo la evacuacion', cap='Presos de Auschwitz'+SOV)], {'shade': True}),
 10: ([L(C+'a_sup_rayas.mp4', cap='Presos con el uniforme de rayas'+SOV), L(C+'a_mujer_manta.mp4', 'en pleno invierno', cap='Una presa envuelta en una manta'+SOV)], {'shade': True}),
 11: ([L(C+'a_sup_salen.mp4', cap='Presos en la nieve'+SOV), L(C+'a_alambrada_pasillo.mp4', 'caminaron decenas', clipStart=3)], {'shade': True}),
 12: ([L(C+'a_sup_salen.mp4', clipStart=2), L(C+'a_mujer_manta.mp4', 'las marchas de la muerte', clipStart=3)], {'shade': True}),
 13: ([L(C+'a_via_tren.mp4', clipStart=2, cap='La vía de Birkenau'+SOV), L(C+'a_sup_nieve.mp4', 'hasta 15.000', clipStart=3)], {'shade': True}),
 14: ([L(C+'a_anciana_litera.mp4', cap='Una presa enferma en su litera'+SOV), L(C+'a_anciano.mp4', 'no hubo tiempo', cap='Un superviviente'+SOV)], {'shade': True}),
 15: ([L(C+'a_barracones_nieve.mp4', clipStart=4), L(C+'r_bultos.mp4', 'se ayudaban', cap='Supervivientes en el campo'+SOV)], {'shade': True}),
 16: ([L(I+'ruinas.jpg', cap='Ruinas del crematorio II de Birkenau'), L(C+'r2_sacos.mp4', 'prendieron fuego', cap='Almacenes del campo'+SOV)], {'shade': True}),
 17: ([L(P+'primo_levi.jpg', 'primo levi', fy=0.3, who=LEVI), L(C+'r_monowitz.mp4', 'monowitz', clipStart=6)], {'side': 'right'}),
 18: ([L(C+'a_literas.mp4', clipStart=3), L(C+'r_medico.mp4', 'una estufa', cap='Supervivientes'+SOV)], {'shade': True}),
 19: ([L(C+'f_artilleria.mp4', cap='Artillería soviética'+BR), L(C+'f_contraofensiva.mp4', '231 soldados', clipStart=4)], {'shade': True}),
 20: ([L(C+'a_sup_nieve.mp4', clipStart=6), L(C+'a_birk_panorama.mp4', 'por la tarde', clipStart=5)], {'shade': True}),
 21: ([L(I+'martynushkin.jpg', 'ivan martyniushkin', fx=0.6, fy=0.35, who=who('Iván Martyniushkin', 'Teniente del Ejército Rojo en 1945')), L(C+'r_caras.mp4', 'al ver a los presos', clipStart=5, cap='Presos tras las alambradas'+SOV), L(C+'a_sup_caras.mp4', 'consumidos por el hambre', cap='Supervivientes'+SOV)], {'side': 'right'}),
 22: ([L(C+'a_arbeit_puerta.mp4', clipStart=2, cap='La puerta de Auschwitz I'+SOV), L(C+'r2_hombres.mp4', 'no creian', cap='Supervivientes'+SOV)], {'shade': True}),
 23: ([L(C+'a_sup_nieve.mp4', clipStart=10), L(C+'a_dos_mujeres.mp4', 'una verguenza', cap='Supervivientes'+SOV)], {'shade': True}),
 24: ([L(I+'supervivientes.jpg', cap='Supervivientes de Auschwitz tras la liberación'), L(C+'a_mujeres_salen.mp4', 'no podian levantarse', cap='Supervivientes'+SOV)], {'shade': True}),
 25: ([L(C+'r2_ninos.mp4', cap='Niños supervivientes'+SOV), L(C+'a_ninos_salen.mp4', 'gemelos', cap='Niños supervivientes'+SOV)], {'shade': True}),
 26: ([L(I+'alambrada.jpg', cap='Auschwitz I, hoy'), L(C+'r2_cortejo.mp4', 'se quedaron en silencio', cap='Funeral de las víctimas, febrero de 1945'+SOV)], {'shade': True}),
 27: ([L(I+'canada.jpg', cap='Clasificando las pertenencias de los deportados junto a los almacenes «Canadá»'+ALB), L(C+'a_maletas.mp4', 'todo lo que les habian quitado', cap='Maletas de los deportados'+SOV)], {'shade': True}),
 28: ([L(C+'a_ropa.mp4', cap='Ropa de los deportados'+SOV), L(C+'a_zapatos.mp4', 'miles de zapatos', cap='Zapatos'+SOV), L(C+'a_gafas.mp4', 'gafas', cap='Gafas'+SOV)], {'shade': True}),
 29: ([L(C+'a_almacen_pelo.mp4', cap='Pelo humano en los almacenes'+SOV), L(C+'a_cepillos.mp4', 'cada uno de esos objetos', cap='Cepillos'+SOV)], {'shade': True}),
 30: ([L(I+'otto_frank.jpg', 'otto frank', fy=0.3, who=who('Otto Frank', 'Liberado en Auschwitz I')), L(I+'rampa.jpg', 'en la rampa')], {'side': 'right'}),
 31: ([L(I+'amsterdam.jpg', cap='La casa de atrás, Prinsengracht 263 (Ámsterdam)'), L(I+'miep_otto.jpg', 'miep gies', cap='Miep Gies y Otto Frank, 1961')], {'shade': True}),
 32: ([L(I+'gemelas_liberacion.jpg', cap='Eva y Miriam Mozes, entre los niños liberados, 1945'), L(C+'a_ninos_salen2.mp4', 'sobrevivir a la libertad', cap='Niños supervivientes'+SOV)], {'shade': True}),
 33: ([L(C+'r2_supervivientes.mp4', cap='Supervivientes'+SOV), L(C+'r_salen.mp4', 'no lo soportaron', cap='Supervivientes'+SOV)], {'shade': True}),
 34: ([L(C+'r2_medicos.mp4', cap='Médicos soviéticos y polacos con los supervivientes'+SOV), L(C+'r2_medico_nina.mp4', 'cruz roja polaca', cap='Un médico atiende a una superviviente'+SOV)], {'shade': True}),
 35: ([L(C+'r_medico.mp4', clipStart=4), L(I+'supervivientes.jpg', 'los mato igual')], {'shade': True}),
 36: ([L(P+'primo_levi.jpg', fy=0.3, who=who('Primo Levi', '«La tregua» (1963)')), L(C+'f_civiles_liberados.mp4', 'no tenian adonde volver', cap='Civiles liberados'+BR)], {'side': 'right'}),
 37: ([L(C+'r_creditos.mp4', cap='Los créditos de la película: Oshurkov, Vorontsov y otros cámaras'+SOV), L(C+'r_fotos.mp4', 'filmaron el campo', clipStart=6)], {'shade': True}),
 38: ([L(C+'a_ninos_salen.mp4', 'un grupo de ninos', clipStart=4), L(C+'a_tatuaje.mp4', 'numeros tatuados', cap='Números tatuados'+SOV), L(I+'ninos.jpg', 'eran reales', cap='Niños supervivientes de Auschwitz, 1945')], {'shade': True}),
 39: ([L(C+'r2_comision.mp4', cap='La comisión soviética en Auschwitz'+SOV)], {'shade': True}),
 40: ([L(C+'r2_comision.mp4', clipStart=6), L(I+'memorial.jpg', 'en las placas', cap='Memorial de Birkenau (placa actual)')], {'shade': True}),
 41: ([L(I+'pruebas.jpg', cap='Documentos en el Museo de Auschwitz')], {'shade': True}),
 42: ([L(C+'r_fotos.mp4', clipStart=12), L(C+'a_maletas.mp4', 'en un solo lugar', clipStart=4)], {'shade': True}),
 43: ([L(C+'a_sup_multitud.mp4', clipStart=4), L(C+'a_anciana_litera.mp4', 'de hambre y de tifus', clipStart=2)], {'shade': True}),
 44: ([L(C+'a_dos_mujeres.mp4', clipStart=6), L(C+'r2_supervivientes.mp4', 'conmocionaron al mundo', clipStart=6)], {'shade': True}),
 45: ([L(I+'eisenhower.jpg', 'dwight eisenhower', fy=0.3, who=who('Dwight D. Eisenhower', 'Comandante supremo aliado'))], {'side': 'right'}),
 46: ([L(I+'arbeit_1955.jpg', cap='Auschwitz I hoy, museo'), L(I+'barracones.jpg', 'antiguos presos', cap='Barracón de Birkenau, museo')], {'shade': True}),
 47: ([L(I+'memorial.jpg', cap='Memorial internacional de Birkenau'), L(I+'torre.jpg', 'y en 2005', cap='Birkenau, hoy')], {'shade': True}),
 48: ([L(I+'birkenau.jpg', cap='La puerta de Birkenau, hoy'), L(I+'puerta.jpg', 'delante de los mismos', cap='Auschwitz I, hoy')], {'shade': True}),
 49: ([L(I+'ruinas.jpg', 'las ruinas siguen ahi', cap='Ruinas del crematorio II, Birkenau')], {'shade': True}),
 50: ([L(I+'martynushkin.jpg', fx=0.6, fy=0.35, who=who('Iván Martyniushkin', '1923-2022')), L(C+'f_avance.mp4', 'ultimos liberadores', clipStart=4, cap='Soldados soviéticos'+BR)], {'side': 'right'}),
 51: ([L(P+'primo_levi.jpg', fy=0.3, who=who('Primo Levi', '1919-1987'))], {'side': 'right'}),
 52: ([L(I+'birkenau.jpg', 'en 2020'), L(C+'a_sup_caras.mp4', 'yo estuve alli', clipStart=4)], {'shade': True}),
 53: ([L(C+'a_arbeit_puerta.mp4', clipStart=3), L(C+'r_caras.mp4', 'mas de cien', clipStart=8)], {'shade': True}),
 54: ([L(C+'a_mujeres_salen.mp4', clipStart=6)], {'shade': True}),
 55: ([L(C+'a_ninos_salen2.mp4', clipStart=6)], {'shade': True}),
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
