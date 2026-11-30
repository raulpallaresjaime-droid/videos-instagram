# Genera descripcion.txt del episodio 19. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, 'De Hitler a la Luna'), (2, 'Las «armas milagrosas»'), (4, 'V-1 y V-2'), (7, 'Peenemünde y Von Braun'), (10, 'Mittelbau-Dora: el precio'),
       (16, 'La V-2 en guerra'), (20, 'Otras armas'), (23, 'La liberación de Dora'), (24, 'La caza de cerebros'), (27, 'Operación Paperclip'),
       (31, 'Los casos incómodos'), (35, 'Los soviéticos: Operación Osoaviajim'), (39, 'Por el mundo'), (42, 'España: Messerschmitt, el Saeta y el Buchón'),
       (47, 'Juicio y memoria'), (51, 'Conclusión')]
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
titulo = 'Armas nazis: qué fue de ellas tras la derrota (de la V-2 a la NASA)'
desc = f"""La V-2 de Hitler fue el primer misil de la historia y el primer objeto humano en llegar al espacio. Para fabricarla murieron al menos 10.000 presos en los túneles de Mittelbau-Dora: más gente de la que mató al usarse. Después, Estados Unidos y la URSS se repartieron los cohetes y a sus creadores. En este documental: Peenemünde, Wernher von Braun y las SS, la Operación Paperclip, la Operación Osoaviajim, el camino hasta el Saturno V y el Sputnik, y el rastro en España: Messerschmitt en Sevilla, el HA-200 Saeta y el Buchón.

📌 Capítulo 19 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Día D. Próximo: ¿Y si Alemania hubiera ganado?

{cap}📚 Fuentes
- Smithsonian National Air and Space Museum (Michael Neufeld): la V-2, Von Braun y el trabajo esclavo
- Memorial de Mittelbau-Dora y United States Holocaust Memorial Museum (USHMM)
- NASA History Office; US National Archives (Operación Paperclip)
- Encyclopaedia Britannica: Operación Osoaviajim, Hispano Aviación y el HA-1112 Buchón
Cifras aproximadas: las muertes por la V-2 varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #v2 #vonbraun #documental"""
tags = 'v2, armas nazis, wernher von braun, operación paperclip, mittelbau dora, peenemünde, saturno v, nasa, carrera espacial, messerschmitt, buchón, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
