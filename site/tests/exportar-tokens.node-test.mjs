import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildDesignTokens } from '../scripts/exportar-tokens.mjs';

const CSS = `
  :root { --ink: #111111; --paper: #ffffff; --text: light-dark(var(--ink), var(--paper)); }
  @theme { --color-*: initial; --font-body: 'Minha Fonte', sans-serif; --radius-card: 1rem; }
  @theme inline { --color-text: var(--text); --color-custom: var(--ink); }
`;

describe('buildDesignTokens', () => {
  it('resolve cada cor nos dois temas', () => {
    const { color } = buildDesignTokens(CSS, 'Produto');
    assert.deepEqual(color.tokens[0].value, { light: '#111111', dark: '#ffffff' });
    assert.deepEqual(
      color.themes.map((theme) => theme.id),
      ['light', 'dark'],
    );
  });

  it('exporta só o tema claro quando não há light-dark()', () => {
    const { color } = buildDesignTokens(':root { --color-text: #000; }', 'Produto');
    assert.deepEqual(color.tokens[0].value, { light: '#000000' });
  });

  it('descreve o uso de todo token, inclusive os específicos do projeto', () => {
    const { color } = buildDesignTokens(CSS, 'Produto');
    assert.match(color.tokens[0].usage, /Texto/);
    assert.match(color.tokens[1].usage, /Papel custom/);
  });

  it('exporta fontes e raios', () => {
    const { type, radius } = buildDesignTokens(CSS, 'Produto');
    assert.equal(type.families.body, '"Minha Fonte", sans-serif');
    assert.equal(radius.tokens[0].value, '1rem');
  });

  it('só exporta estilos de texto de famílias que existem', () => {
    const { type } = buildDesignTokens(CSS, 'Produto');
    assert.deepEqual(
      type.groups.map((group) => group.family),
      ['body'],
    );
  });

  it('exige nome do produto', () => {
    assert.throws(() => buildDesignTokens(CSS, ' '), /nome do produto/);
  });

  it('exige ao menos uma cor', () => {
    assert.throws(() => buildDesignTokens(':root { --ink: #000; }', 'Produto'), /Nenhum token/);
  });
});

describe('linha de comando', () => {
  const projectRoot = fileURLToPath(new URL('..', import.meta.url));
  const run = (...args) =>
    spawnSync(process.execPath, ['scripts/exportar-tokens.mjs', ...args], { cwd: projectRoot, encoding: 'utf8' });

  it('gera o arquivo a partir dos tokens do projeto', () => {
    const directory = mkdtempSync(join(tmpdir(), 'tokens-'));
    try {
      const output = join(directory, 'tokens.json');
      assert.equal(run('Produto', output).status, 0);
      assert.ok(JSON.parse(readFileSync(output, 'utf8')).color.tokens.length > 0);
    } finally {
      rmSync(directory, { recursive: true, force: true });
    }
  });

  it('sai com 1 quando falta o arquivo de saída', () => {
    assert.equal(run('Produto').status, 1);
  });
});
