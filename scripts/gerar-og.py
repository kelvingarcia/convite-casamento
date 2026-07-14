#!/usr/bin/env python3
"""
Gera a imagem fixa da miniatura (og:image) usada na prévia de compartilhamento
(WhatsApp, Facebook, etc.) a partir dos dados em config.json.

Tamanho: 1200x630 (proporção recomendada para Open Graph).
Saída: dist/og-image.png

Uso:  python3 scripts/gerar-og.py
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(RAIZ, "config.json")
SAIDA = os.path.join(RAIZ, "dist", "og-image.png")

# Paleta elegante (verde-sálvia + creme + dourado)
CREME = (247, 241, 232)
VERDE = (47, 74, 58)
VERDE_CLARO = (110, 130, 118)
DOURADO = (176, 141, 87)

FONTES = "/usr/share/fonts/truetype/freefont"
LIBERATION = "/usr/share/fonts/truetype/liberation"


def fonte(caminho, tamanho):
    return ImageFont.truetype(caminho, tamanho)


def centralizar(draw, texto, y, font, cor, largura, espacamento=0):
    if espacamento:
        # desenha caractere a caractere para simular letter-spacing
        larguras = [draw.textlength(c, font=font) + espacamento for c in texto]
        total = sum(larguras) - espacamento
        x = (largura - total) / 2
        for c, w in zip(texto, larguras):
            draw.text((x, y), c, font=font, fill=cor)
            x += w
    else:
        w = draw.textlength(texto, font=font)
        draw.text(((largura - w) / 2, y), texto, font=font, fill=cor)


def main():
    with open(CONFIG, encoding="utf-8") as f:
        cfg = json.load(f)

    L, A = 1200, 630
    img = Image.new("RGB", (L, A), CREME)
    d = ImageDraw.Draw(img)

    # Moldura dupla dourada
    d.rectangle([28, 28, L - 28, A - 28], outline=DOURADO, width=3)
    d.rectangle([40, 40, L - 40, A - 40], outline=DOURADO, width=1)

    # Kicker no topo
    kicker = fonte(os.path.join(LIBERATION, "LiberationSans-Regular.ttf"), 30)
    centralizar(d, "V A M O S   N O S   C A S A R", 120, kicker, VERDE_CLARO, L, espacamento=6)

    # Nomes dos noivos (serifada, grande)
    nomes = cfg.get("noivos", "Noivos")
    tam = 118
    serif_bold = fonte(os.path.join(FONTES, "FreeSerifBold.ttf"), tam)
    while d.textlength(nomes, font=serif_bold) > L - 160 and tam > 60:
        tam -= 4
        serif_bold = fonte(os.path.join(FONTES, "FreeSerifBold.ttf"), tam)
    centralizar(d, nomes, 210, serif_bold, VERDE, L)

    # Divisória decorativa: linha — coração — linha
    cy = 375
    d.line([(L / 2 - 190, cy), (L / 2 - 40, cy)], fill=DOURADO, width=2)
    d.line([(L / 2 + 40, cy), (L / 2 + 190, cy)], fill=DOURADO, width=2)
    coracao = fonte(os.path.join(FONTES, "FreeSerif.ttf"), 40)
    wc = d.textlength("♥", font=coracao)
    d.text((L / 2 - wc / 2, cy - 28), "♥", font=coracao, fill=DOURADO)

    # Data
    data = cfg.get("dataCurta", "").replace("/", " . ")
    serif = fonte(os.path.join(FONTES, "FreeSerif.ttf"), 54)
    centralizar(d, data, 415, serif, VERDE, L)

    # Local / horário
    rodape = cfg.get("local", "")
    if cfg.get("horario"):
        rodape = f"{rodape}  •  {cfg['horario']}"
    if rodape:
        pequena = fonte(os.path.join(LIBERATION, "LiberationSans-Regular.ttf"), 28)
        centralizar(d, rodape, 500, pequena, VERDE_CLARO, L)

    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    img.save(SAIDA, "PNG")
    print(f"Imagem gerada: {os.path.relpath(SAIDA, RAIZ)}  ({L}x{A})")


if __name__ == "__main__":
    main()
