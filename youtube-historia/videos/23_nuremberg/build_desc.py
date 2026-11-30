# Genera descripcion.txt del episodio 23. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '16 de octubre de 1946'), (2, '¿Fusilarlos o juzgarlos?'), (6, 'Los acusados'), (11, 'El juicio'), (15, 'Los testigos'),
       (23, 'La sentencia'), (27, 'El cianuro de Göring'), (29, 'Las ejecuciones'), (33, '¿Qué se hizo con los cuerpos?'), (38, 'Hess, Bormann y el verdugo'),
       (44, 'Después de Núremberg'), (48, 'Conclusión')]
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
titulo = 'Juicios de Núremberg: qué pasó con los cuerpos de los nazis ejecutados'
desc = f"""20 de noviembre de 1945: por primera vez, los dirigentes de un Estado se sientan en el banquillo por sus crímenes. Once meses después, doce condenas a muerte, una cápsula de cianuro y una operación secreta para que no quedara de ellos nada que venerar. En este documental: por qué se eligió Núremberg, los acusados, los testigos (entre ellos el español Francisco Boix), la sentencia, las ejecuciones del 16 de octubre de 1946 y lo que se hizo con los cuerpos y las cenizas. Sin imágenes de los ejecutados.

📌 Capítulo 23 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Dresde. Próximo: Iwo Jima.

{cap}📚 Fuentes
- United States Holocaust Memorial Museum (USHMM): el Tribunal Militar Internacional y la sentencia
- Memorium Nürnberger Prozesse (Museos de Núremberg)
- Harvard Law School, Nuremberg Trials Project; actas del Tribunal (Avalon Project, Yale)
- Encyclopaedia Britannica; Gustave M. Gilbert, «Diario de Núremberg»
Algunos detalles de la cremación y del lugar donde se esparcieron las cenizas varían según las fuentes; se cuentan con prudencia.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #segundaguerramundial #nuremberg #juiciosdenuremberg #documental"""
tags = 'juicios de nuremberg, nuremberg, tribunal militar internacional, goring, rudolf hess, ribbentrop, sala 600, crímenes contra la humanidad, segunda guerra mundial, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
