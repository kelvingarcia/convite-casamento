# 💍 Convite de casamento — Kelvin & Bruna

Site do nosso convite de casamento, publicado no **GitHub Pages**. Agora o convite
é **hospedado aqui mesmo** (não redireciona mais para o Convitia): o link abre um
**envelope** que, ao ser tocado, revela a **página do convite** com todas as
informações do grande dia.

```
index.html   →  ENVELOPE  (capa lacrada, "toque para abrir") + miniatura do WhatsApp
      │
      └── ao tocar, a aba abre e leva para ↓
convite.html →  CONVITE   (hero com foto, contagem regressiva, cerimônia, festa,
                           nossa história, confirmação de presença, presentes, traje)
```

O link que você compartilha continua sendo:

```
https://kelvingarcia.github.io/convite-casamento/
```

Ao compartilhar no WhatsApp, ele mostra a **foto de vocês** com o texto
personalizado (as meta tags `og:` no topo do `index.html`), e ao tocar a pessoa
cai no envelope e depois no convite.

---

## 📁 Arquivos

```
index.html                        → página do ENVELOPE (capa + meta tags da miniatura)
convite.html                      → página do CONVITE (todas as informações)
og-image.jpg                      → miniatura para o WhatsApp (1200x1200)
assets/foto-hero.jpg              → foto vertical usada na capa do convite
assets/foto-duo.jpg               → versão em duotone verde-oliva (fundo de seção)
assets/foto-original.jpeg         → foto original (backup / para gerar novas versões)
scripts/preparar-imagem.py        → gera a og-image.jpg (miniatura do WhatsApp)
scripts/preparar-imagens-convite.py → gera foto-hero.jpg e foto-duo.jpg
.nojekyll                         → evita o processamento do Jekyll no GitHub Pages
```

Paleta: **verde-oliva + creme**, com detalhes em dourado. Fontes: *Cormorant
Garamond* (títulos) e *Jost* (rótulos), carregadas do Google Fonts.

---

## ✍️ O que ainda falta preencher (dados reais)

A estrutura, o design e as animações estão prontos. Alguns dados ainda estão como
**"a confirmar"** porque dependem de vocês. Abra o `convite.html` e procure pelos
comentários **`EDITAR:`** — cada um marca um ponto a completar:

- **Cerimônia e festa:** horário, nome do local, endereço e o link do Google Maps.
- **Contagem regressiva:** o horário exato do casamento (hoje está às 16h como base).
- **Cidade/estado** exibidos na capa (hoje: *São Paulo · SP*).
- **Mensagem de convite / versículo** — troque pelo texto de vocês.
- **Nossa história** — os marcos e textos da linha do tempo.
- **Confirmação de presença** — o número de WhatsApp (`data-whatsapp="55DDXXXXXXXXX"`
  no botão) e a data limite.
- **Lista de presentes** — o link da lista ou a chave PIX.
- **Traje** e **hashtag** (`#KelvineBruna`).

> As etiquetas *"a confirmar"* / *"editar"* aparecem no próprio convite justamente
> para não esquecermos nenhum campo. Assim que preencher, elas somem.

---

## ✅ Passos para publicar no GitHub Pages

### 1. Levar este código para a branch publicada
O GitHub Pages publica a partir de uma branch (normalmente a `main`). Faça o merge
da branch de trabalho para a `main` (via Pull Request) **ou** aponte o Pages para a
branch onde estão os arquivos.

### 2. Ativar o GitHub Pages
No repositório: **Settings → Pages**
- **Source:** _Deploy from a branch_
- **Branch:** `main` (ou a branch com os arquivos), pasta **`/ (root)`**
- **Save** e aguarde ~1–2 minutos.

### 3. Testar
Abra `https://kelvingarcia.github.io/convite-casamento/` — deve aparecer o
**envelope**; ao tocar, ele abre e mostra o **convite**. ✅

### 4. Forçar a miniatura no WhatsApp
O WhatsApp guarda a prévia em cache. Antes de divulgar:
- Acesse <https://developers.facebook.com/tools/debug/>
- Cole o link e clique em **Depurar / Scrape Again**.

---

## 🔧 Ajustes de imagem

### Trocar as fotos do convite
1. Substitua `assets/foto-original.jpeg` pela nova foto.
2. Rode `python3 scripts/preparar-imagens-convite.py` (precisa de `pip install Pillow`).
3. Para atualizar a miniatura do WhatsApp, rode também `python3 scripts/preparar-imagem.py`.
4. Faça commit das novas imagens e rode o *Scrape Again* no depurador do Facebook.
