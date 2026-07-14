#!/usr/bin/env node
/**
 * Gera o site estático do convite a partir de `config.json` e `template.html`.
 *
 * Para CADA convidado é criada uma página própria em:
 *     dist/convite/<slug>/index.html
 * com as meta tags Open Graph (og:title / og:description) já personalizadas.
 * Isso é o que faz a prévia do WhatsApp aparecer personalizada — o WhatsApp
 * lê o HTML pronto do servidor e NÃO executa JavaScript.
 *
 * Também é gerada uma página genérica em dist/index.html.
 *
 * Uso:  node scripts/gerar.mjs
 */
import { readFileSync, writeFileSync, mkdirSync, rmSync, existsSync, copyFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const RAIZ = dirname(dirname(fileURLToPath(import.meta.url)));
const DIST = join(RAIZ, "dist");

const cfg = JSON.parse(readFileSync(join(RAIZ, "config.json"), "utf-8"));
const template = readFileSync(join(RAIZ, "template.html"), "utf-8");

const baseUrl = String(cfg.baseUrl || "").replace(/\/+$/, "");

// Escapa texto para uso seguro dentro de HTML e de atributos.
function esc(v) {
  return String(v ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

// Substitui todos os {{PLACEHOLDER}} pelos valores fornecidos.
function preencher(tpl, vars) {
  return tpl.replace(/\{\{(\w+)\}\}/g, (_, chave) =>
    Object.prototype.hasOwnProperty.call(vars, chave) ? vars[chave] : ""
  );
}

function linkWhatsapp(nome) {
  const num = String(cfg.whatsappConfirmacao || "").replace(/\D/g, "");
  let texto = cfg.textoConfirmacao || `Confirmo minha presença no casamento de ${cfg.noivos}.`;
  if (nome) texto = `Olá! Sou ${nome} e confirmo minha presença no casamento de ${cfg.noivos}. 💍`;
  return `https://wa.me/${num}?text=${encodeURIComponent(texto)}`;
}

const descricaoBase =
  `${cfg.noivos} vão se casar em ${cfg.dataCurta}. Toque para ver o convite e confirmar sua presença.`;
const ogImage = `${baseUrl}/og-image.png`;

function gerarPagina({ nome, slug }) {
  const personalizado = Boolean(nome);
  const ogTitle = personalizado
    ? `${nome}, você está convidado(a)! 💍`
    : `${cfg.noivos} vão se casar!`;
  const ogUrl = personalizado ? `${baseUrl}/convite/${slug}/` : `${baseUrl}/`;
  const blocoConvidado = personalizado
    ? `<p class="saudacao">Com muito carinho, convidamos</p>\n      <p class="convidado">${esc(nome)}</p>`
    : "";

  const vars = {
    PAGE_TITLE: esc(personalizado ? `${nome} • ${cfg.noivos}` : cfg.noivos),
    OG_TITLE: esc(ogTitle),
    OG_DESCRIPTION: esc(descricaoBase),
    OG_URL: esc(ogUrl),
    OG_IMAGE: esc(ogImage),
    BLOCO_CONVIDADO: blocoConvidado,
    NOIVOS: esc(cfg.noivos),
    MENSAGEM: esc(cfg.mensagem || ""),
    DATA_EXTENSO: esc(cfg.dataExtenso || cfg.dataCurta || ""),
    LOCAL: esc([cfg.local, cfg.cidade].filter(Boolean).join(" — ")),
    DATA_ISO: esc(cfg.dataISO || ""),
    WHATSAPP_LINK: esc(linkWhatsapp(nome)),
  };

  const html = preencher(template, vars);
  const destino = personalizado ? join(DIST, "convite", slug) : DIST;
  mkdirSync(destino, { recursive: true });
  writeFileSync(join(destino, "index.html"), html, "utf-8");
  return personalizado ? `convite/${slug}/` : "index.html";
}

// ---- Limpa e regenera as páginas HTML (preserva og-image.png) ----
if (existsSync(join(DIST, "convite"))) rmSync(join(DIST, "convite"), { recursive: true });

const gerados = [];
gerados.push(gerarPagina({})); // página genérica
for (const c of cfg.convidados || []) {
  if (!c || !c.slug || !c.nome) {
    console.warn("Convidado ignorado (falta slug ou nome):", JSON.stringify(c));
    continue;
  }
  gerados.push(gerarPagina(c));
}

// Garante que a imagem exista em dist/ (gerada por scripts/gerar-og.py)
if (!existsSync(join(DIST, "og-image.png"))) {
  console.warn("\n⚠  dist/og-image.png não encontrada. Rode antes:  python3 scripts/gerar-og.py\n");
}

// Aviso se o domínio ainda for o placeholder
if (!baseUrl || baseUrl.includes("SEU-DOMINIO")) {
  console.warn("⚠  Ajuste \"baseUrl\" em config.json para o seu domínio real —");
  console.warn("   o WhatsApp precisa da URL ABSOLUTA da imagem para exibir a miniatura.\n");
}

console.log(`✓ ${gerados.length} página(s) gerada(s) em dist/:`);
for (const g of gerados) console.log("   • " + g);
console.log("\nEstrutura pronta para hospedar (GitHub Pages, Netlify, Vercel, etc.).");
