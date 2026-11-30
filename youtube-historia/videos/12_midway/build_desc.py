# Genera descripcion.txt del episodio 12. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '10:22'), (2, 'Japón, imparable'), (4, 'El ataque Doolittle'), (5, 'El plan de Yamamoto'), (9, 'La batalla del mar del Coral'),
       (11, 'Los descifradores: «AF tiene poca agua»'), (16, 'Nimitz y el Yorktown en tres días'), (19, 'Fletcher y Spruance'), (20, 'El ataque a Midway'),
       (23, 'El dilema de Nagumo'), (28, 'Spruance no espera'), (29, 'Los torpederos'), (30, 'Torpedo 8 y George Gay'), (33, 'McClusky y la estela'),
       (35, 'Los cinco minutos'), (38, 'El Hiryu contraataca'), (42, 'La trampa nocturna'), (44, 'El final del Yorktown'), (45, 'El balance'),
       (47, 'La derrota oculta'), (48, 'Por qué cambió la guerra'), (51, '¿Suerte?'), (53, 'Rochefort, Gay y John Ford'), (55, 'Midway hoy'), (56, 'Conclusión')]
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
titulo = 'Midway: los 5 minutos que cambiaron la guerra del Pacífico'
desc = f"""4 de junio de 1942, 10:22 de la mañana. En unos cinco minutos, los bombarderos en picado estadounidenses dejan en llamas tres de los cuatro portaaviones que habían atacado Pearl Harbor. En este documental: el plan de Yamamoto, los descifradores de Pearl Harbor y la trampa del agua dulce, el Yorktown reparado en tres días, el dilema de Nagumo, el sacrificio de los torpederos (Torpedo 8 y George Gay), McClusky y la estela del destructor, el contraataque del Hiryu y por qué Japón ya no pudo recuperarse.

📌 Capítulo 12 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Wannsee. Próximo: Las SS por dentro.

{cap}📚 Fuentes
- Naval History and Heritage Command (US Navy): H-Grams sobre Midway, testimonio de George Gay, informes de combate
- National Security Agency (NSA) y Navy Region Hawaii: Station Hypo, Joseph Rochefort y el mensaje «AF tiene poca agua»
- NAVSEA (astillero de Pearl Harbor): la reparación del Yorktown
- Encyclopaedia Britannica: balance de la batalla
- National Archives (NARA): «The Battle of Midway» (John Ford, 1942)
Las bajas varían según la fuente (unos 3.000 muertos japoneses y 307 estadounidenses). Las horas exactas del ataque en picado difieren unos minutos entre los informes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #midway #documental #historiaenespañol"""
tags = 'midway, batalla de midway, 1942, segunda guerra mundial, guerra del pacifico, portaaviones, yamamoto, nimitz, nagumo, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
