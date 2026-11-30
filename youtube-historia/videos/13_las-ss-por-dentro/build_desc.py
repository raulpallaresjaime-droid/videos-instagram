# Genera descripcion.txt del episodio 11. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, 'El contable de Auschwitz'), (2, 'De guardaespaldas a ejército'), (5, 'La Noche de los Cuchillos Largos'), (7, 'La selección racial'),
       (10, 'Quiénes entraban'), (13, 'El adoctrinamiento'), (17, 'La escuela de Dachau'), (21, 'De los campos al frente'), (22, 'Escuelas y castillo'),
       (24, 'La empresa de las SS y las vigilantes'), (26, 'La Waffen-SS: Oradour y Malmedy'), (30, 'Los Einsatzgruppen'), (33, 'Himmler en Minsk'),
       (35, 'Aquellos hombres grises: el Batallón 101'), (40, 'Se podía decir que no'), (41, 'El experimento de Milgram'), (43, 'El discurso de Posen'),
       (46, 'Gröning en Auschwitz'), (48, 'Los que nunca fueron juzgados'), (51, 'Núremberg y el final de Himmler'), (53, 'Conclusión')]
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
titulo = 'Las SS por dentro: así convertían a jóvenes normales en verdugos'
desc = f"""En 2015, un anciano de 94 años fue condenado como cómplice de 300.000 asesinatos. Había sido empleado de banca y, en Auschwitz, contaba el dinero robado a los deportados. ¿Cómo una organización convertía a jóvenes corrientes en piezas de la maquinaria del Holocausto? En este documental, con enfoque crítico: el origen de las SS, la selección racial, el adoctrinamiento, la «escuela» de Dachau, Oradour y Malmedy, los Einsatzgruppen, el Batallón 101 de Policía, el experimento de Milgram, el discurso de Himmler en Posen y el juicio a Oskar Gröning.

📌 Capítulo 13 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Midway. Próximo: el gueto de Varsovia.

{cap}📚 Fuentes
- United States Holocaust Memorial Museum (USHMM): historia de las SS, Einsatzgruppen, Oradour-sur-Glane, Malmedy
- Memorial y Museo de Auschwitz-Birkenau: la guarnición de las SS y los juicios
- Christopher R. Browning, «Aquellos hombres grises» (Ordinary Men): el Batallón 101 y Józefów
- Nuremberg Trials Project (Harvard) y National WWII Museum: juicio de los Einsatzgruppen y discurso de Posen (documento 1919-PS)
- Stanley Milgram, «Obediencia a la autoridad»; prensa sobre el juicio de Lüneburg (2015)
Las cifras de miembros de las SS varían según la fuente. Las imágenes de desfiles proceden de «Why We Fight», la serie del Gobierno de EE. UU. que las usaba para denunciar el régimen. Este vídeo no glorifica ninguna organización: explica cómo funcionaba para entender cómo se llegó al crimen.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #holocausto #segundaguerramundial #documental #historiaenespañol"""
tags = 'ss, las ss, himmler, holocausto, segunda guerra mundial, nazismo, auschwitz, batallon 101, milgram, groning, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
