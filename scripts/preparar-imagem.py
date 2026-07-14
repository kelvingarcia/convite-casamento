#!/usr/bin/env python3
"""
Prepara a foto do casal para uso como miniatura (og:image) no WhatsApp.

O WhatsApp precisa de uma imagem leve (idealmente < 300 KB) e recorta imagens
muito verticais para um quadrado central. Se usássemos a foto original
(3556x6026), o WhatsApp cortaria na altura do tronco e "decapitaria" o casal.

Por isso geramos um recorte QUADRADO centralizado nos rostos e nas mãos dadas,
redimensionado para 1200x1200 e comprimido.

Entrada:  assets/foto-original.jpeg
Saída:    og-image.jpg   (na raiz, para virar .../og-image.jpg no GitHub Pages)

Uso:  python3 scripts/preparar-imagem.py
"""
import os
from PIL import Image, ImageOps

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTRADA = os.path.join(RAIZ, "assets", "foto-original.jpeg")
SAIDA = os.path.join(RAIZ, "og-image.jpg")

LADO = 1200          # dimensão final (quadrada)
ALVO_KB = 290        # tamanho máximo desejado


def main():
    im = Image.open(ENTRADA)
    im = ImageOps.exif_transpose(im)  # respeita orientação da câmera
    im = im.convert("RGB")
    L, A = im.size

    # Recorte quadrado de largura total, centralizado verticalmente na região
    # rostos->mãos (aprox. 33%–92% da altura). Mantém os dois rostos no quadro.
    lado = min(L, A)
    centro = int(A * 0.625)              # ponto médio entre rostos e mãos
    topo = max(0, min(centro - lado // 2, A - lado))
    caixa = (0, topo, lado, topo + lado)
    rec = im.crop(caixa)

    rec = rec.resize((LADO, LADO), Image.LANCZOS)

    # Comprime buscando ficar abaixo do alvo de tamanho
    for q in range(88, 40, -4):
        rec.save(SAIDA, "JPEG", quality=q, optimize=True, progressive=True)
        kb = os.path.getsize(SAIDA) / 1024
        if kb <= ALVO_KB:
            break
    print(f"Gerado: og-image.jpg  {LADO}x{LADO}  ~{kb:.0f} KB  (qualidade {q})")


if __name__ == "__main__":
    main()
