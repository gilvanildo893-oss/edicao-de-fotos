"""Amostragem local de prévias RGB de 8 bits. Nunca grava imagens."""
import argparse
import io
import json
from statistics import median
import sys
import warnings

from PIL import Image, ImageCms, ImageOps


def linear(v):
    v = v / 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


TAB = [linear(n) for n in range(256)]


def luminancia(pixel):
    r, g, b = pixel[:3]
    return 0.2126 * TAB[r] + 0.7152 * TAB[g] + 0.0722 * TAB[b]


def ler(im, assumir):
    if im.format not in {"JPEG", "PNG", "TIFF", "WEBP"}:
        raise ValueError("Use uma prévia RGB JPEG, PNG, TIFF ou WebP.")
    if getattr(im, "n_frames", 1) != 1 or im.mode not in {"RGB", "RGBA"}:
        raise ValueError("Exporte uma prévia RGB ou RGBA de quadro único.")
    if im.format == "TIFF" and (50706 in im.tag_v2 or
                                max(im.tag_v2.get(258, (8,))) > 8):
        raise ValueError("Revele o RAW ou exporte a imagem como prévia RGB de 8 bits.")
    if im.format == "PNG" and im.fp:
        pos = im.fp.tell()
        im.fp.seek(24)
        profundidade = im.fp.read(1)
        im.fp.seek(pos)
        if profundidade != bytes([8]):
            raise ValueError("Exporte o PNG em 8 bits por canal.")
    icc = im.info.get("icc_profile")
    if not icc and not assumir and "srgb" not in im.info:
        raise ValueError("Sem perfil. Confira a origem ou use --assumir-srgb conscientemente.")
    im = ImageOps.exif_transpose(im)
    if "transparency" in im.info:
        im = im.convert("RGBA")
    if icc:
        perfil = ImageCms.ImageCmsProfile(io.BytesIO(icc))
        im = ImageCms.profileToProfile(im, perfil, ImageCms.createProfile("sRGB"),
                                       outputMode=im.mode)
        origem = "ICC convertido para sRGB"
    else:
        origem = "sRGB declarado" if "srgb" in im.info else "sRGB presumido"
    return im, origem


def medir(im, x, y, lado):
    r = lado // 2
    if x - r < 0 or y - r < 0 or x + r >= im.width or y + r >= im.height:
        raise ValueError(f"Janela fora da imagem em ({x}, {y}). Diminua --lado ou mova o centro.")
    pix = im.load()
    regiao = [pix[i, j] for j in range(y - r, y + r + 1)
              for i in range(x - r, x + r + 1)]
    if im.mode == "RGBA" and any(p[3] != 255 for p in regiao):
        raise ValueError("Área com transparência. Escolha uma região opaca.")
    canais = list(zip(*regiao))[:3]
    return {"centro": [x, y], "pixels": len(regiao),
            "mediana_rgb": [median(c) for c in canais],
            "y_mediano": round(median(map(luminancia, regiao)), 6),
            "em_0_rgb": [c.count(0) for c in canais],
            "em_255_rgb": [c.count(255) for c in canais]}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("imagem")
    p.add_argument("--ponto", nargs=2, type=int, action="append", required=True, metavar=("X", "Y"))
    p.add_argument("--lado", type=int, default=21)
    p.add_argument("--assumir-srgb", action="store_true")
    args = p.parse_args()
    if not (1 <= args.lado <= 301 and args.lado % 2):
        p.error("--lado deve ser ímpar, entre 1 e 301.")
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(args.imagem) as fonte:
                im, perfil = ler(fonte, args.assumir_srgb)
                dados = {"dimensoes": list(im.size), "perfil": perfil, "lado": args.lado,
                         "amostras": [medir(im, x, y, args.lado) for x, y in args.ponto]}
        print(json.dumps(dados, indent=2))
    except (ValueError, OSError, ImageCms.PyCMSError, Image.DecompressionBombWarning,
            Image.DecompressionBombError, SyntaxError, TypeError) as erro:
        p.exit(2, f"Não foi possível medir a prévia. {erro}\n")


if __name__ == "__main__":
    sys.exit(main())
