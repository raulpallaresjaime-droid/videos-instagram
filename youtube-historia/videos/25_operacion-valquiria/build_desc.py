# Genera descripcion.txt del episodio 25. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '20 de julio de 1944, 12:42'), (2, 'La resistencia en el ejército'), (4, 'Los intentos anteriores'), (8, 'Stauffenberg'), (12, 'El plan Valquiria'),
       (17, 'El atentado'), (25, 'Berlín: el golpe'), (32, 'La noche del Bendlerblock'), (36, 'La venganza'), (44, '¿Por qué falló?'), (46, 'Traidores o héroes'), (51, 'Conclusión')]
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
titulo = 'Operación Valquiria: el atentado que casi mata a Hitler'
desc = f"""20 de julio de 1944, 12:42: una bomba escondida en un maletín explota a menos de dos metros de Hitler en la Guarida del Lobo. Hitler sobrevive. En este documental: la resistencia dentro del ejército alemán, Georg Elser y los intentos anteriores, el coronel Claus von Stauffenberg, el plan Valquiria para tomar Berlín, las casualidades que salvaron a Hitler, la noche del Bendlerblock, la venganza del régimen (Freisler, Plötzensee, la «responsabilidad de sangre») y cómo la Alemania de posguerra pasó de llamarlos traidores a honrarlos.

📌 Capítulo 25 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Iwo Jima.

{cap}📚 Fuentes
- Gedenkstätte Deutscher Widerstand (Memorial de la Resistencia Alemana), Berlín
- Bundesarchiv: «Attentat auf Adolf Hitler»; Deutsches Historisches Museum (LeMO)
- United States Holocaust Memorial Museum; Encyclopaedia Britannica
- Bundeszentrale für politische Bildung: el proceso contra Remer (Brunswick, 1952) y Fritz Bauer
Las cifras de detenidos y ejecutados son aproximadas y varían según las fuentes.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #stauffenberg #operacionvalquiria #documental"""
tags = 'operación valquiria, stauffenberg, atentado contra hitler, 20 de julio de 1944, guarida del lobo, wolfsschanze, resistencia alemana, bendlerblock, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
