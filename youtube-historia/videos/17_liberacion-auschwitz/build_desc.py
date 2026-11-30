# Genera descripcion.txt del episodio 17. Los capítulos (⏱️) se calculan con los tiempos reales de la voz:
# mientras no exista align.json (voz del 3 de diciembre) la descripción sale sin ellos.
import os, json, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json')))
CAP = [(0, '27 de enero de 1945'), (2, 'Enero de 1945: la ofensiva soviética'), (5, 'Borrar las huellas'), (7, 'La revuelta del Sonderkommando'),
       (9, 'La última lista'), (12, 'Las marchas de la muerte'), (14, 'Los que se quedaron'), (17, 'Primo Levi'), (19, 'El 27 de enero'),
       (24, 'Lo que encontraron'), (27, '«Canadá»'), (30, 'Otto Frank'), (33, 'Después de la liberación'), (37, 'La película'),
       (39, 'Verdad y propaganda: 4 millones o 1,1'), (43, 'Las marchas siguen'), (46, 'Memoria'), (50, 'Los últimos testigos'), (53, 'Conclusión')]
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
titulo = 'Liberación de Auschwitz: lo que encontraron los soldados el 27 de enero de 1945'
desc = f"""27 de enero de 1945: soldados soviéticos entran en Auschwitz. Encuentran a unas 7.000 personas con vida, entre ellas más de 500 niños, y almacenes llenos de ropa, zapatos, gafas y siete toneladas de pelo humano. Días antes, las SS habían sacado a unos 56.000 presos en las marchas de la muerte y volado los crematorios para borrar las pruebas. En este documental: la última lista, Primo Levi, los primeros soldados, Otto Frank, la película soviética, la cifra falsa de 4 millones y cómo el 27 de enero se convirtió en el Día de la Memoria del Holocausto.

📌 Capítulo 17 de la serie sobre el nazismo y la Segunda Guerra Mundial. Anterior: Mengele. Próximo: Día D.

{cap}📚 Fuentes
- Memorial y Museo de Auschwitz-Birkenau: evacuación, marchas de la muerte y liberación del campo
- United States Holocaust Memorial Museum (USHMM) y Yad Vashem
- Franciszek Piper, «Ilu ludzi zginęło w KL Auschwitz» (1992): el número de víctimas
- Primo Levi, «Si esto es un hombre» y «La tregua»
Cifras aproximadas. Sin imágenes explícitas: la película soviética de 1945 se muestra solo en planos de supervivientes, objetos y lugares.

{CRED}

Contenido histórico y educativo. Este canal no hace apología de ninguna ideología: contamos la historia para que no se repita.

#historia #holocausto #auschwitz #27deenero #documental"""
tags = 'liberación de auschwitz, auschwitz, 27 de enero, holocausto, marchas de la muerte, primo levi, otto frank, segunda guerra mundial, día de la memoria del holocausto, documental, historia'

open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n\nETIQUETAS\n{tags}\n")
print('OK descripcion.txt ·', len(titulo), 'car. título ·', len(desc), 'car. descripción', '(con capítulos)' if cap else '(sin capítulos: falta la voz)')
