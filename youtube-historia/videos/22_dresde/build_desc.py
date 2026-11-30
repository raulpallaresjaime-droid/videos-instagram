# Genera descripcion.txt del episodio 22. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '13 de febrero de 1945'), (2, 'La Florencia del Elba'), (7, 'La guerra contra las ciudades'), (12, '¿Por qué Dresde?'), (14, 'La noche'),
       (19, 'La tormenta de fuego'), (24, 'La Frauenkirche se derrumba'), (28, 'Vonnegut y Klemperer'), (32, '¿Cuántos murieron?'), (37, 'El debate'),
       (42, 'La reconstrucción'), (48, 'Conclusión')]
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
titulo = 'Dresde: el bombardeo que todavía divide a los historiadores'
desc = f"""13-15 de febrero de 1945: más de mil bombarderos británicos y estadounidenses arrasan el centro de Dresde con una tormenta de fuego. La propaganda nazi habló de más de 200.000 muertos; la comisión de historiadores de la ciudad concluyó en 2010 que murieron hasta 25.000 personas. En este documental: Guernica, Hamburgo y la guerra contra las ciudades, por qué se eligió Dresde, la noche del bombardeo, Kurt Vonnegut y Victor Klemperer, la manipulación de las cifras, el debate sobre si fue un crimen de guerra y la reconstrucción de la Frauenkirche.

📌 Capítulo 22 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Batalla de Berlín. Próximo: Juicios de Núremberg.

{cap}📚 Fuentes
- Comisión de Historiadores de la ciudad de Dresde, informe final (17-3-2010)
- RAF Museum; Air Force Historical Support Division (USAF)
- Frederick Taylor, «Dresde» (2004); International Churchill Society (memorando del 28-3-1945)
- Victor Klemperer, diarios; Kurt Vonnegut, «Matadero cinco»
Las cifras de la propaganda nazi y de David Irving están desmentidas por los historiadores.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #dresde #frauenkirche #documental"""
tags = 'dresde, bombardeo de dresde, dresde 1945, frauenkirche, tormenta de fuego, arthur harris, kurt vonnegut, guerra aérea, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
