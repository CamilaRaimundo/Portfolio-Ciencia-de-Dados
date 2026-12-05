"""Constrói o site: `uv run python -m gerador` dentro de `site/`.

Grava `publico/index.html` e `publico/estilo.css` (tokens mais componentes),
que são a vitrine, e a página de cada projeto em `projetos/<pasta>/index.html`.
O site próprio de cada projeto é essa página com o mesmo CSS e as mesmas
fontes, montado no repositório dele por `scripts/exportar_site_do_projeto.py`.

O CI roda de novo e falha se o resultado for diferente do que está versionado,
então número de projeto e site nunca ficam fora de sincronia.
"""

from __future__ import annotations

from pathlib import Path

from gerador.dados import projetos, trilha_de_carreira
from gerador.pagina import montar, montar_projeto

SITE = Path(__file__).resolve().parents[1]


def construir(destino: Path = SITE / "publico", paginas: Path | None = None) -> Path:
    """Grava a vitrine em `destino` e a página de cada projeto em `paginas`.

    `paginas` é `projetos/` ao lado de `destino` quando não informado, e não
    dentro dele: a página de cada projeto vai para o site do projeto, não
    para a vitrine.
    """
    paginas = paginas or destino.parent / "projetos"
    destino.mkdir(parents=True, exist_ok=True)
    estilos = SITE / "src" / "styles"
    tokens = (estilos / "tokens.css").read_text(encoding="utf-8")
    # O bloco @theme é só para o exportador de tokens; o navegador não precisa dele.
    tokens = tokens.split("@theme inline", 1)[0].rstrip() + "\n"
    componentes = (estilos / "site.css").read_text(encoding="utf-8")
    (destino / "estilo.css").write_text(tokens + "\n" + componentes, encoding="utf-8", newline="\n")
    lista = projetos()
    pagina = destino / "index.html"
    pagina.write_text(montar(lista, trilha_de_carreira()), encoding="utf-8", newline="\n")
    for projeto in lista:
        pasta = paginas / projeto.pasta
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / "index.html").write_text(montar_projeto(projeto), encoding="utf-8", newline="\n")
    return pagina


if __name__ == "__main__":
    print(construir())
