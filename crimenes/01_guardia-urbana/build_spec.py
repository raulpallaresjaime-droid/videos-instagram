# Piloto de crímenes reales · El crimen de la Guardia Urbana (2017). Uso: python3 build_spec.py && python3 imagenes.py
# El texto de la voz sale de guion.md (líneas **VOZ:**), para que guion revisado y vídeo no se separen.
# Aquí van solo los rótulos de pantalla y la voz (parámetro: Raúl puede cambiarla).
# Normas: sin fotos de personas, nada sobre el cuerpo, versiones atribuidas, recreaciones rotuladas.
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
has = lambda n: os.path.exists(os.path.join(here, 'img', n + '.jpg'))

VOICE = 'JSouvZziOrLXZOlrsYkf'   # «Alma - Mystical Serenity» (elegida por Raúl, 6-12-2026). Cambiar aquí si se elige otra.
MODEL = 'eleven_v4'
SETTINGS = dict(stability=0.5, similarity_boost=0.75)

txt = open(os.path.join(here, 'guion.md')).read()
VOZ = {m.group(1): m.group(2).strip() for m in re.finditer(r'## (\S+) · .*?\n\*\*VOZ:\*\* (.*)', txt)}
ORDER = [m.group(1) for m in re.finditer(r'## (\S+) · .*?\n\*\*VOZ:\*\*', txt)]

def H(pos, *items):
    out = []
    for it in items:
        cls, cue, t = it[:3]; st = f' style="{it[3]}"' if len(it) > 3 else ''
        at = f'data-t="{cue}"' if isinstance(cue, (int, float)) else f'data-cue="{cue}"'
        out.append(f'<div class="{cls} in" {at}{st}>{t}</div>')
    return f'<div class="ov {pos}">' + ''.join(out) + '</div>'
def timeline(items):
    ev = ''.join(f'<div class="e in" data-cue="{c}"><div class="d">{d}</div><div class="t">{t}</div></div>' for d, t, c in items)
    return f'<div class="ov center"><div class="tl">{ev}</div></div>'
G = 'margin-top:30px'
REC = ('tag', 0, 'Recreación')
VER = lambda who: ('tag', 0, f'Versión de {who}')
T, I, M = 'tension', 'inquietud', 'melancolia'

