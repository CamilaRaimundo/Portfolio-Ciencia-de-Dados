"""Montagem do HTML estático.

A página não tem script nem estilo inline: a CSP pode ser `default-src
'self'` sem exceção. Todo texto que vem de arquivo passa por `escape`, mesmo
sendo nosso, porque o hábito é o que protege no dia em que a fonte mudar.
"""

from __future__ import annotations

from collections.abc import Sequence
from html import escape
from typing import Any

from gerador import formato as f
from gerador import graficos as g
from gerador.dados import CONTA, SITE_PRINCIPAL, Projeto

LINKEDIN = "https://www.linkedin.com/in/camila-pereira-raimundo"
CSP = (
    "default-src 'self'; img-src 'self'; style-src 'self'; font-src 'self'; "
    "script-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'"
)


RODAPE = (
    "Dados reais: ONS, Dados Abertos (CC BY); State of Data Brazil, Data Hackers e "
    "Bain &amp; Company (CC BY-NC-SA 4.0). Fontes tipográficas Atkinson Hyperlegible "
    "Next e IBM Plex Mono, licença SIL OFL 1.1."
)


def _cabeca(titulo: str, descricao: str) -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(descricao)}">
<link rel="preload" href="fontes/atkinson-hyperlegible-next-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="estilo.css">
</head>"""


def _projeto(p: Projeto, *, na_vitrine: bool = True) -> str:
    numeros = "".join(
        f'<div class="numero"><dt>{escape(n.valor)}</dt><dd>{escape(n.legenda)}</dd></div>'
        for n in p.numeros
    )
    linhas = "".join(
        f'<tr><th scope="row">{escape(a)}</th><td>{escape(b)}</td></tr>' for a, b in p.tabela
    )
    ferramentas = "".join(f"<li>{escape(x)}</li>" for x in p.ferramentas)
    selo = "selo reais" if p.selo == "Dados reais" else "selo"
    site = (
        f'<a class="botao" href="{escape(p.site)}">Site do {escape(p.codigo)}</a> '
        if na_vitrine
        else ""
    )
    return f"""
<article class="projeto" id="{p.codigo.lower()}" aria-labelledby="titulo-{p.codigo.lower()}">
  <div class="projeto-texto">
    <p class="codigo">{escape(p.codigo)}</p>
    <h3 id="titulo-{p.codigo.lower()}">{escape(p.titulo)}</h3>
    <p class="pergunta">{escape(p.pergunta)}</p>
    <p><span class="{selo}">{escape(p.selo)}</span> <span class="fonte">{escape(p.fonte)}</span></p>
    <dl class="numeros">{numeros}</dl>
    <p class="achado">{escape(p.achado)}</p>
    <ul class="ferramentas" aria-label="Ferramentas">{ferramentas}</ul>
    <p class="acoes">{site}<a class="link" href="{escape(p.link)}">Código do {escape(p.codigo)} no GitHub</a></p>
  </div>
  <figure class="projeto-grafico">
    {p.grafico}
    <details>
      <summary>Ver os números do gráfico</summary>
      <div class="tabela-rolagem"><table><tbody>{linhas}</tbody></table></div>
    </details>
  </figure>
</article>"""


def _trilha(degraus: Sequence[dict[str, Any]]) -> str:
    itens = "".join(
        f'<tr><th scope="row">{escape(c["cargo"])} {escape(c["nivel"])}</th>'
        f"<td>{escape(f.reais(c['valor']))}</td>"
        f"<td>{escape(f.reais(c['ic_baixo']))} a {escape(f.reais(c['ic_alto']))}</td>"
        f"<td>{escape(str(c['respostas']))}</td></tr>"
        for c in degraus
    )
    return f"""
<div class="tabela-rolagem">
  <table class="trilha">
    <caption>Mediana salarial mensal estimada, State of Data 2025/26 (P8)</caption>
    <thead><tr><th scope="col">Degrau</th><th scope="col">Mediana</th><th scope="col">IC 95%</th><th scope="col">Respostas</th></tr></thead>
    <tbody>{itens}</tbody>
  </table>
