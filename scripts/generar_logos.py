#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera todas las variantes del logo de la RNMU a partir del archivo original.

Entrada (se guarda a mano, una sola vez):
    public/brand/logo-rnmu-original.png   Logo completo, fondo blanco, idealmente >= 1000 px.

Salidas:
    public/brand/logo-rnmu.png     Logo completo recortado (footer y portada del informe PDF).
    public/brand/emblema-rnmu.png  Solo el emblema, fondo transparente (encabezado del sitio).
    public/brand/og-rnmu.png       1200x630 para vista previa en redes sociales.
    public/favicon.png             48x48, emblema sobre cuadro blanco redondeado (pestaña del navegador).
    public/apple-touch-icon.png    180x180, emblema sobre blanco (acceso directo en iPhone/iPad).

Uso:
    python scripts/generar_logos.py

Requiere Pillow (pip install pillow). Si cambia el logo, reemplace el original y vuelva a ejecutar.
"""

import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("[LOGOS ERROR] Falta Pillow. Instálelo con: pip install pillow")
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "public" / "brand"
SRC = BRAND / "logo-rnmu-original.png"

WHITE_THRESHOLD = 235          # canal > umbral = fondo


def content_mask_rows_cols(img):
    """Devuelve, por fila y por columna, si hay píxeles que no son fondo blanco."""
    gray = img.convert("L").point(lambda v: 255 if v < WHITE_THRESHOLD else 0)
    w, h = gray.size
    data = gray.load()
    rows = [any(data[x, y] for x in range(0, w, 2)) for y in range(h)]
    cols = [any(data[x, y] for y in range(0, h, 2)) for x in range(w)]
    return gray, rows, cols


def bbox_of(gray, top, bottom):
    """Caja de contenido entre dos filas."""
    region = gray.crop((0, top, gray.width, bottom))
    box = region.getbbox()
    if not box:
        return None
    return (box[0], top + box[1], box[2], top + box[3])


def find_emblem_box(img):
    """
    El emblema es el primer bloque de contenido desde arriba; el texto
    "RED DE MUSEOS UNIVERSITARIOS" empieza después de una franja blanca.
    """
    gray, rows, _ = content_mask_rows_cols(img)
    h = len(rows)
    min_gap = max(6, int(h * 0.008))
    first = next((y for y, r in enumerate(rows) if r), None)
    if first is None:
        raise SystemExit("[LOGOS ERROR] La imagen parece estar en blanco.")
    y, gap_start = first, None
    while y < h:
        if not rows[y]:
            run = y
            while run < h and not rows[run]:
                run += 1
            if run - y >= min_gap:
                gap_start = y
                break
            y = run
        else:
            y += 1
    if gap_start is None:
        raise SystemExit("[LOGOS ERROR] No se encontró la separación entre el emblema y el texto del logo.")
    emblem_h = gap_start - first
    full = gray.getbbox()
    if not (0.30 <= emblem_h / (full[3] - full[1]) <= 0.85):
        raise SystemExit("[LOGOS ERROR] El emblema detectado tiene una proporción inesperada. "
                         "Revise que el archivo sea el logo completo sobre fondo blanco.")
    return bbox_of(gray, first, gap_start)


def square_on_white(img, box, pad_ratio):
    """Recorta exactamente la caja y la centra en un lienzo cuadrado blanco (sin tomar vecinos)."""
    piece = img.crop(box)
    side = int(max(piece.size) * (1 + 2 * pad_ratio))
    canvas = Image.new("RGB", (side, side), (255, 255, 255))
    canvas.paste(piece, ((side - piece.width) // 2, (side - piece.height) // 2))
    return canvas


def white_to_alpha(img):
    """Quita el fondo blanco conservando bordes suaves ("color to alpha")."""
    img = img.convert("RGB")
    out = Image.new("RGBA", img.size)
    px = []
    pixels = img.get_flattened_data() if hasattr(img, "get_flattened_data") else img.getdata()
    for r, g, b in pixels:
        a = max(255 - r, 255 - g, 255 - b)
        if a == 0:
            px.append((0, 0, 0, 0))
            continue
        f = 255 / a
        px.append((round(255 - (255 - r) * f), round(255 - (255 - g) * f), round(255 - (255 - b) * f), a))
    out.putdata(px)
    return out


def resized(img, size):
    return img.resize(size, Image.LANCZOS)


def main():
    if not SRC.exists():
        print(f"[LOGOS ERROR] No se encontró el logo original en {SRC.relative_to(ROOT)}.")
        print("              Guarde allí el logo completo en PNG y vuelva a ejecutar.")
        return 1

    original = Image.open(SRC)
    if original.mode in ("RGBA", "LA", "P"):
        base = Image.new("RGB", original.size, (255, 255, 255))
        base.paste(original.convert("RGBA"), mask=original.convert("RGBA").split()[-1])
        original = base
    else:
        original = original.convert("RGB")
    if min(original.size) < 400:
        print("[LOGOS AVISO] El logo original mide menos de 400 px; las variantes pueden verse borrosas.")

    gray, _, _ = content_mask_rows_cols(original)
    full_box = gray.getbbox()

    # 1. Logo completo recortado, fondo blanco
    logo = square_on_white(original, full_box, 0.04)
    logo_out = resized(logo, (384, 384))
    logo_out.save(BRAND / "logo-rnmu.png", optimize=True)

    # 2. Emblema
    emblem_sq = square_on_white(original, find_emblem_box(original), 0.03)
    resized(white_to_alpha(resized(emblem_sq, (192, 192))), (160, 160)).save(BRAND / "emblema-rnmu.png", optimize=True)

    # 3. Favicon (emblema sobre cuadro blanco redondeado: el libro y el átomo son gris
    #    oscuro y se perderían en pestañas con modo oscuro) y acceso directo
    big = 192
    fav = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    ImageDraw.Draw(fav).rounded_rectangle((0, 0, big - 1, big - 1), radius=40, fill=(255, 255, 255, 255))
    inner = white_to_alpha(resized(emblem_sq, (172, 172)))
    fav.alpha_composite(inner, ((big - 172) // 2, (big - 172) // 2))
    resized(fav, (48, 48)).save(ROOT / "public" / "favicon.png", optimize=True)
    touch = Image.new("RGB", (180, 180), (255, 255, 255))
    touch.paste(resized(emblem_sq, (156, 156)), (12, 12))
    touch.save(ROOT / "public" / "apple-touch-icon.png", optimize=True)

    # 4. Imagen para redes sociales: logo completo centrado sobre Blanco puro
    og = Image.new("RGB", (1200, 630), (255, 255, 255))
    card = resized(logo, (540, 540))
    og.paste(card, ((1200 - 540) // 2, (630 - 540) // 2))
    og.save(BRAND / "og-rnmu.png", optimize=True)

    for f in ("public/brand/logo-rnmu.png", "public/brand/emblema-rnmu.png", "public/brand/og-rnmu.png",
              "public/favicon.png", "public/apple-touch-icon.png"):
        print(f"[LOGOS] {f} ({(ROOT / f).stat().st_size / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
