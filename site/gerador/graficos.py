"""Gráficos em SVG desenhados sobre a quadrícula do papel milimetrado.

Regras que todo gráfico daqui cumpre:

* uma escala só por gráfico, e barra sempre com base zero;
* toda cor vem de classe ligada a token (nenhum hex, nenhum `style`), para
  valer nos dois temas e passar na CSP sem `unsafe-inline`;
* `role="img"` com `<title>` e `<desc>`, e a página põe a tabela com os
  mesmos números logo abaixo, para quem não enxerga o gráfico;
* a série do achado usa a tinta (`destaque`); a de comparação, o grafite.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from html import escape

LARGURA = 560
MARGEM = 16


def quadricula() -> str:
    """Definições compartilhadas: a quadrícula de 1 e 5 mm, desenhada uma vez por página."""
    return (
        '<svg class="definicoes" aria-hidden="true" focusable="false" width="0" height="0">'
        "<defs>"
        '<pattern id="mm-fino" width="4" height="4" patternUnits="userSpaceOnUse">'
        '<path class="grade-fina" d="M4 0H0V4"/></pattern>'
        '<pattern id="mm" width="20" height="20" patternUnits="userSpaceOnUse">'
        '<rect class="papel" width="20" height="20"/>'
        '<rect width="20" height="20" fill="url(#mm-fino)"/>'
        '<path class="grade-grossa" d="M20 0H0V20"/></pattern>'
        "</defs></svg>"
    )


def _moldura(altura: int, titulo: str, descricao: str, conteudo: str) -> str:
    return (
        f'<svg class="grafico" viewBox="0 0 {LARGURA} {altura}" role="img" '
        f'aria-label="{escape(titulo)}">'
        f"<title>{escape(titulo)}</title><desc>{escape(descricao)}</desc>"
        f'<rect class="folha" x="0" y="0" width="{LARGURA}" height="{altura}" fill="url(#mm)"/>'
        f"{conteudo}</svg>"
    )


def _texto(x: float, y: float, conteudo: str, classe: str, ancora: str = "start") -> str:
    return (
        f'<text class="{classe}" x="{x:.1f}" y="{y:.1f}" text-anchor="{ancora}">'
        f"{escape(conteudo)}</text>"
    )


@dataclass(frozen=True)
class Barra:
    rotulo: str
    valor: float
    texto: str
    destaque: bool = False


def barras(itens: Sequence[Barra], titulo: str, descricao: str, anotacao: str = "") -> str:
    """Barras horizontais, base zero, uma escala para todas, rótulo acima de cada barra."""
    if not itens:
        raise ValueError("gráfico sem barras")
    if any(b.valor < 0 for b in itens):
        raise ValueError("barra com base zero não aceita valor negativo")
    maximo = max(b.valor for b in itens) or 1.0
    esquerda, linha, topo = MARGEM, 52, 12
    area = LARGURA - esquerda - MARGEM - 120
    altura = topo + linha * len(itens) + (36 if anotacao else 8)
    partes = []
    for i, barra in enumerate(itens):
        y = topo + i * linha
        largura = max(area * barra.valor / maximo, 1.0)
        classe = "barra destaque" if barra.destaque else "barra"
        partes.append(_texto(esquerda, y + 18, barra.rotulo, "rotulo"))
        partes.append(
            f'<rect class="{classe}" x="{esquerda}" y="{y + 26}" width="{largura:.1f}" height="16"/>'
        )
        partes.append(_texto(esquerda + largura + 8, y + 40, barra.texto, "valor"))
    if anotacao:
        partes.append(_texto(esquerda, altura - 10, anotacao, "anotacao"))
    return _moldura(altura, titulo, descricao, "".join(partes))


@dataclass(frozen=True)
class Serie:
    nome: str
    valores: Sequence[float]
    destaque: bool = False


def linhas(
    series: Sequence[Serie],
    rotulos_x: Sequence[str],
    titulo: str,
    descricao: str,
    formatar: Callable[[float], str],
    anotacao: str = "",
) -> str:
    """Linhas no tempo, base zero, com a legenda escrita na ponta de cada série."""
    if not series or any(len(s.valores) != len(rotulos_x) for s in series):
        raise ValueError("cada série precisa de um valor por rótulo")
    if len(rotulos_x) < 2:
        raise ValueError("linha precisa de pelo menos dois pontos")
    altura, esquerda, topo, base = 260, 120, 24, 208
    direita = LARGURA - 112
    maximo = max(max(s.valores) for s in series) or 1.0

    def x(i: int) -> float:
        return esquerda + (direita - esquerda) * i / (len(rotulos_x) - 1)

    def y(v: float) -> float:
        return base - (base - topo) * v / maximo

    partes = [
        f'<line class="eixo" x1="{esquerda}" y1="{base}" x2="{direita}" y2="{base}"/>',
        _texto(esquerda - 6, topo + 4, formatar(maximo), "rotulo", "end"),
        _texto(esquerda - 6, base + 4, formatar(0), "rotulo", "end"),
        _texto(esquerda, base + 24, rotulos_x[0], "rotulo"),
        _texto(direita, base + 24, rotulos_x[-1], "rotulo", "end"),
    ]
    for serie in series:
        pontos = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(serie.valores))
        classe = "linha destaque" if serie.destaque else "linha"
        partes.append(f'<polyline class="{classe}" points="{pontos}"/>')
        ultimo = len(serie.valores) - 1
        partes.append(_texto(x(ultimo) + 8, y(serie.valores[ultimo]) + 4, serie.nome, "legenda"))
    if anotacao:
        partes.append(_texto(MARGEM, altura - 6, anotacao, "anotacao"))
    return _moldura(altura, titulo, descricao, "".join(partes))


@dataclass(frozen=True)
class Ponto:
    rotulo: str
    valor: float
    texto: str
    baixo: float | None = None
    alto: float | None = None
    destaque: bool = False


def pontos(
    itens: Sequence[Ponto],
    minimo: float,
    maximo: float,
    titulo: str,
    descricao: str,
    referencia: tuple[float, str] | None = None,
    anotacao: str = "",
) -> str:
    """Pontos com intervalo opcional num eixo com início e fim declarados.

    Para AUC o eixo começa em 0,5, que é o acaso, e a linha de referência diz
    isso. Para diferença de efeito, a referência é o zero.
    """
    if not itens or maximo <= minimo:
        raise ValueError("eixo inválido ou sem pontos")
    esquerda, direita, linha, topo = MARGEM + 8, LARGURA - MARGEM - 8, 64, 12
    altura = topo + linha * len(itens) + (40 if anotacao else 12)

    def x(v: float) -> float:
        return esquerda + (direita - esquerda) * (v - minimo) / (maximo - minimo)

    partes = []
    if referencia is not None:
        valor, texto = referencia
        # A referência aparece só na faixa dos pontos: inteira, ela cortava o
        # rótulo escrito acima de cada linha.
        partes += [
            f'<line class="referencia" x1="{x(valor):.1f}" y1="{topo + i * linha + 26}" '
            f'x2="{x(valor):.1f}" y2="{topo + i * linha + 54}"/>'
            for i in range(len(itens))
        ]
        # A legenda fica ao lado do último traço, longe do rótulo de cima.
        ultima = topo + (len(itens) - 1) * linha
        partes.append(_texto(x(valor) + 8, ultima + 46, texto, "rotulo"))
    for i, ponto in enumerate(itens):
        y = topo + i * linha
        classe = "ponto destaque" if ponto.destaque else "ponto"
        partes.append(_texto(MARGEM, y + 14, f"{ponto.rotulo}: {ponto.texto}", "rotulo"))
        centro = y + 40
        if ponto.baixo is not None and ponto.alto is not None:
            partes.append(
                f'<line class="{classe.replace("ponto", "intervalo")}" x1="{x(ponto.baixo):.1f}" '
                f'y1="{centro}" x2="{x(ponto.alto):.1f}" y2="{centro}"/>'
            )
        partes.append(f'<circle class="{classe}" cx="{x(ponto.valor):.1f}" cy="{centro}" r="7"/>')
    if anotacao:
        partes.append(_texto(MARGEM, altura - 10, anotacao, "anotacao"))
    return _moldura(altura, titulo, descricao, "".join(partes))


def colunas(
    itens: Sequence[Barra],
    titulo: str,
    descricao: str,
    formatar: Callable[[float], str],
    anotacao: str = "",
) -> str:
    """Colunas no tempo, base zero. O rótulo aparece no primeiro e no último."""
    if len(itens) < 2:
        raise ValueError("colunas precisam de pelo menos dois itens")
    if any(b.valor < 0 for b in itens):
        raise ValueError("coluna com base zero não aceita valor negativo")
    altura, esquerda, topo, base = 244, 72, 24, 192
    direita = LARGURA - MARGEM
    maximo = max(b.valor for b in itens) or 1.0
    passo = (direita - esquerda) / len(itens)
    partes = [
        f'<line class="eixo" x1="{esquerda}" y1="{base}" x2="{direita}" y2="{base}"/>',
        _texto(esquerda - 6, topo + 4, formatar(maximo), "rotulo", "end"),
        _texto(esquerda - 6, base + 4, formatar(0), "rotulo", "end"),
        _texto(esquerda, base + 24, itens[0].rotulo, "rotulo"),
        _texto(direita, base + 24, itens[-1].rotulo, "rotulo", "end"),
    ]
    for i, item in enumerate(itens):
        h = (base - topo) * item.valor / maximo
        classe = "barra destaque" if item.destaque else "barra"
        partes.append(
            f'<rect class="{classe}" x="{esquerda + i * passo + 2:.1f}" y="{base - h:.1f}" '
            f'width="{max(passo - 4, 1):.1f}" height="{h:.1f}"/>'
        )
    if anotacao:
        partes.append(_texto(MARGEM, altura - 4, anotacao, "anotacao"))
    return _moldura(altura, titulo, descricao, "".join(partes))
