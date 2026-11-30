# Genera descripcion.txt del episodio 11. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, 'Noventa minutos, once millones'), (2, 'La villa junto al lago'), (3, 'El asesinato ya había empezado'), (5, 'Einsatzgruppen y Babi Yar'),
       (7, 'Chelmno y los primeros trenes'), (9, '¿Por qué una reunión?'), (11, 'Reinhard Heydrich'), (13, 'La reunión aplazada'), (15, 'Los quince'),
       (17, 'Adolf Eichmann'), (19, 'Empieza la reunión'), (22, 'La lista de los 11 millones'), (25, 'Salónica y Sanz Briz'), (27, 'El lenguaje del acta'),
       (30, 'Theresienstadt'), (32, 'Los «mestizos»'), (35, 'Coñac junto a la chimenea'), (36, 'El acta y la copia número 16'), (39, 'Después de Wannsee'),
       (43, 'Heydrich y Lidice'), (45, 'Qué fue de los quince'), (47, 'Eichmann y la banalidad del mal'), (49, 'La villa hoy'), (50, 'Conclusión')]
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
titulo = 'Wannsee: la reunión de 90 minutos que organizó el Holocausto'
desc = f"""20 de enero de 1942: quince altos cargos nazis se reúnen en una villa junto a un lago de Berlín. Café, coñac y unos 90 minutos para coordinar el asesinato de 11 millones de judíos europeos, España incluida. En este documental: lo que ya estaba pasando (Einsatzgruppen, Babi Yar, Chelmno), Heydrich y Eichmann, la lista país por país, el lenguaje del acta («evacuación», «tratados en consecuencia»), Theresienstadt, los judíos sefardíes de Salónica, Ángel Sanz Briz, la copia número 16 que sobrevivió, Lidice y qué fue de los quince hombres de la mesa.

📌 Capítulo 11 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Pearl Harbor. Próximo: Midway.

{cap}📚 Fuentes
- Haus der Wannsee-Konferenz (memorial y museo): la reunión, los participantes y el acta
- United States Holocaust Memorial Museum (USHMM): conferencia de Wannsee, Einsatzgruppen, Babi Yar, Chelmno, Theresienstadt, Salónica, Sanz Briz
- Yad Vashem: Justos entre las Naciones (Ángel Sanz Briz) y deportaciones
- German History in Documents and Images (GHI Washington): texto del acta y carta de Göring del 31 de julio de 1941
- Deutsches Historisches Museum y Britannica: biografías de los participantes
Las cifras son las del acta (que exageraba algunas) y las del USHMM. Las palabras de Hitler del 12 de diciembre de 1941 se conocen por el diario de Goebbels; lo que se dijo en la reunión más allá del acta, por el testimonio de Eichmann en 1961.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #holocausto #wannsee #documental #historiaenespañol"""
tags = 'wannsee, conferencia de wannsee, holocausto, solucion final, heydrich, eichmann, segunda guerra mundial, nazismo, sanz briz, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
