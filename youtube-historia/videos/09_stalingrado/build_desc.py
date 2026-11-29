# Genera descripcion.txt del episodio 9. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, 'La guerra de las ratas'), (2, '1942: la guerra del petróleo'), (5, 'La ciudad de Stalin'), (7, 'Paulus y la orden 227'),
       (9, 'El bombardeo del 23 de agosto'), (13, 'Chuikov: pegarse al enemigo'), (16, 'Casa por casa'), (18, 'La casa de Pávlov'),
       (20, 'Francotiradores y fábricas'), (22, 'Los civiles'), (24, 'Operación Urano'), (27, 'El cerco'), (29, 'El puente aéreo de Göring'),
       (31, 'Hambre y frío'), (32, 'Manstein: el rescate fallido'), (34, 'La Navidad en el cerco'), (36, 'El final'), (38, 'El mariscal que se rindió'),
       (40, 'Los 91.000 prisioneros'), (42, 'El balance'), (44, 'Alemania: luto y «guerra total»'), (46, 'Por qué cambió la guerra'),
       (49, 'Paulus y Volgogrado'), (52, 'Conclusión')]
cap = ''
al_p = os.path.join(here, 'align.json')
if os.path.exists(al_p) and os.path.getsize(al_p) > 1000 and not os.path.exists(os.path.join(here, '.voz_falsa')):
    al = json.load(open(al_p)); starts, off = [], 0
    for s in spec['scenes']:
        starts.append(al['character_start_times_seconds'][min(off, len(al['characters']) - 1)]); off += len(s['say'].strip()) + 1
    mmss = lambda t: f'{int(t // 60)}:{int(t % 60):02d}'
    cap = '⏱️ Capítulos\n' + '\n'.join(f'{mmss(0 if i == 0 else max(0, starts[i] - 0.25))} {t}' for i, t in CAP) + '\n\n'
sys.path.insert(0, os.path.join(here, '..', '..', 'engine')); import creditos
CRED = creditos.bloque(here, spec)
titulo = 'Stalingrado: la batalla que se luchó casa por casa'
desc = f"""Otoño de 1942: en Stalingrado, a orillas del Volga, alemanes y soviéticos luchan por cada calle, cada casa y cada escalera. Cinco meses después, el 6.º Ejército alemán ha dejado de existir. En este documental: la ofensiva de Hitler hacia el petróleo del Cáucaso, la orden «ni un paso atrás», el bombardeo del 23 de agosto, Chuikov y la «guerra de las ratas», la casa de Pávlov, la Operación Urano, el puente aéreo de Göring, el rescate fallido de Manstein, la rendición de Paulus y el destino de los 91.000 prisioneros.

📌 Capítulo 9 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Operación Barbarroja. Próximo: Pearl Harbor.

{cap}📚 Fuentes
- Encyclopaedia Britannica y EBSCO Research Starters: batalla de Stalingrado, Operación Urano, rendición de Paulus
- World History Encyclopedia: batalla de Stalingrado (prisioneros, cronología)
- Orden n.º 227 del Comisariado del Pueblo de Defensa (28 de julio de 1942)
- Deutsches Historisches Museum (LeMO) y German History in Documents (GHI): luto nacional y discurso de la «guerra total» (18 de febrero de 1943)
- Estudios sobre el puente aéreo de Stalingrado (Air University, Osprey): toneladas necesarias y entregadas
Muchas cifras de Stalingrado son estimaciones y varían según la fuente: soldados cercados (entre 250.000 y 300.000), víctimas civiles del bombardeo del 23 de agosto, bajas totales (cerca de 2 millones) y prisioneros que volvieron a casa (unos 5.000-6.000). Usamos las más citadas y formulaciones prudentes. Los 200 enemigos atribuidos al francotirador Vasili Záitsev son cifras de la propaganda soviética.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #stalingrado #documental #historiaenespañol"""
tags = 'stalingrado, batalla de stalingrado, segunda guerra mundial, frente oriental, paulus, chuikov, zhukov, operacion urano, sexto ejercito, volgogrado, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
