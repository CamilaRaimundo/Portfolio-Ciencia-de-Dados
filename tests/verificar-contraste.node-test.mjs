import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import {
  checkContrast,
  contrastRatio,
  parseCustomProperties,
  relativeLuminance,
  resolveColor,
  validatePairsConfig,
} from '../scripts/verificar-contraste.mjs';

describe('relativeLuminance', () => {
  it('retorna 1 para branco e 0 para preto', () => {
    assert.equal(relativeLuminance('#ffffff'), 1);
    assert.equal(relativeLuminance('#000000'), 0);
  });
});

describe('contrastRatio', () => {
  it('retorna 21 para preto sobre branco', () => {
    assert.equal(contrastRatio('#000000', '#ffffff'), 21);
  });

  it('não depende da ordem das cores', () => {
    assert.equal(contrastRatio('#767676', '#ffffff'), contrastRatio('#ffffff', '#767676'));
  });

  it('reconhece #767676 sobre branco como o cinza mais claro aprovado para texto', () => {
    assert.ok(contrastRatio('#767676', '#ffffff') >= 4.5);
    assert.ok(contrastRatio('#777777', '#ffffff') < 4.5);
  });
});

describe('parseCustomProperties', () => {
  it('ignora comentários', () => {
    const properties = parseCustomProperties('/* --old: #000; */ :root { --bg: #fff; }');
    assert.deepEqual([...properties.keys()], ['--bg']);
  });

  it('rejeita token definido duas vezes', () => {
    assert.throws(
      () => parseCustomProperties(':root { --bg: #fff; } .dark { --bg: #000; }'),
      /definido mais de uma vez: --bg/,
    );
  });
});

describe('resolveColor', () => {
  const properties = parseCustomProperties(`
    :root {
      --white: #fff;
      --ink: #111111;
      --bg: light-dark(var(--white), var(--ink));
      --alias: var(--bg);
      --loop-a: var(--loop-b);
      --loop-b: var(--loop-a);
      --translucent: rgb(0 0 0 / 50%);
    }
  `);

  it('escolhe o ramo de light-dark() conforme o modo', () => {
    assert.equal(resolveColor('--bg', 'light', properties), '#ffffff');
    assert.equal(resolveColor('--bg', 'dark', properties), '#111111');
  });

  it('segue cadeias de var()', () => {
    assert.equal(resolveColor('--alias', 'dark', properties), '#111111');
  });

  it('detecta referência circular', () => {
    assert.throws(() => resolveColor('--loop-a', 'light', properties), /Referência circular/);
  });

  it('acusa token inexistente', () => {
    assert.throws(() => resolveColor('--nope', 'light', properties), /não encontrado: --nope/);
  });

  it('recusa formatos de cor que não sabe verificar', () => {
    assert.throws(() => resolveColor('--translucent', 'light', properties), /Valor não suportado/);
  });
});

describe('validatePairsConfig', () => {
  it('aceita a configuração esperada', () => {
    const config = { text: [['--text', '--bg']], nonText: [] };
    assert.equal(validatePairsConfig(config), config);
  });

  it('recusa chave desconhecida', () => {
    assert.throws(() => validatePairsConfig({ texto: [] }), /Chaves desconhecidas/);
  });

  it('recusa chave herdada de Object', () => {
    assert.throws(() => validatePairsConfig({ toString: [] }), /Chaves desconhecidas/);
  });

  it('recusa configuração vazia, que aprovaria tudo sem verificar nada', () => {
    assert.throws(() => validatePairsConfig({}), /pelo menos um par/);
    assert.throws(() => validatePairsConfig({ text: [] }), /pelo menos um par/);
  });

  it('recusa configuração que não é objeto', () => {
    assert.throws(() => validatePairsConfig([]), /precisa ser um objeto/);
  });

  it('recusa par malformado', () => {
    assert.throws(() => validatePairsConfig({ text: [['--text']] }), /lista de pares/);
    assert.throws(() => validatePairsConfig({ text: [['text', '--bg']] }), /lista de pares/);
  });
});

describe('checkContrast', () => {
  it('reprova par abaixo do mínimo de texto', () => {
    const css = ':root { --bg: #ffffff; --faint: #aaaaaa; }';
    const [result] = checkContrast(css, { text: [['--faint', '--bg']] });
    assert.equal(result.passes, false);
    assert.equal(result.minimum, 4.5);
  });

  it('aplica 3:1 para elementos que não são texto', () => {
    const css = ':root { --bg: #ffffff; --border: #949494; }';
    const [result] = checkContrast(css, { nonText: [['--border', '--bg']] });
    assert.equal(result.passes, true);
  });

  it('verifica só o modo claro quando o tema não usa light-dark()', () => {
    const css = ':root { --bg: #ffffff; --text: #000000; }';
    const results = checkContrast(css, { text: [['--text', '--bg']] });
    assert.deepEqual(
      results.map((result) => result.mode),
      ['light'],
    );
  });

  it('aprova todas as combinações declaradas nos tokens do projeto', () => {
    const css = readFileSync(new URL('../src/styles/tokens.css', import.meta.url), 'utf8');
    const config = JSON.parse(
      readFileSync(new URL('../src/styles/contraste.json', import.meta.url), 'utf8'),
    );
    const failures = checkContrast(css, config).filter((result) => !result.passes);
    assert.deepEqual(failures, []);
  });
});

describe('linha de comando', () => {
  const projectRoot = fileURLToPath(new URL('..', import.meta.url));
  const run = (...args) =>
    spawnSync(process.execPath, ['scripts/verificar-contraste.mjs', ...args], {
      cwd: projectRoot,
      encoding: 'utf8',
    });

  it('sai com 0 quando os tokens do projeto passam', () => {
    const { status, stdout } = run();
    assert.equal(status, 0);
    assert.match(stdout, /combinações aprovadas/);
  });

  it('sai com 1 e explica quando o arquivo não existe', () => {
    const { status, stderr } = run('inexistente.css');
    assert.equal(status, 1);
    assert.match(stderr, /^Erro: /);
  });
});
