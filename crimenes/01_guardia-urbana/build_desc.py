# Descripción del piloto (capítulos con los tiempos reales de la voz).
import os, json
here = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(os.path.join(here, 'spec.json'))); ids = [s['id'] for s in spec['scenes']]
CAP = [('0', '4 de mayo de 2017'), ('2', 'Pedro, Rosa y Albert'), ('5', 'La noche del 1 al 2 de mayo'), ('9', 'El hallazgo'), ('10', 'La investigación'),
       ('13', 'Dos versiones'), ('19', 'El juicio'), ('22c', 'El final, en plena pandemia'), ('22e', 'Cómo decide un jurado'), ('23', 'El veredicto'),
       ('24', 'Las condenas'), ('25', 'Los recursos'), ('27', 'La serie y el documental'), ('29', 'Abril de 2024'), ('31', 'La revisión'), ('33', 'Hoy'), ('35', 'La pregunta abierta')]
al = json.load(open(os.path.join(here, 'align.json'))); starts, off = [], 0
for s in spec['scenes']:
    starts.append(al['character_start_times_seconds'][min(off, len(al['characters']) - 1)]); off += len(s['say'].strip()) + 1
mmss = lambda t: f'{int(t // 60)}:{int(t % 60):02d}'
cap = '⏱️ Capítulos\n' + '\n'.join(f'{mmss(0 if k == "0" else max(0, starts[ids.index(k)] - 0.25))} {t}' for k, t in CAP)
cred = '\n'.join('- ' + l.split('\t')[1].replace('Wikimedia Commons, File:', '') + ' (' + l.split('\t')[2] + ')' for l in open(os.path.join(here, 'img/creditos.txt')).read().splitlines() if l.strip())
titulo = 'Crimen de la Guardia Urbana: dos policías, un coche en llamas y dos versiones'
desc = f"""4 de mayo de 2017: junto al pantano de Foix aparece un coche quemado. Dentro está Pedro Rodríguez, agente de la Guardia Urbana de Barcelona. Los condenados por su asesinato fueron dos compañeros suyos. Contamos el caso solo con lo que dicen las sentencias y la prensa seria: los hechos probados, la versión de cada acusado como su versión, el juicio con jurado, los recursos y la revisión que el Supremo rechazó en 2025.

{cap}

📚 Fuentes
- Sentencias de la Audiencia Provincial de Barcelona (15-4-2020), el TSJC (2020) y el Tribunal Supremo (STS 658/2021); auto del Supremo de 17-7-2025; CGPJ
- Prensa: Ara, 3Cat, eldiario.es/EFE, VilaWeb, Diari de Tarragona, Confilegal, Crónica Global, Metrópoli Abierta
Sin imágenes de las personas implicadas. Los mapas y gráficos marcados como recreación son de elaboración propia.

🖼️ Imágenes (Wikimedia Commons)
{cred}

Contenido informativo. En memoria de Pedro Rodríguez.

#truecrime #crimenesreales #guardiaurbana #barcelona #documental"""
open(os.path.join(here, 'descripcion.txt'), 'w').write(f"TÍTULO\n{titulo}\n\nDESCRIPCIÓN\n{desc}\n")
print('OK', len(desc))
