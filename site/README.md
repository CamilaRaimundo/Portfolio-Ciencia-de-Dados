# Site do portfólio

No ar em [camila-raimundo.vercel.app](https://camila-raimundo.vercel.app).

A **página inicial** apresenta a trajetória inteira: projetos, experiência,
segurança e contato. Ela é escrita à mão em `publico/` (`index.html`,
`camila.css`, `inicio.css`, `inicio.js` e `pecas.js`).

O resto é gerado em Python, a partir do que cada projeto mediu (nenhum número
é digitado no HTML):

- a **vitrine de dados**, em [`/dados`](https://camila-raimundo.vercel.app/dados),
  com os onze projetos e o mercado de dados;
- o **site de cada projeto**, uma página própria publicada a partir do
  repositório dele, em `mis-recuperacao-de-credito.vercel.app` até
  `robo-de-conciliacao.vercel.app`.

## Como funciona

```mermaid
flowchart LR
    GH[main de cada repositório<br/>resultados.json, tabela do Relatório Gerencial em Excel, medição do SQL Analítico] --> D[scripts/sincronizar_resultados.py<br/>cópia em dados/]
    D --> G[gerador/dados.py<br/>lê e confere]
    G --> S[gerador/graficos.py<br/>SVG na quadrícula]
    T[src/styles/tokens.css<br/>+ site.css] --> P[publico/estilo.css]
    G & S --> H[publico/dados/index.html<br/>vitrine]
    G & S --> J[projetos/pasta/index.html<br/>página de cada projeto]
    J --> E[scripts/exportar_site_do_projeto.py<br/>site/ no repositório do projeto]
```

- **Nada inline.** A página inicial só aceita script do próprio site
  (`script-src 'self'`); a vitrine e as páginas dos projetos não usam script
  nenhum e declaram `script-src 'none'`.
- **Tokens.** Cor só em `src/styles/tokens.css`, com contraste conferido por
  `scripts/verificar-contraste.mjs`. A identidade está em [DESIGN.md](DESIGN.md).
- **Sincronia.** O teste `test_publico_versionado_esta_atualizado` falha se
  algum resultado mudar e a vitrine ou a página de um projeto não for gerada
  de novo. `sincronizar_resultados.py --conferir` diz se a cópia em `dados/`
  está atrás da `main` de algum projeto.

## Como gerar

```bash
cd site
uv run python scripts/sincronizar_resultados.py   # baixa os resultados da main de cada projeto
uv run python -m gerador                          # vitrine e páginas dos projetos
node scripts/verificar-contraste.mjs              # 62 pares de cor, dois temas

# site de um projeto, dentro do repositório dele
uv run python scripts/exportar_site_do_projeto.py SQL-Analitico-Ecommerce ../../SQL-Analitico-Ecommerce
```

Para ver: `python -m http.server -d publico` e abrir `localhost:8000`.

## Como testar

```bash
uv run pytest
node --test site/tests/verificar-contraste.node-test.mjs site/tests/exportar-tokens.node-test.mjs
```

## Publicação

`vercel.json` serve a pasta `publico/` sem passo de construção e manda os
cabeçalhos de segurança (CSP, HSTS, `nosniff`, `Referrer-Policy`,
`Permissions-Policy`). Cada site de projeto leva o mesmo `vercel.json`. Na
Vercel, a `main` de cada repositório é a produção e a `develop` é a prévia.
