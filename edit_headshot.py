#!/usr/bin/env python3
"""
edit_headshot.py
----------------
Convierte un retrato con fondo a un retrato con FONDO BLANCO y más "definición".

Incluye 2 métodos para separar el sujeto del fondo:
  1) rembg (si lo tienes instalado)  -> mejor calidad en la mayoría de casos
  2) OpenCV GrabCut (fallback)        -> sin modelos externos

Uso:
  python edit_headshot.py -i input.jpg -o output.png
  python edit_headshot.py -i input.jpg -o output.png --method grabcut --upscale 2

Dependencias:
  - Pillow
  - numpy
  - opencv-python
  - (opcional) rembg
"""

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

# OpenCV es opcional pero recomendado; GrabCut depende de cv2
try:
    import cv2  # type: ignore
except Exception as e:
    cv2 = None


def _remove_bg_rembg(pil_img: Image.Image) -> Image.Image:
    """Devuelve imagen RGBA con alpha."""
    try:
        from rembg import remove  # type: ignore
    except Exception as e:
        raise RuntimeError("No se pudo importar rembg. Instala con: pip install rembg") from e
    rgba = remove(pil_img.convert("RGBA"))
    if isinstance(rgba, Image.Image):
        return rgba
    return Image.open(rgba)


def _remove_bg_grabcut(pil_img: Image.Image, rect_margin: float = 0.08, iters: int = 5) -> Image.Image:
    """GrabCut con un rectángulo inicial. Devuelve RGBA con alpha."""
    if cv2 is None:
        raise RuntimeError("OpenCV (cv2) no está disponible. Instala: pip install opencv-python")

    # PIL -> OpenCV BGR
    img = np.array(pil_img.convert("RGB"))
    bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    h, w = bgr.shape[:2]
    mx = int(w * rect_margin)
    my = int(h * rect_margin)

    # Rectángulo: (x, y, width, height)
    rect = (mx, my, w - 2 * mx, h - 2 * my)

    mask = np.zeros((h, w), np.uint8)
    bgdModel = np.zeros((1, 65), np.float64)
    fgdModel = np.zeros((1, 65), np.float64)

    cv2.grabCut(bgr, mask, rect, bgdModel, fgdModel, iters, mode=cv2.GC_INIT_WITH_RECT)

    # 0,2 = fondo; 1,3 = primer plano
    fg_mask = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)

    # Suavizado de bordes
    kernel = np.ones((3, 3), np.uint8)
    fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel, iterations=1)
    fg_mask = cv2.GaussianBlur(fg_mask, (0, 0), sigmaX=1.2, sigmaY=1.2)

    rgba = np.dstack([img, fg_mask])
    return Image.fromarray(rgba, mode="RGBA")


def composite_on_white(rgba: Image.Image, white: int = 255) -> Image.Image:
    """Composición sobre fondo blanco. Devuelve RGB."""
    rgba = rgba.convert("RGBA")
    bg = Image.new("RGBA", rgba.size, (white, white, white, 255))
    out = Image.alpha_composite(bg, rgba).convert("RGB")
    return out


def enhance_definition(pil_img: Image.Image, sharpness: float = 1.35, contrast: float = 1.08, color: float = 1.02) -> Image.Image:
    """
    Ajustes suaves: nitidez + unsharp mask + contraste.
    Valores moderados para evitar look "sobreprocesado".
    """
    img = pil_img

    img = ImageEnhance.Sharpness(img).enhance(sharpness)
    img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=160, threshold=3))
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Color(img).enhance(color)

    return img


def upscale(pil_img: Image.Image, factor: float) -> Image.Image:
    if factor <= 1:
        return pil_img
    w, h = pil_img.size
    nw, nh = int(w * factor), int(h * factor)
    return pil_img.resize((nw, nh), resample=Image.Resampling.LANCZOS)


def parse_args():
    p = argparse.ArgumentParser(description="Poner fondo blanco y mejorar definición en un retrato.")
    p.add_argument("-i", "--input", required=True, help="Ruta de la imagen de entrada (jpg/png).")
    p.add_argument("-o", "--output", required=True, help="Ruta de salida (recomendado .png o .jpg).")
    p.add_argument("--method", choices=["auto", "rembg", "grabcut", "none"], default="auto",
                   help="Método para separar fondo. auto intenta rembg y si falla usa grabcut.")
    p.add_argument("--rect-margin", type=float, default=0.08,
                   help="Margen del rectángulo inicial (grabcut). Ej: 0.08 = 8%%.")
    p.add_argument("--iters", type=int, default=5, help="Iteraciones GrabCut (más = más lento).")
    p.add_argument("--upscale", type=float, default=1.0, help="Factor de escalado (ej: 2 para 2x).")
    p.add_argument("--sharpness", type=float, default=1.35, help="Nitidez (1 = sin cambio).")
    p.add_argument("--contrast", type=float, default=1.08, help="Contraste (1 = sin cambio).")
    p.add_argument("--color", type=float, default=1.02, help="Color/saturación (1 = sin cambio).")
    return p.parse_args()


def main():
    args = parse_args()
    inp = Path(args.input)
    outp = Path(args.output)

    pil = Image.open(inp).convert("RGB")

    # 1) Quitar fondo (opcional)
    rgba = None
    method = args.method

    if method == "none":
        # Asumimos que ya es fondo blanco; solo mejoramos definición
        rgb = pil
    else:
        if method in ("auto", "rembg"):
            try:
                rgba = _remove_bg_rembg(pil)
            except Exception:
                rgba = None
                if method == "rembg":
                    raise
        if rgba is None:
            # fallback grabcut
            rgba = _remove_bg_grabcut(pil, rect_margin=args.rect_margin, iters=args.iters)

        # 2) Componer sobre blanco
        rgb = composite_on_white(rgba)

    # 3) Mejorar "definición"
    rgb = enhance_definition(
        rgb,
        sharpness=args.sharpness,
        contrast=args.contrast,
        color=args.color
    )

    # 4) Upscale opcional
    rgb = upscale(rgb, args.upscale)

    outp.parent.mkdir(parents=True, exist_ok=True)
    rgb.save(outp, quality=95)
    print(f"OK -> {outp.resolve()}")


if __name__ == "__main__":
    main()
