#!/usr/bin/env python3
"""
Prepara as imagens usadas na PÁGINA DO CONVITE (convite.html) a partir da foto
original do casal.

Gera:
  assets/foto-hero.jpg   -> foto vertical otimizada para a capa (hero) do convite
  assets/foto-duo.jpg    -> versão em duotone verde-oliva, usada como fundo de
                            uma seção com texto sobreposto

Uso:  python3 scripts/preparar-imagens-convite.py  (precisa de Pillow)
"""
import os
from PIL import Image, ImageOps

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTRADA = os.path.join(RAIZ, "assets", "foto-original.jpeg")

HERO = os.path.join(RAIZ, "assets", "foto-hero.jpg")
DUO = os.path.join(RAIZ, "assets", "foto-duo.jpg")

LARGURA = 1080        # largura final das imagens
ALVO_KB = 300         # tamanho máximo desejado por imagem


def carregar():
    im = Image.open(ENTRADA)
    im = ImageOps.exif_transpose(im)   # respeita orientação da câmera
    return im.convert("RGB")


def redimensionar(im, largura):
    p = largura / im.width
    return im.resize((largura, round(im.height * p)), Image.LANCZOS)


def salvar_comprimido(im, caminho, alvo_kb=ALVO_KB, q_ini=88):
    for q in range(q_ini, 40, -4):
        im.save(caminho, "JPEG", quality=q, optimize=True, progressive=True)
        kb = os.path.getsize(caminho) / 1024
        if kb <= alvo_kb:
            break
    return kb, q


def gerar_hero(base):
    hero = redimensionar(base, LARGURA)
    kb, q = salvar_comprimido(hero, HERO)
    print(f"Gerado: assets/foto-hero.jpg  {hero.width}x{hero.height}  ~{kb:.0f} KB  (q{q})")


def gerar_duo(base):
    cinza = ImageOps.grayscale(redimensionar(base, LARGURA))
    # leve aumento de contraste para o duotone respirar
    cinza = ImageOps.autocontrast(cinza, cutoff=1)
    duo = ImageOps.colorize(
        cinza,
        black=(38, 44, 26),      # sombras -> verde-oliva escuro
        white=(244, 242, 232),   # luzes  -> creme
        mid=(107, 116, 68),      # meios  -> oliva
    )
    kb, q = salvar_comprimido(duo, DUO)
    print(f"Gerado: assets/foto-duo.jpg   {duo.width}x{duo.height}  ~{kb:.0f} KB  (q{q})")


def main():
    base = carregar()
    print(f"Foto original: {base.width}x{base.height}")
    gerar_hero(base)
    gerar_duo(base)


if __name__ == "__main__":
    main()
