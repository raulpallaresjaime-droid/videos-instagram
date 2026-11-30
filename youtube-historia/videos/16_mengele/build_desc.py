# Genera descripcion.txt del episodio 16. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, 'Una playa de Brasil, 1979'), (2, 'Günzburg: un hijo de buena familia'), (4, 'Verschuer y la «higiene racial»'), (6, 'Llegada a Auschwitz'),
       (9, 'La selección en la rampa'), (11, 'Los judíos de Hungría'), (12, '«Zwillinge»: los gemelos'), (17, 'Los otros médicos'), (19, 'El campo gitano'),
       (21, 'La huida'), (24, 'El juicio de los médicos y el Código de Núremberg'), (26, 'Argentina'), (29, 'Paraguay y la caza de Eichmann'),
       (31, 'Brasil'), (36, 'La visita de Rolf'), (38, 'La exhumación'), (41, 'Eva y Miriam Mozes'), (45, 'El perdón'), (47, 'Los que nunca fueron juzgados'),
       (50, 'Conclusión')]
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
titulo = 'Mengele: el «ángel de la muerte» de Auschwitz que nunca fue juzgado'
desc = f"""Josef Mengele decidía en la rampa de Auschwitz quién vivía y quién moría, y usó a cientos de gemelos, casi todos niños, como cobayas. Después escapó durante 34 años: Baviera, Argentina, Paraguay y Brasil, donde murió en 1979 con otro nombre. En este documental: su origen en Günzburg, su mentor Verschuer, la selección, los gemelos, el campo gitano, la huida, el juicio de los médicos de Núremberg, la caza de nazis, la exhumación de 1985 y la historia de Eva y Miriam Mozes.

📌 Capítulo 16 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Kursk. Próximo: La liberación de Auschwitz.

{cap}📚 Fuentes
- United States Holocaust Memorial Museum (USHMM): Josef Mengele, experimentos médicos, el juicio de los médicos y el Código de Núremberg
- Memorial y Museo de Auschwitz-Birkenau: la selección, los gemelos y el campo de los gitanos
- Gerald L. Posner y John Ware, «Mengele: The Complete Story»; David G. Marwell, «Mengele: Unmasking the Angel of Death»
- CANDLES Holocaust Museum (Eva Mozes Kor) y Encyclopaedia Britannica
Cifras aproximadas. Sin imágenes explícitas: la historia se cuenta desde las víctimas.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #holocausto #mengele #auschwitz #documental"""
tags = 'mengele, josef mengele, auschwitz, holocausto, segunda guerra mundial, gemelos de mengele, eva mozes kor, nazis en argentina, código de núremberg, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
