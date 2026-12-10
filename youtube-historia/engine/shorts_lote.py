#!/usr/bin/env python3
"""Genera todos los Shorts de un capítulo a partir de <carpeta>/shorts/shorts.json.

Uso: python3 youtube-historia/engine/shorts_lote.py youtube-historia/videos/<carpeta> [nombre ...]

shorts.json = [{"n": "01_pilecki", "ini": "3:12", "fin": "3:51", "gancho": "...",
                "titulo": "...", "desc": "...", "tags": "#historia #auschwitz #shorts"}, ...]
Escribe shorts/<n>.mp4 y shorts/<n>.txt (título, descripción con enlace al capítulo y 3 hashtags).
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
folder = sys.argv[1]; only = set(sys.argv[2:])
sd = os.path.join(folder, 'shorts')
L = json.load(open(os.path.join(sd, 'shorts.json')))
cal = json.load(open(os.path.join(HERE, '..', 'calendario.json')))
eps = cal if isinstance(cal, list) else next(v for v in cal.values() if isinstance(v, list))
carpeta = os.path.basename(os.path.normpath(folder))
titulo_cap = next((e.get('titulo') for e in eps if e.get('carpeta') == carpeta), None)
for s in L:
    if only and s['n'] not in only: continue
    out = os.path.join(sd, s['n'] + '.mp4')
    extra = ['--exacto'] if s.get('exacto') else []
    subprocess.run([sys.executable, os.path.join(HERE, 'short.py'), folder, s['ini'], s['fin'], s['gancho'], out] + extra, check=True)
    cap = f'Capítulo completo en el canal: «{titulo_cap}».' if titulo_cap else 'Capítulo completo en el canal.'
    open(os.path.join(sd, s['n'] + '.txt'), 'w').write(
        f"TÍTULO\n{s['titulo']}\n\nDESCRIPCIÓN\n{s['desc']}\n{cap}\n\n{s['tags']}\n")
