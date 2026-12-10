#!/usr/bin/env python3
"""Shorts de YouTube (1080×1920) a partir de un capítulo ya renderizado, sin voz nueva.

Uso:
  python3 youtube-historia/engine/short.py <carpeta> <inicio> <fin> "<GANCHO>" <salida.mp4> [--exacto]

  <inicio>/<fin> en segundos o m:ss. Salvo con --exacto, el tramo se ajusta a la frase completa más cercana
  (empieza al inicio de una frase y acaba en su punto), según align.json.

Formato (encargo del CEO, 10-12-2026):
  - fondo: el mismo vídeo ampliado y desenfocado; en el centro, el tramo en 16:9;
  - subtítulos grandes quemados (2-4 palabras por línea, blanco grueso con borde negro, tercio inferior);
  - arriba, la marca «SOMBRAS DEL 39» y el gancho (2-5 palabras);
  - al final, 2 s con «Capítulo completo en el canal»;
  - audio: voz + música del propio vídeo (fundido al final del tramo); máx. 60 s y < 50 MB.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
W, H = 1080, 1920
END = 2.0            # segundos del cartel final
MAXLEN = 60.0 - END  # duración máxima del tramo


def secs(s):
    if ':' in s:
        m, x = s.split(':'); return int(m) * 60 + float(x)
    return float(s)


def words_from_align(al):
    ch, st, en = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    words, cur = [], None
    for i, c in enumerate(ch):
        if c.isspace():
            if cur: words.append(cur); cur = None
            continue
        if cur is None: cur = {'t': '', 's': st[i], 'e': en[i]}
        cur['t'] += c; cur['e'] = en[i]
    if cur: words.append(cur)
    return words


def snap(words, a, b):
    ends_sentence = lambda w: re.search(r'[.?!…]["»”)]*$', w['t']) is not None
    starts = [0] + [i + 1 for i, w in enumerate(words[:-1]) if ends_sentence(w)]
    ends = [i for i, w in enumerate(words) if ends_sentence(w)]
    i0 = min(starts, key=lambda i: abs(words[i]['s'] - a))
    cand = [i for i in ends if i >= i0 and words[i]['e'] - words[i0]['s'] <= MAXLEN]
    if not cand: sys.exit('No hay frase completa que acabe dentro de 58 s desde %.1f s' % words[i0]['s'])
    i1 = min(cand, key=lambda i: abs(words[i]['e'] - b))
    return i0, i1


FUNC = set('de del la el los las lo un una unos unas a al en y e o u que se su sus por para con sin sobre entre hasta desde como ni'.split())


def lines(ws):
    """Bloques de 6-10 palabras (1-2 líneas), cortados en pausas naturales y visibles 1,5-3 s
    (revisión de Raúl, 10-12-2026: antes eran 2-4 palabras y cambiaban demasiado rápido)."""
    strong = lambda t: re.search(r'[.?!…;:]["»”)]*$', t)
    weak = lambda t: re.search(r',["»”)]*$', t)
    out, cur = [], []
    for k, w in enumerate(ws):
        cur.append(w)
        n, d = len(cur), cur[-1]['e'] - cur[0]['s']
        nxt = ws[k + 1] if k + 1 < len(ws) else None
        if (strong(w['t']) and (d >= 1.5 or n >= 4)) or (weak(w['t']) and n >= 6 and d >= 1.5):
            out.append(cur); cur = []
        elif n >= 10 or d >= 3.0 or (n >= 6 and d >= 2.4 and nxt and len(nxt['t']) > 3):
            # corte forzado: retroceder a la última pausa (coma o punto) del bloque si deja al menos 3 palabras
            j = max((i for i in range(1, n - 1) if strong(cur[i]['t']) or (i >= 2 and weak(cur[i]['t']))), default=None)
            if j is None:  # sin pausa: no acabar el bloque en artículo, preposición o conjunción
                j = n - 1
                while j > 2 and cur[j]['t'].lower() in FUNC: j -= 1
            out.append(cur[:j + 1]); cur = cur[j + 1:]
    if cur:
        if out and len(out[-1]) + len(cur) <= 12: out[-1] += cur
        else: out.append(cur)
    return out


def wrap(txt, maxc=26):
    """Parte el bloque en 2 líneas equilibradas si no cabe en una (prefiere cortar tras una coma)."""
    if len(txt) <= maxc: return txt
    ws = txt.split(' '); best, bi = 1e9, 1
    for i in range(1, len(ws)):
        a, b = ' '.join(ws[:i]), ' '.join(ws[i:])
        cost = abs(len(a) - len(b)) - (6 if a.endswith(',') else 0)
        if cost < best: best, bi = cost, i
    return ' '.join(ws[:bi]) + '\\N' + ' '.join(ws[bi:])


def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return '%d:%02d:%05.2f' % (h, m, s)


def esc(t):
    return t.replace('\\', '\\\\').replace('{', '(').replace('}', ')')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 5: sys.exit(__doc__)
    folder, a, b, hook, out = args
    exact = '--exacto' in sys.argv
    al = json.load(open(os.path.join(folder, 'align.json')))
    words = words_from_align(al)
    a, b = secs(a), secs(b)
    if exact:
        i0 = min(range(len(words)), key=lambda i: abs(words[i]['s'] - a))
        i1 = min(range(len(words)), key=lambda i: abs(words[i]['e'] - b))
    else:
        i0, i1 = snap(words, a, b)
    t0 = max(0, words[i0]['s'] - 0.15); t1 = words[i1]['e'] + 0.45
    dur = t1 - t0
    if dur > MAXLEN + 0.01: sys.exit('Tramo de %.1f s: pasa de %d s, acórtalo' % (dur, MAXLEN))
    seg = words[i0:i1 + 1]
    print('Tramo %.2f-%.2f s (%.1f s): «%s … %s»' % (t0, t1, dur, ' '.join(w['t'] for w in seg[:6]), ' '.join(w['t'] for w in seg[-5:])))

    src = os.path.join(folder, 'video.mp4')
    if not os.path.exists(src): src = os.path.join(folder, 'youtube.mp4')

    # Subtítulos ASS
    ev = []
    L = lines(seg)
    for k, ln in enumerate(L):
        s = ln[0]['s'] - t0; e = (L[k + 1][0]['s'] - t0) if k + 1 < len(L) else (ln[-1]['e'] - t0 + 0.3)
        ev.append('Dialogue: 0,%s,%s,Sub,,0,0,0,,%s' % (ts(s), ts(min(e, dur)), wrap(esc(' '.join(w['t'] for w in ln)).upper())))
    ev.append('Dialogue: 1,%s,%s,Brand,,0,0,0,,SOMBRAS DEL 39' % (ts(0), ts(dur + END)))
    ev.append('Dialogue: 1,%s,%s,Hook,,0,0,0,,%s' % (ts(0), ts(dur), esc(hook.upper())))
    ev.append('Dialogue: 2,%s,%s,End,,0,0,0,,CAPÍTULO COMPLETO\\NEN EL CANAL\\N{\\fnDejaVu Sans\\b1}↑' % (ts(dur), ts(dur + END)))
    ass = """[Script Info]
