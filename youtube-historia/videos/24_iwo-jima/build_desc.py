# Genera descripcion.txt del episodio 24. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '23 de febrero de 1945'), (2, 'La isla del azufre'), (5, 'Kuribayashi y los túneles'), (10, 'El desembarco'), (15, 'Suribachi'),
       (17, 'Las dos banderas'), (23, 'La foto'), (26, 'La batalla sigue'), (34, 'El final'), (40, 'Los hombres de la foto'),
       (45, 'El símbolo'), (51, 'Conclusión')]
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
titulo = 'Iwo Jima: la foto que se convirtió en símbolo (y lo que no cuenta)'
desc = f"""19 de febrero - 26 de marzo de 1945: unos 70.000 marines desembarcan en una isla volcánica de 21 km² defendida por unos 21.000 japoneses escondidos en túneles. Cuatro días después, una bandera en lo alto del monte Suribachi da lugar a la foto más famosa de la guerra. En este documental: el general Kuribayashi y su fortaleza subterránea, el desembarco, las dos banderas, la foto de Joe Rosenthal y la película en color de Bill Genaust, los code talkers navajos, el precio de la batalla y los nombres equivocados de la foto, corregidos en 2016 y 2019.

📌 Capítulo 24 de la serie sobre la Segunda Guerra Mundial. Anterior: Juicios de Núremberg.

{cap}📚 Fuentes
- National Park Service / USMC History Division: «Closing In: Marines in the Seizure of Iwo Jima» (J. H. Alexander)
- Marine Corps University; National WWII Museum; Encyclopaedia Britannica
- Associated Press (Joe Rosenthal); informes del Cuerpo de Marines sobre los hombres de la foto (2016 y 2019)
Las cifras de bajas son aproximadas y varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #iwojima #pacifico #documental"""
tags = 'iwo jima, batalla de iwo jima, bandera de iwo jima, monte suribachi, joe rosenthal, kuribayashi, ira hayes, marines, guerra del pacífico, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
