"""Constrói o site: `uv run python -m gerador` dentro de `site/`.

Grava `publico/index.html` e `publico/estilo.css` (tokens mais componentes).
O CI roda de novo e falha se o resultado for diferente do que está versionado,
então número de projeto e site nunca ficam fora de sincronia.
"""

from __future__ import annotations

from pathlib import Path

from gerador.dados import projetos, trilha_de_carreira
from gerador.pagina import montar

SITE = Path(__file__).resolve().parents[1]


def construir(destino: Path = SITE / "publico") -> Path:
    destino.mkdir(parents=True, exist_ok=True)
    estilos = SITE / "src" / "styles"
    tokens = (estilos / "tokens.css").read_text(encoding="utf-8")
    # O bloco @theme é só para o exportador de tokens; o navegador não precisa dele.
    tokens = tokens.split("@theme inline", 1)[0].rstrip() + "\n"
    componentes = (estilos / "site.css").read_text(encoding="utf-8")
    (destino / "estilo.css").write_text(tokens + "\n" + componentes, encoding="utf-8", newline="\n")
    pagina = destino / "index.html"
    pagina.write_text(montar(projetos(), trilha_de_carreira()), encoding="utf-8", newline="\n")
    return pagina


if __name__ == "__main__":
    print(construir())
