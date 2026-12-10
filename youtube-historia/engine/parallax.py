#!/usr/bin/env python3
"""Efecto 3D (2.5D) para fotos: mapa de profundidad + movimiento de cámara con paralaje.

Uso: python3 parallax.py <foto> <carpeta_salida> <segundos> [--fx 0.5 --fy 0.5 --move in|out|left|right --w 1920 --h 1080]
     python3 parallax.py <foto> --depth salida.png     (solo guarda el mapa de profundidad, para revisarlo)

Escribe <carpeta_salida>/00001.jpg… a 30 fps (lo usa render.js con "kb": "3d" como si fuera un clip).
Modelo: Depth Anything V2 Small (ONNX, CPU). Se busca en $DEPTH_MODEL o en ~/.cache/depth/model.onnx.
El mapa se cachea en ~/.cache/depth/maps/ para no recalcularlo.
"""
import os, sys, argparse
import numpy as np
import cv2

MODEL = os.environ.get('DEPTH_MODEL') or os.path.expanduser('~/.cache/depth/model.onnx')
FPS = 30


def depth_map(img_bgr, src_path=None):
    cache = None
    if src_path:
        import hashlib
        cdir = os.path.expanduser('~/.cache/depth/maps'); os.makedirs(cdir, exist_ok=True)
        key = hashlib.md5(f'{os.path.abspath(src_path)}:{os.path.getmtime(src_path)}'.encode()).hexdigest()
        cache = os.path.join(cdir, key + '.png')
    if cache and os.path.exists(cache):
        d = cv2.imread(cache, cv2.IMREAD_UNCHANGED).astype(np.float32) / 65535.0
        if d.shape[:2] == img_bgr.shape[:2]:
            return d
    import onnxruntime as ort
    sess = ort.InferenceSession(MODEL, providers=['CPUExecutionProvider'])
    h, w = img_bgr.shape[:2]
    s = 518 / max(h, w)  # lado mayor a 518, múltiplos de 14
    nh, nw = max(14, round(h * s / 14) * 14), max(14, round(w * s / 14) * 14)
    x = cv2.resize(cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB), (nw, nh), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    x = x.transpose(2, 0, 1)[None].astype(np.float32)
    out = sess.run(None, {sess.get_inputs()[0].name: x})[0]
    d = np.squeeze(out).astype(np.float32)  # profundidad inversa: más alto = más cerca
    d = cv2.resize(d, (w, h), interpolation=cv2.INTER_CUBIC)
    lo, hi = np.percentile(d, 2), np.percentile(d, 98)
    d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1)
    if cache:
        try: cv2.imwrite(cache, (d * 65535).astype(np.uint16))
        except Exception: pass
    return d


def prep_depth(d):
    """Suaviza el mapa y ensancha el primer plano para que los bordes no se rasguen."""
    h, w = d.shape
    k = max(3, int(min(h, w) * 0.012) | 1)
    d = cv2.dilate(d, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    d = cv2.GaussianBlur(d, (0, 0), min(h, w) * 0.008)
    return d


def cover(img, w, h, fx=0.5, fy=0.5, margin=1.0):
    ih, iw = img.shape[:2]
    r = max(w * margin / iw, h * margin / ih)
    nw, nh = int(round(iw * r)), int(round(ih * r))
    im = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA if r < 1 else cv2.INTER_CUBIC)
    W, H = int(round(w * margin)), int(round(h * margin))
    x0 = int(round((nw - W) * fx)); y0 = int(round((nh - H) * fy))
    return im[y0:y0 + H, x0:x0 + W]


def render(src, out_dir, secs, fx=0.5, fy=0.5, move='in', W=1920, H=1080):
    img = cv2.imread(src, cv2.IMREAD_COLOR)
    if img is None:
        sys.exit(f'No se puede leer {src}')
    d_full = depth_map(img, src)
    M = 1.12  # margen para que el movimiento nunca enseñe los bordes de la foto
    base = cover(img, W, H, fx, fy, M)
    d = cover(d_full[..., None].repeat(3, 2), W, H, fx, fy, M)[..., 0]
    d = prep_depth(d)
    bh, bw = base.shape[:2]
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    cx, cy = W / 2, H / 2
    # movimientos: (zoom del fondo, zoom extra del primer plano, desplazamiento lateral, vertical)
    MV = {'in': (0.03, 0.07, 0.012, 0.0), 'out': (0.03, 0.07, -0.012, 0.0),
          'left': (0.015, 0.035, 0.035, 0.0), 'right': (0.015, 0.035, -0.035, 0.0), 'up': (0.015, 0.035, 0.0, 0.025)}
    zb, zf, sx, sy = MV.get(move, MV['in'])
    n = max(1, int(round(secs * FPS)))
    os.makedirs(out_dir, exist_ok=True)
    ox, oy = (bw - W) / 2, (bh - H) / 2
    dd = cv2.resize(d, (W, H)) if d.shape != (H, W) else d
    for f in range(n):
        p = f / max(1, n - 1)
        e = 0.5 - 0.5 * np.cos(np.pi * p)  # suave al empezar y al acabar
        if move == 'out':
            e = 1 - e
        # cada píxel se acerca según su profundidad: el primer plano crece y se desplaza más que el fondo
        s = 1 + zb * e + zf * e * dd
        px = (sx * W) * (e - 0.5) * (dd - 0.35)
        py = (sy * H) * (e - 0.5) * (dd - 0.35)
        mx = (gx - cx) / s + cx - px + ox
        my = (gy - cy) / s + cy - py + oy
        frame = cv2.remap(base, mx.astype(np.float32), my.astype(np.float32),cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        cv2.imwrite(os.path.join(out_dir, f'{f + 1:05d}.jpg'), frame, [cv2.IMWRITE_JPEG_QUALITY, 90])
    open(os.path.join(out_dir, '.ok'), 'w').close()
    return n


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('out', nargs='?'); ap.add_argument('secs', nargs='?', type=float)
    ap.add_argument('--fx', type=float, default=0.5); ap.add_argument('--fy', type=float, default=0.5)
    ap.add_argument('--move', default='in'); ap.add_argument('--w', type=int, default=1920); ap.add_argument('--h', type=int, default=1080)
    ap.add_argument('--depth')
    a = ap.parse_args()
    if a.depth:
        im = cv2.imread(a.src)
        cv2.imwrite(a.depth, (depth_map(im, a.src) * 255).astype(np.uint8))
    else:
        print(render(a.src, a.out, a.secs, a.fx, a.fy, a.move, a.w, a.h), 'fotogramas')
