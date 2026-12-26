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
from gerador.conteudo import CONTEUDO
from gerador.dados import ANALISE, CIENCIA, CONTA, SITE_DADOS, SITE_PRINCIPAL, Projeto

LINKEDIN = "https://www.linkedin.com/in/camila-pereira-raimundo"
CSP = (
    "default-src 'self'; img-src 'self'; style-src 'self'; font-src 'self'; "
    "script-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'"
)


FONTES = "Fontes tipográficas Atkinson Hyperlegible Next e IBM Plex Mono, licença SIL OFL 1.1."
RODAPE_VITRINE = (
    "Dados reais: ONS, Dados Abertos, CC BY; State of Data Brazil, Data Hackers e "
    "Bain & Company, CC BY-NC-SA 4.0."
)


def _cabeca(titulo: str, descricao: str, endereco: str) -> str:
    """Cabeçalho com ícone e cartão de compartilhamento (WhatsApp, LinkedIn)."""
    t, d, u = escape(titulo), escape(descricao), escape(endereco)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<meta name="color-scheme" content="light dark">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="author" content="Camila Pereira Raimundo">
<link rel="canonical" href="{u}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Camila Pereira Raimundo">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{u}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fontes/atkinson-hyperlegible-next-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/estilo.css">
</head>"""


def _rodape(creditos: str) -> str:
    linha = f"<p>{escape(creditos)}</p>" if creditos else ""
    return f"""<footer class="rodape">
  <div class="faixa">
    <p class="contato"><a href="{LINKEDIN}">LinkedIn</a> <a href="{CONTA}">GitHub</a></p>
    {linha}
    <p>{FONTES}</p>
  </div>
</footer>
</body>
</html>
"""


def _selo(p: Projeto) -> str:
    classe = "selo reais" if p.selo == "Dados reais" else "selo"
    return (
        f'<p class="origem"><span class="{classe}">{escape(p.selo)}</span> '
        f'<span class="fonte">{escape(p.fonte)}</span></p>'
    )


def _numeros(p: Projeto) -> str:
    itens = "".join(
        f'<div class="numero"><dt>{escape(n.valor)}</dt><dd>{escape(n.legenda)}</dd></div>'
        for n in p.numeros
    )
    return f'<dl class="numeros">{itens}</dl>'


def _figura(p: Projeto) -> str:
    linhas = "".join(
        f'<tr><th scope="row">{escape(a)}</th><td>{escape(b)}</td></tr>' for a, b in p.tabela
    )
    return f"""<figure class="projeto-grafico">
    {p.grafico}
    <details>
      <summary>Ver os números do gráfico</summary>
      <div class="tabela-rolagem"><table><tbody>{linhas}</tbody></table></div>
    </details>
  </figure>"""


def _ferramentas(p: Projeto) -> str:
    itens = "".join(f"<li>{escape(x)}</li>" for x in p.ferramentas)
    return f'<ul class="ferramentas" aria-label="Ferramentas">{itens}</ul>'


def _entrada(p: Projeto) -> str:
    """Um projeto na vitrine: pergunta, números e gráfico, com link para o site dele."""
    ancora = p.pasta.lower()
    return f"""
<article class="projeto" id="{ancora}" aria-labelledby="titulo-{ancora}">
  <div class="projeto-texto">
    <div class="projeto-titulo">
      <h3 id="titulo-{ancora}">{escape(p.titulo)}</h3>
      <p class="pergunta">{escape(p.pergunta)}</p>
    </div>
    {_selo(p)}
    {_numeros(p)}
    <p class="achado">{escape(p.achado)}</p>
    {_ferramentas(p)}
    <p class="acoes"><a class="botao" href="{escape(p.site)}">Ver o projeto</a> <a class="link" href="{escape(p.link)}">Código no GitHub</a></p>
  </div>
  {_figura(p)}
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
    <caption>Mediana salarial mensal estimada, State of Data 2025/26 (projeto Mercado de Dados no Brasil)</caption>
    <thead><tr><th scope="col">Degrau</th><th scope="col">Mediana</th><th scope="col">IC 95%</th><th scope="col">Respostas</th></tr></thead>
    <tbody>{itens}</tbody>
  </table>
</div>"""


def _indice(titulo: str, projetos: Sequence[Projeto]) -> str:
    itens = "".join(
        f'<li><a href="#{p.pasta.lower()}">{escape(p.titulo)}</a></li>' for p in projetos
    )
    return f"<div><h2>{escape(titulo)}</h2><ol>{itens}</ol></div>"


def montar(projetos: Sequence[Projeto], degraus: Sequence[dict[str, Any]]) -> str:
    ciencia = [p for p in projetos if p.trilha == CIENCIA]
    analise = [p for p in projetos if p.trilha == ANALISE]
    cabeca = _cabeca(
        "Camila Pereira Raimundo | Cientista de Dados",
        "Onze projetos de dados, do SQL ao modelo em produção, com os números que cada um mediu.",
        SITE_DADOS,
    )
    return f"""{cabeca}