ScriptType: v4.00+
PlayResX: %d
PlayResY: %d
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Oswald,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,1,0,1,5,2,2,60,60,430,1
Style: Hook,Oswald,104,&H0000D7FF,&H0000D7FF,&H00000000,&H64000000,1,0,0,0,100,100,1,0,1,7,2,8,50,50,250,1
Style: Brand,Oswald,46,&H00D0E0E8,&H00D0E0E8,&H00000000,&H64000000,0,0,0,0,100,100,8,0,1,3,0,8,40,40,120,1
Style: End,Oswald,110,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,2,0,1,7,2,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" % (W, H) + '\n'.join(ev) + '\n'

    tmp = tempfile.mkdtemp(prefix='short_')
    assf = os.path.join(tmp, 'subs.ass'); open(assf, 'w').write(ass)
    tmpout = os.path.join(tmp, 'short.mp4')
    fc = ('[0:v]split[a][b];'
          '[a]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,boxblur=28:2,eq=brightness=-0.12:saturation=0.8[bg];'
          '[b]scale=%d:-2[fg];'
          '[bg][fg]overlay=(W-w)/2:(H-h)/2,fps=30,tpad=stop_mode=clone:stop_duration=%.2f,'
          "drawbox=enable='gte(t,%.3f)':x=0:y=0:w=iw:h=ih:color=black@0.65:t=fill,"
          'ass=%s:fontsdir=%s[v];'
          '[0:a]afade=t=in:st=0:d=0.15,afade=t=out:st=%.3f:d=0.5,apad=pad_dur=%.2f[au]'
          % (W, H, W, H, W, END, dur, assf, FONTS, max(0, dur - 0.5), END))
    for crf in (23, 26, 29):
        cmd = ['ffmpeg', '-nostdin', '-y', '-loglevel', 'error', '-ss', '%.3f' % t0, '-t', '%.3f' % dur, '-i', src,
               '-filter_complex', fc, '-map', '[v]', '-map', '[au]', '-t', '%.3f' % (dur + END),
               '-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-pix_fmt', 'yuv420p',
               '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', tmpout]
        subprocess.run(cmd, check=True)
        mb = os.path.getsize(tmpout) / 1e6
        if mb < 50: break
    # Se escribe aparte y se mueve al final: un «git pull --autostash» de otro proceso no puede dejarlo a medias.
    subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', tmpout], check=True, capture_output=True)
    os.replace(tmpout, out) if os.stat(tmpout).st_dev == os.stat(os.path.dirname(os.path.abspath(out))).st_dev else (subprocess.run(['mv', tmpout, out], check=True))
    print('OK %s · %.1f s · %.1f MB' % (out, dur + END, mb))


if __name__ == '__main__':
    main()
