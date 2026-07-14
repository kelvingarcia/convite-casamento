# 💍 Convite de casamento — Kelvin & Bruna

Réplica do nosso convite do **Convitia**, hospedada no **GitHub Pages**. O link abre
um **envelope** que, ao ser clicado, revela a **página do convite** com todas as
informações do grande dia.

```
index.html   →  ENVELOPE  (foto do abraço + envelope sage "Clique para abrir")
      │
      └── ao clicar, a aba abre e leva para ↓
convite.html →  CONVITE   (foto + nomes, data/hora, verso, contagem, lista de
                           presentes, localização, confirmação de presença)
```

Link compartilhado (também gera a miniatura no WhatsApp):

```
https://kelvingarcia.github.io/convite-casamento/
```

## ✨ Conteúdo (igual ao Convitia)

- **Kelvin & Bruna** — nomes na fonte **The Nautigal** (caligrafia).
- **05 de setembro de 2026 · 09:30**
- Verso: *“E, sobre tudo isto, revesti-vos de amor, que é o vínculo da perfeição.”* — Colossenses 3:14
- **Contagem regressiva** até a data.
- **Lista de Presentes** → [casar.com](https://noivos.casar.com/bruna-e-kelvin-2026-09-05/)
- **Localização:** Villaggio Europeo — R. da Mooca, 1415 - Mooca, São Paulo - SP
- **Confirmação de presença:** a *Karol Assessoria* entra em contato pelo WhatsApp.
- Encerramento: *“Esperamos por você!”*

## 🎨 Design

- Paleta **verde-oliva + branco + dourado**; raminhos de folhas em SVG.
- Fontes **hospedadas localmente** (pasta `assets/fonts/`, via Fontsource) —
  funcionam offline, sem depender do Google Fonts:
  - `The Nautigal` (nomes / caligrafia)
  - `Cormorant Garamond` (corpo / serifa)

## 📁 Arquivos

```
index.html                  → página do ENVELOPE
convite.html                → página do CONVITE
assets/fontes.css           → declarações @font-face (fontes locais)
assets/fonts/*.woff2        → arquivos das fontes
assets/envelope-abraco.jpg  → foto da capa do envelope
assets/hero-maos.jpg        → foto do topo do convite (MASP)
assets/foto-toque.jpg       → foto das mãos (divisória)
assets/fundo-floresta.jpg   → fundo da contagem regressiva
assets/foto-parque.jpg      → foto do parque (divisória)
assets/foto-beijo.jpg       → foto final
assets/foto-original.jpeg   → foto original em alta (backup)
og-image.jpg                → miniatura do WhatsApp (1200x1200)
scripts/preparar-imagem.py  → gera a og-image.jpg
.nojekyll                   → evita o Jekyll no GitHub Pages
```

## ✅ Como publicar no GitHub Pages

1. Leve este código para a branch publicada (merge para a `main`, ou aponte o Pages
   para a branch com os arquivos).
2. **Settings → Pages** → *Deploy from a branch* → branch + pasta **`/ (root)`** → **Save**.
3. Abra `https://kelvingarcia.github.io/convite-casamento/` — deve aparecer o
   **envelope**; ao clicar, abre o **convite**. ✅
4. Para atualizar a miniatura no WhatsApp, use o
   [depurador do Facebook](https://developers.facebook.com/tools/debug/) (*Scrape Again*).

## 🔧 Editar depois

- **Textos / links:** direto no `convite.html` (data, hora, verso, endereço, lista de
  presentes, etc.).
- **Fotos:** substitua os arquivos em `assets/` mantendo os nomes (ideal ~1200px de
  largura, JPEG progressivo).