<body>
{g.quadricula()}
<a class="pular" href="#conteudo">Pular para os projetos</a>
<header class="topo">
  <div class="faixa">
    <h1>Camila Pereira Raimundo</h1>
    <p class="subtitulo">Cientista de Dados. Do SQL ao modelo em produção.</p>
    <p class="apresentacao">Onze projetos, cada um com uma pergunta de negócio, código testado e os números que ele mediu. Os gráficos são gerados do resultado de cada projeto.</p>
    <p class="acoes"><a class="botao" href="{CONTA}">Ver os projetos no GitHub</a> <a class="link" href="{LINKEDIN}">LinkedIn</a></p>
  </div>
</header>
<main id="conteudo">
  <nav class="faixa indice" aria-label="Índice dos projetos">
    {_indice("Ciência de dados", ciencia)}
    {_indice("Análise e engenharia de dados", analise)}
  </nav>
  <section class="faixa" aria-labelledby="trilha-ciencia">
    <h2 id="trilha-ciencia">Ciência de dados</h2>
    {"".join(_entrada(p) for p in ciencia)}
  </section>
  <section class="faixa" aria-labelledby="trilha-analise">
    <h2 id="trilha-analise">Análise e engenharia de dados</h2>
    {"".join(_entrada(p) for p in analise)}
  </section>
  <section class="faixa secao" aria-labelledby="titulo-salarios">
    <h2 id="titulo-salarios">Quanto se ganha na área</h2>
    <p>Mediana por cargo e nível, calculada no projeto Mercado de Dados no Brasil.</p>
    {_trilha(degraus)}
  </section>
</main>
{_rodape(RODAPE_VITRINE)}"""


def montar_projeto(p: Projeto, anterior: Projeto, proximo: Projeto) -> str:
    """Site próprio de um projeto: resultado, como foi feito e onde ele para."""
    conteudo = CONTEUDO[p.pasta]
    metodo = "".join(
        f"<li><h3>{escape(titulo)}</h3><p>{escape(texto)}</p></li>"
        for titulo, texto in conteudo.metodo
    )
    limites = "".join(f"<li>{escape(x)}</li>" for x in conteudo.limites)
    return f"""{_cabeca(f"{p.titulo} | Camila Pereira Raimundo", p.pergunta, p.site)}
<body>
{g.quadricula()}
<a class="pular" href="#conteudo">Pular para o resultado</a>
<header class="topo">
  <div class="faixa">
    <p class="subtitulo"><a href="{SITE_PRINCIPAL}">Camila Pereira Raimundo, Cientista de Dados</a></p>
    <h1>{escape(p.titulo)}</h1>
    <p class="pergunta">{escape(p.pergunta)}</p>
    {_selo(p)}
    <p class="acoes"><a class="botao" href="{escape(p.link)}">Ver o código no GitHub</a> <a class="link" href="{SITE_DADOS}">Todos os projetos</a></p>
  </div>
</header>
<main id="conteudo">
  <section class="faixa resultado" aria-labelledby="titulo-resultado">
    <div class="projeto-texto">
      <h2 id="titulo-resultado">Resultado</h2>
      {_numeros(p)}
      <p class="achado">{escape(p.achado)}</p>
    </div>
    {_figura(p)}
  </section>
  <section class="faixa secao" aria-labelledby="titulo-metodo">
    <h2 id="titulo-metodo">Como foi feito</h2>
    <ol class="metodo">{metodo}</ol>
    {_ferramentas(p)}
  </section>
  <section class="faixa secao" aria-labelledby="titulo-limites">
    <h2 id="titulo-limites">Até onde vale</h2>
    <ul class="limites">{limites}</ul>
  </section>
  <nav class="faixa vizinhos" aria-label="Outros projetos">
    <a href="{escape(anterior.site)}"><span>Anterior</span> {escape(anterior.titulo)}</a>
    <a href="{escape(proximo.site)}"><span>Próximo</span> {escape(proximo.titulo)}</a>
  </nav>
</main>
{_rodape(conteudo.creditos)}"""


def montar_404(endereco: str) -> str:
    cabeca = _cabeca(
        "Página não encontrada | Camila Pereira Raimundo", "Este endereço não existe.", endereco
    )
    return f"""{cabeca}
<body>
<main class="faixa secao">
  <h1>Página não encontrada</h1>
  <p>Este endereço não existe ou mudou de lugar.</p>
  <p class="acoes"><a class="botao" href="{SITE_DADOS}">Ver todos os projetos</a></p>
</main>
{_rodape("")}"""


def robos(endereco: str) -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {endereco}/sitemap.xml\n"


def mapa_do_site(endereco: str, *outras: str) -> str:
    enderecos = [f"{endereco}/", *outras]
    linhas = "".join(f"  <url><loc>{escape(e)}</loc></url>\n" for e in enderecos)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{linhas}"
        "</urlset>\n"
    )
