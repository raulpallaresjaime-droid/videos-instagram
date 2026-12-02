# Genera descripcion.txt del episodio 26. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '22 de diciembre de 1944'), (2, 'La última apuesta de Hitler'), (8, 'El frente tranquilo'), (10, 'El ataque del 16 de diciembre'), (15, 'Los falsos soldados de Skorzeny'),
       (17, 'Malmedy y Wereth'), (21, 'Bastogne'), (25, '«Nuts!»'), (30, 'Patton y el cielo despejado'), (34, 'Sin gasolina'), (42, 'El precio'), (45, 'Memoria'), (47, 'Conclusión')]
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
titulo = 'Batalla de las Ardenas: la última apuesta de Hitler'
desc = f"""16 de diciembre de 1944: más de 200.000 soldados alemanes atacan por sorpresa a través de los bosques nevados de las Ardenas. Es la última gran ofensiva de Hitler en el oeste y la mayor batalla del ejército de Estados Unidos en la Segunda Guerra Mundial. En este documental: el plan para llegar a Amberes, los falsos soldados de Skorzeny, los crímenes de Malmedy y Wereth, el cerco de Bastogne y la respuesta «Nuts!» del general McAuliffe, el giro de Patton, el cielo que se despejó el 23 de diciembre y el precio de la batalla.

📌 Capítulo 26 de la serie sobre la Segunda Guerra Mundial. Anterior: Operación Valquiria. Próximo: El Alamein.

{cap}📚 Fuentes
- US Army Center of Military History; National WWII Museum
- NARA, Prologue Magazine («The Battle of the Bulge», 2014); United States Holocaust Memorial Museum
- Encyclopaedia Britannica
Las cifras de bajas son aproximadas y varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #ardenas #bastogne #documental"""
tags = 'batalla de las ardenas, bastogne, battle of the bulge, mcauliffe nuts, patton, malmedy, 101 aerotransportada, ofensiva de las ardenas, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
