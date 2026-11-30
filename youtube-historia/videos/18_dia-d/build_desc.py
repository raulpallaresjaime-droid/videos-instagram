# Genera descripcion.txt del episodio 18. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '6 de junio de 1944, 6:30'), (2, 'Un segundo frente'), (5, 'El Muro del Atlántico y Rommel'), (8, 'El engaño: Operación Fortitude'),
       (11, 'Garbo, el espía español'), (15, 'La preparación'), (17, 'El tiempo y la decisión de Eisenhower'), (21, 'El enemigo dormía'),
       (23, 'La noche de los paracaidistas'), (27, 'La flota'), (29, 'Omaha la sangrienta'), (33, 'Pointe du Hoc'), (34, 'Utah, Gold, Sword y Juno'),
       (38, 'La respuesta alemana'), (41, 'El precio'), (44, 'La batalla de Normandía'), (47, 'La Nueve: españoles en París'), (50, 'Hoy'), (53, 'Conclusión')]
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
titulo = 'Día D: las 24 horas que decidieron el destino de Europa'
desc = f"""6 de junio de 1944: unos 156.000 soldados aliados desembarcan en Normandía con la mayor flota de la historia. En este documental: el Muro del Atlántico de Rommel, la Operación Fortitude y Garbo (el espía español que engañó a Hitler), la decisión de Eisenhower, los paracaidistas, Omaha la sangrienta, Pointe du Hoc, las playas británicas y canadienses, el precio en vidas (también civiles) y la Nueve, los republicanos españoles que entraron primero en París.

📌 Capítulo 18 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: La liberación de Auschwitz. Próximo: Las armas nazis.

{cap}📚 Fuentes
- The National WWII Museum (Nueva Orleans) y Naval History and Heritage Command (US Navy)
- American Battle Monuments Commission (Pointe du Hoc, cementerio de Colleville)
- MI5: el agente Garbo (Juan Pujol García)
- Mémorial de Caen y Chemins de mémoire (víctimas civiles); Ayuntamiento de París (La Nueve)
Las cifras de bajas varían según las fuentes: damos valores aproximados.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #diad #normandia #documental"""
tags = 'día d, desembarco de normandía, normandía, omaha beach, 6 de junio de 1944, garbo, juan pujol, la nueve, segunda guerra mundial, eisenhower, rommel, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
