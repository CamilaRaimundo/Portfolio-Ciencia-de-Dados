#!/usr/bin/env node
/**
 * Exporta os tokens já resolvidos para ferramentas de design, que não entendem var() nem light-dark().
 * O tokens.css continua sendo a única fonte: o JSON gerado nunca é editado à mão.
 * Uso: node scripts/exportar-tokens.mjs "Nome do produto" saida.json [caminho/tokens.css]
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { parseCustomProperties, resolveColor } from './verificar-contraste.mjs';

const SPACING_STEPS = [1, 2, 3, 4, 6, 8, 12, 16];
const SPACING_UNIT_PX = 4;
const THEME_NAME = { light: 'Claro', dark: 'Escuro' };

// Os mesmos papéis da seção 4 do DESIGN.md, com os tamanhos das classes do Tailwind.
const TEXT_GROUPS = [
  {
    name: 'Títulos',
    family: 'display',
    styles: [
      { name: 'page-title', fontSize: '30px', lineHeight: '36px', fontWeight: 600 },
      { name: 'section-title', fontSize: '20px', lineHeight: '28px', fontWeight: 600 },
    ],
  },
  {
    name: 'Texto',
    family: 'body',
    styles: [
      { name: 'body', fontSize: '16px', lineHeight: '24px', fontWeight: 400 },
      { name: 'label', fontSize: '14px', lineHeight: '20px', fontWeight: 500 },
    ],
  },
];

const USAGE_RULES = [
  [/^bg$/, 'Fundo da página.'],
  [/^surface/, 'Fundo de painéis, linhas e controles.'],
  [/^text/, 'Texto sobre bg e surface.'],
  [/^border-strong$/, 'Contorno de campos e controles.'],
  [/^border/, 'Divisória decorativa.'],
  [/^on-/, 'Texto e ícone sobre a cor sólida de mesmo nome.'],
  [/^primary-subtle$/, 'Fundo de item selecionado.'],
  [/^primary-text$/, 'Link e texto na cor da marca.'],
  [/^primary/, 'Fundo da ação principal.'],
  [/^focus/, 'Anel de foco do teclado.'],
  [/^(success|warning|danger|info)-subtle$/, 'Fundo de mensagem de status.'],
  [/^(success|warning|danger|info)$/, 'Texto e ícone de status.'],
];

function describeUsage(name) {
  return USAGE_RULES.find(([pattern]) => pattern.test(name))?.[1] ?? `Papel ${name}, descrito no DESIGN.md.`;
}

function entriesWithPrefix(properties, prefix) {
  return [...properties]
    .filter(([name]) => name.startsWith(prefix))
    .map(([name, value]) => ({ name: name.slice(prefix.length), property: name, value }));
}

export function buildDesignTokens(css, productName) {
  if (!productName?.trim()) {
    throw new Error('Informe o nome do produto.');
  }
  const properties = parseCustomProperties(css);
  const colors = entriesWithPrefix(properties, '--color-');
  if (colors.length === 0) {
    throw new Error('Nenhum token --color-* encontrado em @theme.');
  }
  const modes = css.includes('light-dark(') ? ['light', 'dark'] : ['light'];

  return {
    name: productName,
    version: 1,
    color: {
      themes: modes.map((id) => ({ id, name: THEME_NAME[id] })),
      tokens: colors.map(({ name, property }) => ({
        name,
        value: Object.fromEntries(modes.map((mode) => [mode, resolveColor(property, mode, properties)])),
        usage: describeUsage(name),
      })),
    },
    type: {
      families: Object.fromEntries(
        entriesWithPrefix(properties, '--font-').map(({ name, value }) => [name, value.replaceAll("'", '"')]),
      ),
      groups: TEXT_GROUPS.filter(({ family }) => properties.has(`--font-${family}`)),
    },
    spacing: {
      tokens: SPACING_STEPS.map((step) => ({
        name: `space-${step}`,
        value: `${step * SPACING_UNIT_PX}px`,
        usage: `Passo ${step} da escala de espaçamento.`,
      })),
    },
    radius: {
      tokens: entriesWithPrefix(properties, '--radius-').map(({ name, value }) => ({
        name: `radius-${name}`,
        value,
        usage: `Cantos de ${name}.`,
      })),
    },
  };
}

function main([productName, outputPath, tokensPath = 'src/styles/tokens.css']) {
  if (!outputPath) {
    throw new Error('Uso: node scripts/exportar-tokens.mjs "Nome do produto" saida.json [tokens.css]');
  }
  const tokens = buildDesignTokens(readFileSync(tokensPath, 'utf8'), productName);
  writeFileSync(outputPath, `${JSON.stringify(tokens, null, 2)}\n`);
  console.log(`${tokens.color.tokens.length} cores exportadas para ${outputPath}`);
}

const entryPoint = process.argv[1];
if (entryPoint && import.meta.url === pathToFileURL(entryPoint).href) {
  try {
    main(process.argv.slice(2));
  } catch (error) {
    console.error(`Erro: ${error.message}`);
    process.exitCode = 1;
  }
}
