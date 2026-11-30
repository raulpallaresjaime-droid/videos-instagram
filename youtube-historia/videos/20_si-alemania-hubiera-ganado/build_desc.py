# Genera descripcion.txt del episodio 20. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, 'Berlín, 1950: lo que planearon'), (3, 'El «espacio vital»'), (6, 'Generalplan Ost'), (12, 'Los que se quedaran'), (15, 'No era teoría: Zamosc'),
       (17, 'Trabajo esclavo'), (20, 'El Plan del Hambre'), (25, 'La lista de Wannsee'), (28, 'Si hubieran invadido Gran Bretaña'), (31, 'Los planes para España'),
       (34, 'África, América y el Gran Reich'), (36, 'Germania, la capital del mundo'), (41, 'La vida en el Reich'), (44, 'Lo que sí pasó'),
       (47, 'Qué fue de sus autores'), (49, 'Conclusión')]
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
titulo = '¿Y si Alemania hubiera ganado? Los planes reales de los nazis para Europa'
desc = f"""Sin inventar nada: solo con los documentos que dejaron los propios nazis. El Generalplan Ost preveía expulsar hacia Siberia a decenas de millones de eslavos; el Plan del Hambre calculaba que «sobraban» 20-30 millones de soviéticos; la lista de Wannsee incluía a los judíos de Gran Bretaña, Suiza o España; las SS tenían una lista negra para Londres; Hitler firmó planes para atravesar España hacia Gibraltar; y Speer diseñó Germania, una capital con una cúpula de 290 metros. Muchos de estos planes empezaron a aplicarse en los territorios ocupados.

📌 Capítulo 20 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Las armas nazis. Próximo: La batalla de Berlín.

{cap}📚 Fuentes
- Generalplan Ost y memorando de Erhard Wetzel (27-4-1942); exposición «Wissenschaft, Planung, Vertreibung» (DFG, 2006)
- Acta de la reunión de secretarios de Estado del 2-5-1941 (Plan del Hambre); diario de guerra de Franz Halder
- Protocolo de la conferencia de Wannsee (20-1-1942); Imperial War Museums (Sonderfahndungsliste G.B.)
- United States Holocaust Memorial Museum (USHMM), Deutsches Historisches Museum (DHM)
Todo lo que se cuenta como plan está documentado; lo que no se puede saber se dice como tal. Cifras aproximadas.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #generalplanost #nazis #documental"""
tags = 'y si alemania hubiera ganado, generalplan ost, plan del hambre, germania, albert speer, espacio vital, nazis, segunda guerra mundial, wannsee, historia alternativa, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