</div>"""


def montar(projetos: Sequence[Projeto], degraus: Sequence[dict[str, Any]]) -> str:
    bi = "".join(_projeto(p) for p in projetos if p.trilha == "BI")
    ciencia = "".join(_projeto(p) for p in projetos if p.trilha == "Ciência de Dados")
    indice = "".join(
        f'<li><a href="#{p.codigo.lower()}"><span class="codigo">{escape(p.codigo)}</span> {escape(p.titulo)}</a></li>'
        for p in projetos
    )
    cabeca = _cabeca(
        "Camila Pereira Raimundo | BI e ciência de dados",
        "Onze projetos de BI e ciência de dados, com os números que cada um mediu.",
    )
    return f"""{cabeca}
<body>
{g.quadricula()}
<a class="pular" href="#conteudo">Pular para os projetos</a>
<header class="topo">
  <div class="faixa">
    <h1>Camila Pereira Raimundo</h1>
    <p class="subtitulo">Dados, do SQL ao modelo. BI agora, ciência de dados a seguir.</p>
    <p class="apresentacao">Onze projetos com dado simulado ou público, cada um com teste, guia de estudo e os números que ele mediu de verdade. Os gráficos abaixo são gerados dos resultados de cada projeto, sem número digitado à mão.</p>
    <p class="acoes"><a class="botao" href="{CONTA}">Ver os projetos no GitHub</a> <a class="link" href="{LINKEDIN}">LinkedIn</a></p>
  </div>
</header>
<main id="conteudo">
  <nav class="faixa indice" aria-label="Índice dos projetos">
    <h2>Índice</h2>
    <ol>{indice}<li><a href="#carreira"><span class="codigo">→</span> Carreira</a></li></ol>
  </nav>
  <section class="faixa" aria-labelledby="trilha-bi">
    <h2 id="trilha-bi">Trilha de BI</h2>
    {bi}
  </section>
  <section class="faixa" aria-labelledby="trilha-ciencia">
    <h2 id="trilha-ciencia">Trilha de ciência de dados</h2>
    {ciencia}
  </section>
  <section class="faixa carreira" id="carreira" aria-labelledby="titulo-carreira">
    <h2 id="titulo-carreira">Carreira</h2>
    <ol class="passos">
      <li><strong>Hoje:</strong> programadora, com suporte em SQL e automação (RPA).</li>
      <li><strong>Próximo passo:</strong> analista de BI, com modelagem, DAX e warehouse.</li>
      <li><strong>Depois:</strong> cientista de dados, com experimento, modelo em produção e série temporal.</li>
    </ol>
    <p>O plano tem número. Pela pesquisa State of Data, que o P8 analisa, este é o caminho em salário:</p>
    {_trilha(degraus)}
  </section>
</main>
<footer class="faixa rodape">
  <p>{RODAPE}</p>
</footer>
</body>
</html>
"""


def montar_projeto(p: Projeto) -> str:
    """Site próprio de um projeto: o mesmo bloco da vitrine, com cabeçalho seu."""
    cabeca = _cabeca(
        f"{p.codigo}. {p.titulo} | Camila Pereira Raimundo",
        f"{p.titulo}: {p.pergunta}",
    )
    trilha = "BI" if p.trilha == "BI" else "ciência de dados"
    return f"""{cabeca}
<body>
{g.quadricula()}
<a class="pular" href="#conteudo">Pular para o projeto</a>
<header class="topo">
  <div class="faixa">
    <p class="subtitulo">Portfólio de BI e ciência de dados, trilha de {escape(trilha)}</p>
    <h1>{escape(p.codigo)}. {escape(p.titulo)}</h1>
    <p class="apresentacao">Projeto de Camila Pereira Raimundo. O gráfico e os números abaixo são gerados do resultado que o próprio projeto gravou ao rodar, sem número digitado à mão.</p>
    <p class="acoes"><a class="botao" href="{escape(p.link)}">Ver o código no GitHub</a> <a class="link" href="{SITE_PRINCIPAL}">Todos os projetos</a> <a class="link" href="{LINKEDIN}">LinkedIn</a></p>
  </div>
</header>
<main id="conteudo">
  <section class="faixa" aria-label="Projeto">
    {_projeto(p, na_vitrine=False)}
  </section>
</main>
<footer class="faixa rodape">
  <p>{RODAPE}</p>
</footer>
</body>
</html>
"""