# id: (mood, bg o None = fondo oscuro, html)
D = {
 '0': (T, 'foix', H('center', ('date', 0, '4 de mayo de 2017'), ('big', 0.3, 'Foix'), ('h3 red tw', 'dos policias', 'Dos policías', G))),
 '1': (M, None, '<div class="ov center"><div class="tag in" data-t="0.3">Caso 1</div><div class="h1 in tw" data-t="0.6">El crimen de la<br>Guardia Urbana</div>'
                '<div class="rule in" data-t="0.9"></div><div class="h3 dim in" data-cue="las sentencias">Solo lo que dicen las sentencias</div></div>'),
 '2': (M, None, H('center', ('h2 tw', 'pedro rodriguez', 'Pedro Rodríguez'), ('h3 dim', 'tenia 38 anos', '38 años · agente de la Guardia Urbana'), ('h3 amber', 'del garraf', 'Vivía en el Garraf', G))),
 '3': (I, None, H('center', ('h3', 'rosa peral', 'Rosa Peral · agente'), ('h3', 'albert lopez', 'Albert López · agente'), ('h2 red tw', 'un triangulo', 'Un triángulo sentimental', G))),
 '3b': (I, 'gu_coche', H('left', ('h3', 'la policia municipal', 'Policía municipal de Barcelona'), ('h2 tw', 'eran companeros', 'Eran compañeros'), ('h3 amber', 'en 2013', '2013: Medalla de Honor al Mérito', G))),
 '4': (M, None, H('center', ('h3 dim', 'sus caras', 'Sin caras'), ('h2 tw', 'las fechas', 'Fechas · lugares · hechos probados', G))),
 '5': (T, None, H('center', ('date', 0.2, 'Noche del 1 al 2 de mayo de 2017'), ('h2 tw', 'en esa casa', 'Albert López estuvo en la casa'), ('h3 dim', 'un laberinto', 'Lo que pasó dentro: un laberinto', G))),
 '6': (T, None, H('center', ('tag', 0, 'Hechos probados'), ('h3', 'de comun acuerdo', 'De común acuerdo'), ('h3', 'dormido o descansando', 'Dormido o descansando'), ('h3 dim', 'segun recogio la prensa', '«Drogaron o medicaron», según la prensa'), ('h2 red tw', 'alevosia', 'Asesinato con alevosía', G))),
 '6b': (I, None, H('center', ('h2 tw', 'la alevosia', 'Alevosía'), ('h3', 'no pueda defenderse', 'La víctima no puede defenderse'), ('h3 amber', 'entre 15 y 25', 'Asesinato: 15 a 25 años', G))),
 '7': (I, None, H('center', ('h3 dim', 'no pudo precisar', '¿Quién de los dos?'), ('q', 'conjuntamente', '«Conjuntamente, o al menos uno de ellos»', G))),
 '8': (T, 'foix2', H('left', ('date', 'la noche siguiente', 'Noche del 2 al 3 de mayo'), ('h2 tw', 'pantano de foix', 'Pantano de Foix'), ('h3', 'quince kilometros', 'A unos 15 km de la casa', G))),
 '9': (T, 'mossos', H('left', ('date', 'el 4 de mayo', '4 de mayo de 2017'), ('h2 tw', 'mossos', 'Mossos d\'Esquadra'), ('h3 red', 'uno de los suyos', 'Era uno de los suyos', G))),
 '9b': (I, None, timeline([('1-2 mayo', 'La casa', 'la noche del 1 al 2'), ('2-3 mayo', 'Foix', 'del 2 al 3'), ('4 mayo', 'Hallazgo', 'el 4 de mayo aparece'), ('~12 mayo', 'Detenciones', 'llegan las detenciones')])),
 '10': (I, None, H('center', ('h3', 'las ultimas horas', 'Las últimas horas de Pedro'), ('h2 amber tw', 'incomoda', 'Una pregunta incómoda', G))),
 '11': (I, None, H('center', ('h3', 'llamadas', 'Llamadas'), ('h3', 'geolocalizaciones', 'Geolocalizaciones'), ('h3', 'vestigios', 'Vestigios · testigos'), ('h2 amber tw', 'juntos empezaron', 'Juntos dibujan una historia', G))),
 '11b': (T, None, H('center', REC, ('h3', 'una llamada perdida', 'Llamada perdida'), ('h3', 'cuatro minutos', 'Llamada · unos 4 minutos'), ('h3 red', 'telefono de prepago', 'Se activa un prepago'), ('h3 dim', 'quedo registrada', 'Según el veredicto del jurado', G))),
 '12': (T, 'prision', H('left', ('date', 'unos ocho dias', 'Mediados de mayo de 2017'), ('h2 tw', 'detuvieron', 'Detenidos'), ('h3', 'prision provisional', 'Prisión provisional', G))),
 '13': (I, None, H('center', ('h3', 'negaron los hechos', 'Primero, niegan los hechos'), ('h2 red tw', 'senalando al otro', 'Después, cada uno señala al otro', G))),
 '13b': (I, None, H('center', REC, ('h2 tw', 'una reconstruccion', 'La reconstrucción'), ('h3 dim', 'imposibles de encajar', 'Dos relatos imposibles de encajar', G))),
 '14': (I, None, H('center', VER('Rosa Peral'), ('h3', 'un hombre violento', 'Albert, «violento»'), ('h3', 'hacia las tres', 'Entró de madrugada'), ('h3', 'por celos', 'Mató a Pedro por celos'), ('h3 dim', 'le tenia miedo', 'Calló por miedo', G))),
 '15': (I, None, H('center', VER('Albert López'), ('h3', 'fue rosa', 'Fue Rosa'), ('h3', 'lo llamo', 'Rosa lo llamó, llorando'), ('h3', 'deshacerse del cuerpo', 'La ayudó después'), ('h3 dim', 'nego haberlo matado', 'No lo mató', G))),
 '16': (I, None, H('center', ('h2 tw', 'incompatibles', 'Dos versiones incompatibles'), ('h3 amber', 'en aquella casa', 'Coinciden: murió en la casa'), ('h3 red', 'quien lo mato', 'No coinciden: quién lo mató', G))),
 '17': (I, None, H('center', ('date', 0.2, '2017-2020'), ('h3', 'informes', 'Informes · forenses · teléfonos'), ('h2 tw', 'todas las televisiones', 'En todas las televisiones', G))),
 '18': (M, None, H('center', ('h2 tw', 'el ruido', 'El ruido'), ('h3 dim', 'no las vamos a repetir', 'Rumores que no repetiremos', G))),
 '19': (T, 'justicia', H('left', ('date', 'el 3 de febrero', '3 de febrero de 2020'), ('h2 tw', 'jurado popular', 'Jurado popular'), ('h3', 'veintiseis sesiones', '26 sesiones', G))),
 '19b': (I, None, H('center', ('big', 'cincuenta y siete', '57'), ('h3', 'cincuenta y siete', 'testigos'), ('h3 amber', 'treinta y ocho', '38 peritos · 15 forenses', G))),
 '20': (I, None, H('center', ('date', 'la segunda sesion', 'Segunda sesión'), ('h2 tw', 'testimonio de referencia', 'Testimonio de referencia'), ('h3 red', 'dejo fuera', 'No admitido', G))),
 '20b': (I, None, H('center', ('tag', 0, 'Según la prensa'), ('h3', 'una interna', 'Una interna declara'), ('h3 dim', 'no tenia por que', 'El jurado no tenía por qué creerla'), ('h3 amber', 'su inocencia', 'Rosa Peral: inocente, según su versión', G))),
 '20c': (I, None, H('center', ('date', 'el 11 de marzo', '11 de marzo de 2020'), VER('Rosa Peral'), ('h3', 'oyo golpes', 'Oyó golpes'), ('h3 dim', 'renego de ella', 'Reniega de la relación', G))),
 '21': (I, None, H('center', ('h3', 'la fiscalia', 'Fiscalía y familia de Pedro'), ('h2 red tw', 'hubo un plan', 'Hubo un plan', G))),
 '22': (I, None, H('center', ('h3', 'la absolucion', 'Las defensas piden la absolución'), ('h2 tw', 'el otro acusado', 'El culpable es el otro', G))),
 '22b': (I, None, H('center', ('h3 dim', 'ningun testigo', 'Sin testigos directos'), ('h2 tw', 'indicios', 'Indicios'), ('h3 amber', 'siete de los nueve', '7 de 9 votos', G))),
 '22c': (T, None, H('center', ('date', 'en marzo de 2020', 'Marzo de 2020'), ('h2 red tw', 'la pandemia', 'Llega la pandemia'), ('h3', 'wad-ras', 'Positivo en Wad-Ras'), ('h3 dim', 'cuarentena', 'Abogados y fiscal, en cuarentena', G))),
 '22d': (M, None, H('center', ('date', 'el 17 de marzo', '17 de marzo de 2020'), ('q', 'no cometiera una injusticia', '«Que no cometan una injusticia»'), ('h3 dim', 'por videoconferencia', 'Última palabra por videoconferencia', G))),
 '22e': (I, None, H('center', ('tag', 0, 'Así funciona'), ('h3', 'una lista de hechos', '1 · Lista de hechos'), ('h3', 'explicar brevemente', '2 · Votan y explican'), ('h3', 'siete votos de nueve', '3 · 7 de 9 en contra del acusado'), ('h3 amber', 'redacta la sentencia', '4 · El magistrado redacta la sentencia', G))),
 '23': (T, None, H('center', ('date', 0.2, '23 de marzo de 2020'), ('big red', 'culpables', 'Culpables'), ('h3', 'ocho votos', 'Rosa Peral: 8-1 · Albert López: 7-2', G))),
 '23b': (I, None, H('center', ('h3', 'aquella llamada', 'La llamada'), ('h3', 'el coche', 'El coche'), ('h3', 'el fuego', 'El traslado y el fuego'), ('h2 amber tw', 'suma de indicios', '= suma de indicios', G))),
 '24': (T, None, H('center', ('date', 'el 15 de abril', '15 de abril de 2020'), ('h2 tw', '25 anos', 'Rosa Peral · 25 años'), ('h2 tw', 'albert lopez, 20', 'Albert López · 20 años'), ('h3 dim', 'parentesco', 'Agravante de parentesco'), ('h3 amber', '880.000', 'Unos 880.000 € a la familia', G))),
 '25': (I, 'palau', H('left', ('h3', 'los dos recurrieron', 'Recursos'), ('date', 'noviembre de 2020', 'TSJC · noviembre de 2020'), ('q', 'simple sospecha', '«No por simple sospecha»', G))),
 '25b': (I, None, H('center', ('h2 tw', 0.3, 'Coautoría'), ('h3', 'juntas un plan', 'Un plan común'), ('h3 amber', 'como autoras', 'Dos autores', G))),
 '26': (I, 'supremo', H('left', ('h3', 'tribunal supremo', 'Tribunal Supremo'), ('date', 'el 3 de septiembre de 2021', '3 de septiembre de 2021'), ('h2 tw', 'firme', 'Sentencia firme', G))),
 '27': (M, None, H('center', ('date', 'en 2023', '2023'), ('h3', 'el cuerpo en llamas', '«El cuerpo en llamas» · ficción'), ('h3', 'las cintas de rosa peral', '«Las cintas de Rosa Peral» · documental', G))),
 '28': (M, None, H('center', ('h2 tw', 'no es una sentencia', 'Ficción ≠ sentencia'), ('h3 dim', 'derecho al honor', 'Demanda por el derecho al honor', G))),
 '29': (I, 'quatre_camins', H('left', ('date', 'en abril de 2024', 'Abril de 2024'), ('h2 tw', 'quatre camins', 'Quatre Camins'), ('h3', 'junta de tratamiento', 'Ante la junta de tratamiento', G))),
 '30': (I, None, H('center', ('h3', 'su abogado', 'Su abogado: «no confesó el asesinato»'), ('h3 amber', 'la defensa de rosa peral', 'Defensa de Peral: «un hecho nuevo»', G))),
 '30b': (I, None, H('center', ('q', 'mentido en todo', '«Ha mentido en todo»'), ('h3 dim', 'en entredicho', 'Según la defensa de Rosa Peral', G))),
 '31': (I, None, H('center', ('date', 'en 2025', '2025'), ('h2 tw', 'revisara su condena', 'Recurso de revisión'), ('h3 dim', 'articulo 954', 'Art. 954 LECrim · solo con hechos nuevos', G))),
 '32': (T, 'supremo', H('left', ('date', 'el 17 de julio', '17 de julio de 2025'), ('h2 red tw', 'dijo que no', 'Revisión denegada'), ('q', 'participacion conjunta', '«La participación conjunta de los dos»', G))),
 '33': (M, 'mas_denric', H('left', ('h3', 'mas d\'enric', 'Rosa Peral · Mas d\'Enric'), ('h3', 'algun permiso', 'Albert López · permisos'), ('h3 amber', 'la medalla', 'La medalla, revocada', G))),
 '33b': (M, None, H('center', ('date', 'en septiembre de 2025', 'Septiembre de 2025'), ('h3', 'ningun permiso', 'Peral: sin permisos'), ('h3', 'lopez si', 'López: sí', G))),
 '34': (M, None, H('center', ('h3', 'el padre de rosa peral', 'El padre de Rosa Peral'), ('date', 'el 18 de noviembre', '18 de noviembre de 2025'), ('h2 tw', 'absuelto', 'Absuelto', G))),
 '35': (I, None, H('center', ('q', 'conjuntamente', '«Conjuntamente, o al menos uno de ellos»'), ('h3 dim', 'dentro de aquella casa', '¿Qué pasó dentro de la casa?', G))),
 '36': (M, None, H('center', ('h2 tw', 'pedro rodriguez', 'Pedro Rodríguez'), ('h3 dim', 'tenia 38 anos', '38 años · policía', G))),
 '37': (M, 'foix3', H('center', ('h3', 'su familia', 'Su familia'), ('h2 amber tw', 'pedro no esta', 'Pedro no está', G))),
 '38': (M, None, H('center', ('q', 'el mismo uniforme', 'Todos llevaban el mismo uniforme:<br>el de quienes tenían que protegernos.'))),
 '39': (M, None, '<div class="ov center"><div class="tag in" data-t="0.2">Caso 1</div><div class="h2 in tw" data-t="0.4">Suscríbete</div><div class="rule in" data-t="0.6"></div>'
                 '<div class="h3 dim in" data-cue="que caso">¿Qué caso investigamos?</div>'
                 '<div class="who in" data-cue="suscribete" data-d="1" style="font-size:24px;margin-top:80px">Fuentes: sentencias de la Audiencia Provincial de Barcelona (2020), TSJC (2020) y Tribunal Supremo '
                 '(STS 658/2021 y auto de 17-7-2025); CGPJ; Ara, 3Cat, eldiario.es/EFE, VilaWeb, Diari de Tarragona, Confilegal, Crónica Global, Metrópoli Abierta. '
                 'Sin imágenes de las personas. Las recreaciones están rotuladas.</div></div>'),
}
assert set(D) == set(ORDER), (set(ORDER) - set(D), set(D) - set(ORDER))
def L(n, cue=None, cap=None, **kw):
    d = dict(img=f'img/{n}.jpg', **kw)
    if cue: d['cue'] = cue
    if cap: d['cap'] = cap
    return d
