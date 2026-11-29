# Imágenes y clips del capítulo 9 (normas de Raúl: caras con rótulo, cambio cada 6-10 s, clips en al menos 1 de cada 2 escenas).
# Uso:  python3 build_spec.py && python3 imagenes.py
# Las capas sin `cue` se reparten a partes iguales en la escena. Si un archivo no existe, la capa se omite (y se avisa).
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
WWF = ' · «Why We Fight»'
HITLER = who('Adolf Hitler', 'Führer y jefe supremo de la Wehrmacht')
PAULUS = who('Friedrich Paulus', 'Comandante del 6.º Ejército alemán')

M = {
 0: ([L(C+'c_ruinas_lucha.mp4', t=0, cap='Stalingrado, 1942'+WWF), L(I+'ataque_casa.jpg', 'hay edificios', cap='Soldados soviéticos asaltan una casa en Stalingrado'),
      L(C+'c_soldados_muro.mp4', 'la guerra de las ratas', cap='Soldados alemanes en Stalingrado'+WWF)], {'shade': True}),
 1: ([L(C+'c_ruinas_aerea.mp4', cap='Stalingrado en ruinas'+WWF), L(I+'stalingrado_vista.jpg', 'la historia de stalingrado', cap='Stalingrado, 1942')], {'shade': True}),
 2: ([L(C+'c_invierno41.mp4', cap='El frente del este, invierno de 1941-1942'+WWF), L(P+'hitler.jpg', 'que hitler habia prometido', fy=0.25, who=HITLER)], {}),
 3: ([L(C+'c_mapa_caucaso.mp4', cap='El petróleo del Cáucaso'+WWF), L(I+'don_vormarsch.jpg', 'caso azul', cap='Carros alemanes en el sur de Rusia, verano de 1942')], {'shade': True}),
 4: ([L(C+'c_ataque_campo.mp4', cap='Combates en la estepa, 1942'+WWF), L(I+'infanteria2.jpg', 'hacia el rio volga', cap='Infantería alemana camino de Stalingrado')], {}),
 5: ([L(C+'c_volga_humo.mp4', cap='Stalingrado, a orillas del Volga'+WWF), L(C+'c_fabrica.mp4', 'fabricas de tractores', cap='Una fábrica de armamento soviética'+WWF),
      L(C+'c_volga_barco.mp4', 'una autopista', cap='El Volga'+WWF)], {'shade': True}),
 6: ([L(I+'stalin.jpg', 'el nombre de stalin', fy=0.2, who=who('Iósif Stalin', 'Dictador de la Unión Soviética')), L(P+'hitler.jpg', 'y para hitler', fy=0.25, dark=True)], {'side': 'right'}),
 7: ([L(P+'paulus.jpg', 'friedrich paulus', fy=0.2, who=PAULUS), L(I+'paulus_oficiales.jpg', 'metodico y obediente', cap='Paulus con sus oficiales en Rusia, 1942')], {'side': 'right'}),
 8: ([L(I+'soldados_pausa.jpg', cap='Soldados soviéticos en Stalingrado'), L(C+'c_calle_humo.mp4', 'quien se retirase', cap='Combates en la ciudad'+WWF)], {}),
 9: ([L(I+'luftangriff.jpg', cap='Bombardeo alemán sobre Stalingrado, 1942'), L(C+'c_bombardeo.mp4', 'ese mismo dia', cap='Stalingrado bajo las bombas'+WWF)], {'shade': True}),
 10: ([L(I+'bombardeo.jpg', cap='Stalingrado tras un ataque aéreo, 1942'), L(C+'c_ciudad_arde.mp4', 'ardieron', cap='La ciudad arde'+WWF),
       L(I+'destruida.jpg', 'murieron miles de civiles', cap='Stalingrado destruida')], {}),
 11: ([L(I+'civiles.jpg', cap='Una vecina de Stalingrado cocina entre las ruinas'), L(C+'c_fabrica.mp4', 'montando carros', clipStart=6, cap='Obreros en una fábrica soviética'+WWF)], {}),
 12: ([L(I+'zerstoerung.jpg', cap='Stalingrado, 1942'), L(I+'luftwaffe_ruinas.jpg', 'un escondite perfecto', cap='Soldados alemanes entre las ruinas')], {}),
 13: ([L(P+'chuikov.jpg', 'vasili chuikov', fy=0.2, who=who('Vasili Chuikov', 'Comandante del 62.º Ejército soviético')),
       L(C+'c_canon.mp4', 'su promesa', cap='Artilleros soviéticos'+WWF)], {'side': 'right'}),
 14: ([L(I+'granada.jpg', cap='Un soldado soviético a punto de lanzar una granada'), L(C+'c_tanque.mp4', 'sus aviones no pudieran', cap='Combates en Stalingrado'+WWF)], {}),
 15: ([L(C+'c_volga2.mp4', cap='El cruce del Volga'+WWF), L(C+'c_ruinas_lucha.mp4', 'subian directamente', clipStart=5, cap='Stalingrado'+WWF)], {'shade': True}),
 16: ([L(C+'c_soldados_muro.mp4', clipStart=4, cap='Stalingrado'+WWF), L(I+'lanzallamas.jpg', 'con granadas', cap='Soldados alemanes con un lanzallamas en Stalingrado'),
       L(C+'c_calle_humo.mp4', 'una sola calle', clipStart=4, cap='Combates calle por calle'+WWF)], {}),
 17: ([L(C+'c_ruinas_aerea.mp4', clipStart=2, cap='Stalingrado desde el aire'+WWF), L(C+'c_nieve_combate.mp4', 'una y otra vez', cap='Combates en Stalingrado'+WWF)], {'shade': True}),
 18: ([L(C+'c_ventana.mp4', cap='Defensores soviéticos en una casa'+WWF), L(I+'ataque_casa.jpg', 'lo convirtieron', cap='Soldados soviéticos asaltan una casa en Stalingrado')], {'side': 'right'}),
 19: ([L(I+'infanteria1.jpg', cap='Infantería alemana en Stalingrado'), L(I+'casa_pavlov_hoy.jpg', 'hoy el edificio', cap='La pared conservada de la casa de Pávlov, hoy (Volgogrado)')], {'side': 'right'}),
 20: ([L(C+'c_tirador.mp4', cap='Francotirador soviético'+WWF), L(I+'stug.jpg', 'nadie podia asomar', cap='Un cañón de asalto alemán en Stalingrado')], {'shade': True}),
 21: ([L(I+'fabrica.jpg', cap='Naves industriales destruidas en Stalingrado'), L(I+'fabrica2.jpg', 'se combatia entre las maquinas', cap='Stalingrado: lo que quedó de una fábrica'),
       L(C+'c_tanque.mp4', 'unos cientos de metros', clipStart=4, cap='Junto al Volga'+WWF)], {'shade': True}),
 22: ([L(I+'civiles.jpg', cap='Una vecina de Stalingrado entre las ruinas'), L(C+'c_ruinas_nieve.mp4', 'los ninos', cap='Stalingrado'+WWF)], {}),
 23: ([L(P+'hitler.jpg', 'hitler presumio', fy=0.25, who=HITLER), L(C+'c_soldados_muro.mp4', 'unos pocos rincones', clipStart=6, dark=True)], {'side': 'right'}),
 24: ([L(P+'zhukov.jpg', 'gueorgui zhukov', fy=0.2, who=who('Gueorgui Zhúkov', 'Subcomandante supremo del Ejército Rojo')),
       L(P+'vasilevsky.jpg', 'aleksandr vasilevski', fy=0.2, who=who('Aleksandr Vasilevski', 'Jefe del Estado Mayor soviético'))], {'side': 'right'}),
 25: ([L(C+'c_caballeria.mp4', cap='Caballería soviética'+WWF), L(C+'c_tanques_nieve.mp4', 'en silencio', cap='Carros soviéticos'+WWF)], {'shade': True}),
 26: ([L(C+'c_katiusha.mp4', cap='Lanzacohetes soviéticos'+WWF), L(C+'c_avance_nieve.mp4', 'por el sur', cap='El Ejército Rojo avanza'+WWF)], {}),
 27: ([L(C+'c_avance2.mp4', 'dentro del cerco', cap='La ofensiva soviética, noviembre de 1942'+WWF),
       L(C+'c_tanques_nieve.mp4', 'en cuatro dias', clipStart=8, dark=True)], {'shade': True}),
 28: ([L(P+'paulus.jpg', 'paulus pidio', fy=0.2, who=PAULUS), L(P+'hitler.jpg', 'hitler se nego', fy=0.25, dark=True)], {'side': 'right'}),
 29: ([L(P+'goring.jpg', 'hermann goring', fy=0.2, who=who('Hermann Göring', 'Jefe de la Luftwaffe')), L(I+'ju52.jpg', 'unas 300 toneladas', cap='Un avión de transporte Junkers Ju 52 en el frente del este')], {'side': 'right'}),
 30: ([L(C+'c_aviones.mp4', cap='Aviones sobre la estepa'+WWF), L(C+'c_nieve_humo.mp4', 'cada dia que pasaba', cap='Invierno de 1942'+WWF)], {}),
 31: ([L(I+'essentrager.jpg', cap='Stalingrado: un soldado alemán lleva la comida a su posición'), L(I+'prisionero.jpg', 'treinta grados', cap='Un soldado alemán en el invierno ruso')], {}),
 32: ([L(P+'manstein.jpg', 'erich von manstein', fy=0.2, who=who('Erich von Manstein', 'Comandante del Grupo de Ejércitos del Don')), L(C+'c_tanques_nieve.mp4', 'un ataque desde', clipStart=6, dark=True)], {'side': 'right'}),
 33: ([L(C+'c_nieve2.mp4', cap='Diciembre de 1942'+WWF), L(C+'c_nieve_combate.mp4', 'una nueva ofensiva', clipStart=6, cap='El Ejército Rojo contraataca'+WWF)], {}),
 34: ([L(C+'c_estepa.mp4', dark=True), L(C+'c_ruinas_nieve.mp4', 'escribio alrededor', clipStart=4, dark=True)], {}),
 35: ([L(I+'ju52.jpg', dark=True), L(C+'c_aviones.mp4', 'los ultimos aviones', clipStart=4, dark=True)], {}),
 36: ([L(C+'c_voronov.mp4', 'los sovieticos ofrecieron', who=who('Nikolái Vóronov', 'Firmó la oferta de rendición soviética')), L(P+'paulus.jpg', 'paulus la rechazo', fy=0.2, dark=True)], {}),
 37: ([L(C+'c_ruinas_nieve.mp4', clipStart=3, cap='Stalingrado, enero de 1943'+WWF), L(C+'c_nieve_combate.mp4', 'decenas de miles de heridos', clipStart=6, dark=True)], {}),
 38: ([L(P+'paulus.jpg', 'hitler ascendio', fy=0.2, who=who('Friedrich Paulus', 'Mariscal de campo desde el 30 de enero de 1943')), L(P+'hitler.jpg', 'hitler esperaba', fy=0.25, dark=True)], {'side': 'right'}),
 39: ([L(I+'almacenes.jpg', cap='Las ruinas de los grandes almacenes donde se rindió Paulus'), L(C+'c_generales.mp4', 'el 2 de febrero', cap='Generales alemanes capturados en Stalingrado'+WWF),
       L(C+'c_bandera.mp4', 'habia terminado', cap='La bandera soviética vuelve a Stalingrado'+WWF)], {'side': 'right'}),
 40: ([L(C+'c_prisioneros.mp4', cap='Prisioneros alemanes en Stalingrado'+WWF), L(I+'prisioneros_alemanes.jpg', 'muchos estaban enfermos', cap='Columna de prisioneros alemanes en Stalingrado, 1943'),
       L(C+'c_columna.mp4', 'los llevaron a pie', cap='Hacia los campos de prisioneros'+WWF)], {}),
 41: ([L(C+'c_prisioneros2.mp4', cap='Prisioneros alemanes, febrero de 1943'+WWF), L(C+'c_columna.mp4', 'solo unos 5.000', clipStart=5, dark=True)], {}),
 42: ([L(I+'centro_liberado.jpg', cap='El centro de Stalingrado tras la batalla, 1943'), L(C+'c_ruinas_aerea.mp4', 'solo el ejercito rojo', clipStart=4, cap='Stalingrado'+WWF)], {}),
 43: ([L(I+'civiles.jpg', dark=True), L(I+'destruida.jpg', 'cuando termino la batalla', cap='Stalingrado, 1943')], {}),
 44: ([L(I+'paulus_rendicion.jpg', cap='Paulus y otros oficiales del 6.º Ejército tras la rendición'), L(C+'c_prisioneros2.mp4', 'por primera vez', clipStart=6, dark=True)], {}),
 45: ([L(P+'goebbels.jpg', 'joseph goebbels', fy=0.2, who=who('Joseph Goebbels', 'Ministro de Propaganda')), L(I+'sportpalast.jpg', 'la guerra total', cap='Berlín, 18 de febrero de 1943: el discurso de la «guerra total»')], {'side': 'right'}),
 46: ([L(C+'c_prisioneros3.mp4', cap='Prisioneros del 6.º Ejército'+WWF), L(C+'c_generales.mp4', 'una perdida', clipStart=6, dark=True)], {}),
 47: ([L(C+'c_tanques_nieve.mp4', clipStart=3, cap='El Ejército Rojo, invierno de 1942-1943'+WWF), L(I+'heroes.jpg', 'por la moral', cap='Veteranos de la batalla de Stalingrado, 1967')], {}),
 48: ([L(C+'c_mapa_41_43.mp4', cap='El frente del este, de 1941 a 1943'+WWF)], {}),
 49: ([L(C+'c_paulus.mp4', cap='Paulus, interrogado tras su captura'+WWF, who=who('Friedrich Paulus', 'Prisionero de los soviéticos')),
       L(I+'paulus_cautivo.jpg', 'paso anos como prisionero', cap='Paulus, prisionero, escoltado por oficiales soviéticos, 1943')], {'side': 'right'}),
 50: ([L(I+'molino.jpg', cap='Las ruinas del molino Gerhardt, Volgogrado'), L(I+'casa_pavlov_hoy.jpg', 'volgogrado', dark=True)], {}),
 51: ([L(I+'madre_patria.jpg', cap='«La Madre Patria llama», Mamáyev Kurgan (Volgogrado)'), L(I+'mamayev.jpg', 'bajo ella', cap='Vecinas en el Mamáyev Kurgan el Día de la Victoria, 1982')], {}),
 52: ([L(C+'c_ruinas_lucha.mp4', clipStart=6, dark=True), L(C+'c_ruinas_aerea.mp4', 'quedaron atrapados', clipStart=6, dark=True)], {}),
 53: ([L(I+'centro_liberado.jpg', dark=True)], {}),
 54: ([L(I+'stalingrado_vista.jpg', dark=True)], {}),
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
