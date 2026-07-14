# 💍 Convite de Casamento — Kelvin & Bruna

Site estático de convite de casamento com **link e miniatura personalizados por convidado**.
Cada convidado recebe um link próprio (ex: `seusite.com/convite/maria-e-familia/`) e, ao
compartilhar no **WhatsApp**, a prévia mostra o nome dele:

> **Maria e Família, você está convidado(a)! 💍**
> Kelvin & Bruna vão se casar em 05/09/2026...
> _[imagem do casal]_

---

## ⚠️ Por que existe um passo de "build"?

O WhatsApp (e Facebook, Telegram, etc.) **não executa JavaScript** quando gera a miniatura.
Ele lê apenas o HTML "cru" que o servidor entrega. Por isso **não dá** para personalizar a
prévia via JS no navegador — a prévia sairia sempre igual.

A solução é **gerar uma página HTML pronta para cada convidado**, com as meta tags
[Open Graph](https://ogp.me/) (`og:title`, `og:description`) já preenchidas. É exatamente
o que o script de build faz. O site continua 100% estático (sem servidor).

---

## 📁 Estrutura

```
config.json          → Todos os dados: noivos, data, local, WhatsApp e lista de convidados
template.html        → Modelo da página do convite (com {{marcadores}} e CSS embutido)
scripts/
  ├── gerar-og.py    → Gera a imagem fixa da miniatura (dist/og-image.png)
  └── gerar.mjs      → Gera uma página HTML por convidado em dist/
dist/                → SAÍDA pronta para hospedar (gerada pelos scripts)
  ├── index.html                     → página genérica (sem convidado)
  ├── og-image.png                   → imagem da miniatura (1200x630)
  └── convite/<slug>/index.html      → página personalizada de cada convidado
```

---

## 🚀 Como usar

### 1. Ajuste os seus dados em `config.json`

```jsonc
{
  "baseUrl": "https://SEU-DOMINIO.com",   // ← IMPORTANTE: seu domínio real (sem barra no fim)
  "noivos": "Kelvin & Bruna",
  "dataExtenso": "05 de setembro de 2026",
  "dataCurta": "05/09/2026",
  "dataISO": "2026-09-05T16:00:00",        // usado na contagem regressiva
  "horario": "16h",
  "local": "Local a definir",
  "whatsappConfirmacao": "5599999999999",  // número que recebe as confirmações (com DDI 55)
  "convidados": [
    { "slug": "maria-e-familia", "nome": "Maria e Família" },
    { "slug": "joao-silva",      "nome": "João Silva" }
  ]
}
```

- **`baseUrl`** precisa ser o domínio real e público, porque o WhatsApp exige a **URL absoluta**
  da imagem. Enquanto estiver `SEU-DOMINIO.com`, a miniatura não aparece.
- Cada convidado tem um **`slug`** (parte do link, sem espaços/acentos) e um **`nome`**
  (exibido na página e na prévia). Para adicionar convidados, é só incluir novos itens na lista.

### 2. Gere o site

Precisa de **Node.js** e **Python 3** (com Pillow: `pip install Pillow`).

```bash
npm run build      # gera a imagem + todas as páginas
```

Ou separadamente:

```bash
npm run og         # só a imagem da miniatura (dist/og-image.png)
npm run gerar      # só as páginas HTML
```

### 3. Veja localmente

```bash
npm run preview    # sobe em http://localhost:8080
```

Abra `http://localhost:8080/convite/maria-e-familia/` para ver a página de um convidado.

---

## 🌐 Como publicar

Qualquer hospedagem de site estático serve. A pasta a publicar é **`dist/`**.

- **GitHub Pages:** em _Settings → Pages_, publique a pasta `dist/` (ou mova o conteúdo para a raiz).
  Já existe um `dist/.nojekyll` para evitar processamento do Jekyll.
- **Netlify / Vercel / Cloudflare Pages:** _publish directory_ = `dist`, _build command_ = `npm run build`.

Depois de publicar, o link de cada convidado fica assim:

```
https://SEU-DOMINIO.com/convite/maria-e-familia/
```

É esse link que você envia no WhatsApp. 🎉

---

## 🔍 Testar a prévia da miniatura

Depois de publicado (com `baseUrl` correto):

- **Facebook / WhatsApp:** https://developers.facebook.com/tools/debug/ — cole o link e clique em
  _Scrape Again_ para forçar a atualização do cache.
- **Telegram:** https://t.me/WebpageBot — envie o link.

> 💡 O WhatsApp guarda a prévia em cache. Se você mudar algo, use o depurador do Facebook acima
> para forçar a re-leitura, senão o WhatsApp pode continuar mostrando a versão antiga.

---

## 🎨 Personalizar o visual

- **Página:** edite o `template.html` (as cores estão nas variáveis CSS `:root` no topo).
- **Imagem da miniatura:** edite `scripts/gerar-og.py` (cores, textos, layout) e rode `npm run og`.

Depois de qualquer alteração, rode `npm run build` novamente.
