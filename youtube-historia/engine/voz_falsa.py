# Voz falsa para probar un capítulo sin gastar créditos de ElevenLabs.
# Uso: python3 engine/voz_falsa.py <carpeta_de_prueba> [caracteres_por_segundo=13.8]
# Crea audio.mp3 (silencio) y align.json con el mismo formato que tts.js, a ritmo constante.
# Úsalo SIEMPRE en una copia del capítulo (p. ej. videos/_tmp09/), nunca en la carpeta real:
# el render final necesita la voz de verdad.
import json, os, subprocess, sys
d = sys.argv[1]; cps = float(sys.argv[2]) if len(sys.argv) > 2 else 13.8
spec = json.load(open(os.path.join(d, 'spec.json')))
txt = ' '.join(s['say'].strip() for s in spec['scenes'])
chars, st, en, t = [], [], [], 0.3
for ch in txt:
    dur = 1 / cps * (3 if ch in '.?!' else 2 if ch in ',:;' else 1)
    chars.append(ch); st.append(round(t, 3)); en.append(round(t + dur, 3)); t += dur
json.dump({'characters': chars, 'character_start_times_seconds': st, 'character_end_times_seconds': en},
          open(os.path.join(d, 'align.json'), 'w'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', f'{t + 0.5:.2f}',
                '-c:a', 'libmp3lame', '-b:a', '64k', os.path.join(d, 'audio.mp3')], check=True)
open(os.path.join(d, '.voz_falsa'), 'w').write('voz falsa: no subir este audio\n')
print(f'OK voz falsa · {len(txt)} caracteres · {t / 60:.1f} min')