MAPA = 'Mapa esquemático (recreación)'
IM = {
 '0': [L('foix', cap='Pantano de Foix (foto actual)'), L('mapa_bcn', 'en pocos dias', cap=MAPA)],
 '2': [L('garraf', cap='La costa del Garraf (foto actual)'), L('vilanova', 'al sur de barcelona', cap='Vilanova i la Geltrú, en el Garraf (foto actual)')],
 '3b': [L('gu_coche', cap='Coche patrulla de la Guardia Urbana de Barcelona (imagen de archivo)')],
 '8': [L('mapa_foix', cap=MAPA), L('foix2', 'una zona apartada', cap='Pantano de Foix (foto actual)')],
 '9': [L('mossos', cap='Coche de los Mossos d\'Esquadra (imagen de archivo)'), L('foix3', 'tardaron poco', cap='Pantano de Foix (foto actual)')],
 '10': [L('barcelona', cap='Barcelona (foto actual)')],
 '12': [L('prision', cap='Un centro penitenciario catalán (imagen de archivo)')],
 '25': [L('palau', cap='Palau de Justícia de Barcelona, sede del TSJC (foto actual)')],
 '29': [L('quatre_camins', cap='Centro penitenciario de Quatre Camins (foto actual)')],
 '37': [L('foix', cap='Pantano de Foix (foto actual)', kb='still')],
}
S = []
for k in ORDER:
    mood, bg, html = D[k]
    sc = dict(id=k, say=VOZ[k], mood=mood, html=html)
    if k in IM: sc['imgs'] = [x for x in IM[k] if os.path.exists(os.path.join(here, x['img']))]; sc['shade'] = True
    S.append(sc)
spec = dict(title='El crimen de la Guardia Urbana', brand='Crímenes reales · piloto', voice=VOICE, model=MODEL,
            voice_settings=SETTINGS, tail=4, scenes=S,
            thumb={'img': 'img/foix.jpg', 'fy': 0.5, 'l1': 'Dos policías', 'l2': 'Dos versiones'})
json.dump(spec, open(os.path.join(here, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
t = ' '.join(s['say'] for s in S)
print(len(S), 'escenas ·', len(t), 'caracteres')
open(os.path.join(here, 'guion.txt'), 'w').write('\n\n'.join(s['say'] for s in S) + '\n')
