# Genera descripcion.txt del episodio 29. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '15 de marzo de 1938'), (2, 'Austria después de 1918'), (5, 'Hitler, el austriaco'), (8, 'Dollfuss y Mussolini'), (13, 'Berchtesgaden'), (17, 'El plebiscito de Schuschnigg'),
       (20, '11 de marzo: los ultimátums'), (26, 'La entrada'), (31, 'Heldenplatz'), (33, 'La otra cara'), (42, 'El 99,7 %'), (45, 'Mauthausen'), (49, 'Qué fue de ellos'), (52, '¿La primera víctima?'), (56, 'Conclusión')]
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
# Agrupar créditos de dominio público para no pasar de 5.000 caracteres con los capítulos
_l = CRED.split('\n'); _pel, _pd, _resto = [], [], []
for x in _l:
    if x.endswith(' (película, dominio público en EE. UU.; vía Wikimedia Commons)'): _pel.append(x[2:].split(' (película')[0])
    elif x.endswith(' (dominio público)'): _pd.append(x[2:-len(' (dominio público)')])
    else: _resto.append(x)
CRED = '\n'.join([_resto[0], '- Películas (dominio público en EE. UU.): ' + '; '.join(_pel), '- Fotos de dominio público: ' + '; '.join(_pd)] + _resto[1:])
titulo = 'Anschluss: el día que Austria desapareció'
desc = f"""12 de marzo de 1938: las tropas alemanas entran en Austria y nadie dispara. Tres días después, Hitler anuncia en la plaza de los Héroes de Viena que su patria ya no existe. En este documental: la pequeña Austria nacida en 1918, el asesinato de Dollfuss, la reunión de Berchtesgaden, el plebiscito que Schuschnigg no pudo celebrar, las llamadas de Göring, la entrada entre flores y la otra cara de los aplausos: las aceras fregadas, los trenes a Dachau, Freud, Mauthausen y el mito de «la primera víctima».

📌 Capítulo 29 de la serie sobre la Segunda Guerra Mundial. Anterior: El puente de Remagen. Próximo: Dunkerque.

{cap}📚 Fuentes
- United States Holocaust Memorial Museum (USHMM); DÖW, Archivo de Documentación de la Resistencia Austriaca
- Memorial de Mauthausen; Casa de la Historia de Austria
- Actas del juicio de Núremberg; Departamento de Estado de EE. UU. (FRUS, 1938); Encyclopaedia Britannica
Algunas cifras (detenidos, asistentes, víctimas) son aproximadas y varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #anschluss #austria #documental"""
tags = 'anschluss, anexión de austria, austria 1938, hitler viena, heldenplatz, schuschnigg, seyss-inquart, mauthausen, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
