# 💍 Convite Kelvin & Bruna — link com miniatura personalizada (WhatsApp)

Este repositório publica uma **página-capa** no GitHub Pages que serve para:

1. **Controlar a miniatura** que aparece quando o link é compartilhado no WhatsApp
   (usando a foto de vocês, em vez da prévia padrão).
2. **Redirecionar** quem clica para o convite real no Convitia:
   👉 `https://convitia.com.br/envelope/kelvinebruna`

Ou seja: você compartilha **o link do GitHub Pages**, o WhatsApp mostra a **sua foto**
com o texto personalizado, e ao tocar a pessoa cai direto no convite do Convitia.

```
Link compartilhado (GitHub Pages)
        │
        ├── WhatsApp lê as meta tags  ➜  mostra a FOTO + texto  (miniatura)
        │
        └── Pessoa clica              ➜  redireciona p/ convitia.com.br/envelope/kelvinebruna
```

> **Por que precisa dessa página no meio?** O WhatsApp lê as meta tags (`og:`) da URL
> que você cola e **não segue redirecionamentos nem executa JavaScript**. Então, para
> escolher a miniatura, ela precisa estar nessa página-capa — que é o link que você
> divulga.

---

## 📁 Arquivos

```
index.html                  → a página-capa (meta tags da miniatura + redirecionamento)
og-image.jpg                → a miniatura otimizada para o WhatsApp (1200x1200, ~190 KB)
assets/foto-original.jpeg   → a foto original (backup, caso queira gerar outra versão)
scripts/preparar-imagem.py  → script que gera a og-image.jpg a partir da foto original
.nojekyll                   → evita o processamento do Jekyll no GitHub Pages
```

O link final que você vai compartilhar será:

```
https://kelvingarcia.github.io/convite-casamento/
```

---

## ✅ Passos manuais que VOCÊ precisa fazer

O código já está pronto e no repositório. Faltam só estes passos no site do GitHub
(feitos uma única vez):

### 1. Levar este código para a branch `main`
Os arquivos estão na branch `claude/personalized-link-thumbnail-aa7hsf`. O GitHub Pages
publica a partir de uma branch (normalmente a `main`). Faça o merge:

- Abra um Pull Request dessa branch para a `main` e faça o merge, **ou**
- Se preferir, defina a própria branch como fonte do Pages no passo seguinte.

### 2. Ativar o GitHub Pages
No repositório, vá em **Settings → Pages** e configure:

- **Source:** _Deploy from a branch_
- **Branch:** `main` (ou a branch onde estão os arquivos) e pasta **`/ (root)`**
- Clique em **Save**

Aguarde ~1 a 2 minutos. O GitHub vai mostrar a mensagem:
_"Your site is live at https://kelvingarcia.github.io/convite-casamento/"_

### 3. Testar o link
- Abra `https://kelvingarcia.github.io/convite-casamento/` no navegador — você deve ser
  redirecionado automaticamente para o convite no Convitia. ✅

### 4. Forçar/checar a miniatura do WhatsApp
O WhatsApp guarda a prévia em cache. Antes de divulgar, force a leitura das meta tags:

- Acesse o **depurador do Facebook**: <https://developers.facebook.com/tools/debug/>
- Cole `https://kelvingarcia.github.io/convite-casamento/` e clique em **Depurar / Scrape Again**
- Confira se aparece a foto de vocês e o texto _"Kelvin & Bruna vão se casar!"_

> Se você já tinha compartilhado o link antes de ativar tudo, o WhatsApp pode mostrar a
> versão antiga por um tempo. O _Scrape Again_ acima resolve isso.

### 5. Compartilhar 🎉
Envie o link `https://kelvingarcia.github.io/convite-casamento/` no WhatsApp e confira a prévia.

---

## 🔧 Ajustes opcionais

### Trocar a foto da miniatura
1. Substitua `assets/foto-original.jpeg` pela nova foto.
2. Rode: `python3 scripts/preparar-imagem.py` (precisa de Python 3 + `pip install Pillow`).
3. Faça commit da nova `og-image.jpg`.
4. Rode o _Scrape Again_ no depurador do Facebook para atualizar o cache.

### Mudar o texto da miniatura ou o destino do redirecionamento
Edite o `index.html`. Os pontos ficam bem no topo, comentados:
- `og:title` / `og:description` → texto da prévia.
- As URLs `https://convitia.com.br/envelope/kelvinebruna` → destino do redirecionamento.

### Usar um domínio próprio (ex.: `convite.seudominio.com`)
Se configurar um domínio customizado no GitHub Pages, atualize também as URLs
`og:url` e `og:image` no `index.html` para o novo domínio (o WhatsApp precisa da URL
**absoluta** da imagem).
