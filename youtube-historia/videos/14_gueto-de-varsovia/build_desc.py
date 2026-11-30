# Genera descripcion.txt del episodio 11. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '2.000 contra 700'), (2, 'La mayor comunidad judía de Europa'), (5, 'El muro'), (8, 'El puente de Chlodna'), (9, 'El hambre como arma'),
       (13, 'La vida que resistía: Ringelblum y Szpilman'), (17, 'El Judenrat'), (18, 'La gran deportación'), (21, 'Janusz Korczak y sus niños'),
       (24, 'El pianista'), (25, '265.000 a Treblinka'), (26, 'La decisión de luchar'), (29, 'Enero de 1943'), (31, 'El levantamiento'),
       (35, 'Quemar el gueto'), (37, 'El informe Stroop'), (39, 'Mila 18'), (41, 'El final'), (44, 'Al otro lado del muro: Irena Sendler'),
       (47, 'Qué fue de ellos'), (51, 'Willy Brandt de rodillas'), (52, 'El gueto hoy'), (53, 'Conclusión')]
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
titulo = 'Gueto de Varsovia: el levantamiento de los que no tenían nada que perder'
desc = f"""19 de abril de 1943: unos 2.000 soldados alemanes con tanques entran en el gueto de Varsovia para vaciarlo. Los esperan unos 700 jóvenes con pistolas y cócteles molotov, sin ninguna esperanza de ganar. En este documental: el muro y el hambre, los niños contrabandistas, el archivo secreto de Ringelblum, el pianista Wladyslaw Szpilman, la gran deportación a Treblinka, Janusz Korczak y sus huérfanos, Mordejai Anielewicz, el informe Stroop, Mila 18, Irena Sendler y el gesto de Willy Brandt.

📌 Capítulo 14 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Las SS por dentro. Próximo: Kursk.

{cap}📚 Fuentes
- United States Holocaust Memorial Museum (USHMM): el gueto de Varsovia, las deportaciones, el levantamiento y Janusz Korczak
- Yad Vashem: Justos entre las Naciones (Irena Sendler) y testimonios
- Museo POLIN de la Historia de los Judíos Polacos e Instituto Histórico Judío (archivo Ringelblum, Memoria del Mundo de la UNESCO)
- Instituto de la Memoria Nacional de Polonia (IPN): Janusz Korczak y los orfanatos
- Encyclopaedia Britannica: el levantamiento y la destrucción del gueto
Las cifras de población, deportados y combatientes son aproximadas y varían según la fuente; usamos las del USHMM. Las fotos del gueto de 1941 son de fotógrafos de propaganda alemanes y las de 1943 proceden del informe de Stroop: se muestran como prueba de lo que ocurrió. Los clips de Varsovia son del asedio de 1939 (Julien Bryan, en «Why We Fight»).

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #holocausto #guetodevarsovia #documental #historiaenespañol"""
tags = 'gueto de varsovia, levantamiento del gueto de varsovia, holocausto, segunda guerra mundial, janusz korczak, irena sendler, el pianista, treblinka, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
