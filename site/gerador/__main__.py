"""Constrói o site: `uv run python -m gerador` dentro de `site/`.

Grava a vitrine dos projetos de dados em `publico/dados/` e, em `projetos/<pasta>/`, a página de cada
projeto. O site próprio de cada projeto é essa página com o mesmo CSS, as
mesmas fontes e o mesmo ícone, montado no repositório dele por
`scripts/exportar_site_do_projeto.py`.

A página inicial (`publico/index.html`, `camila.css`, `inicio.css`, `inicio.js` e
`pecas.js`) é escrita à mão e o gerador não mexe nela.

O CI roda de novo e falha se o resultado for diferente do que está versionado,
então número de projeto e site nunca ficam fora de sincronia. As imagens de
compartilhamento (`og.png`) não levam número e são refeitas à parte, por
`scripts/gerar_imagens.py`.
"""

from __future__ import annotations

from pathlib import Path

from gerador.dados import SITE_DADOS, SITE_PRINCIPAL, projetos, trilha_de_carreira
from gerador.pagina import mapa_do_site, montar, montar_404, montar_projeto, robos

SITE = Path(__file__).resolve().parents[1]


def _gravar(caminho: Path, texto: str) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(texto, encoding="utf-8", newline="\n")


def _apoio(pasta: Path, endereco: str, *outras: str) -> None:
    _gravar(pasta / "404.html", montar_404(endereco))
    _gravar(pasta / "robots.txt", robos(endereco))
    _gravar(pasta / "sitemap.xml", mapa_do_site(endereco, *outras))


def construir(destino: Path = SITE / "publico", paginas: Path | None = None) -> Path:
    """Grava a vitrine em `destino/dados` e a página de cada projeto em `paginas`.

    `paginas` é `projetos/` ao lado de `destino` quando não informado, e não
    dentro dele: a página de cada projeto vai para o site do projeto, não
    para a vitrine.
    """
    paginas = paginas or destino.parent / "projetos"
    estilos = SITE / "src" / "styles"
    tokens = (estilos / "tokens.css").read_text(encoding="utf-8")
    # O bloco @theme é só para o exportador de tokens; o navegador não precisa dele.
    tokens = tokens.split("@theme inline", 1)[0].rstrip() + "\n"
    componentes = (estilos / "site.css").read_text(encoding="utf-8")
    _gravar(destino / "estilo.css", tokens + "\n" + componentes)

    lista = projetos()
    vitrine = destino / "dados" / "index.html"
    _gravar(vitrine, montar(lista, trilha_de_carreira()))
    _apoio(destino, SITE_PRINCIPAL, SITE_DADOS)
    for i, projeto in enumerate(lista):
        anterior, proximo = lista[i - 1], lista[(i + 1) % len(lista)]
        pasta = paginas / projeto.pasta
        _gravar(pasta / "index.html", montar_projeto(projeto, anterior, proximo))
        _apoio(pasta, projeto.site)
    return vitrine


if __name__ == "__main__":
    print(construir())
