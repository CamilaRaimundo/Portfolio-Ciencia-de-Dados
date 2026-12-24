"""Monta o site próprio de um projeto dentro do repositório dele.

Uso, dentro de `site/`, depois de `uv run python -m gerador`:

    uv run python scripts/exportar_site_do_projeto.py SQL-Analitico-Ecommerce ../../SQL-Analitico-Ecommerce

Grava em `<repositório>/site/`:

- `publico/`, com a página do projeto, a de erro 404, o `robots.txt`, o
  `sitemap.xml` e a imagem de compartilhamento que o gerador montou;
- o CSS, as fontes e os ícones, os mesmos da vitrine;
- `vercel.json`, com os mesmos cabeçalhos de segurança da vitrine;
- `README.md`, dizendo de onde a página vem.

Grava também `<repositório>/docs/resultado.png`, a figura do README do projeto.

A página não é editada no repositório do projeto: ela sai do gerador da
vitrine, que lê os resultados que o projeto publicou.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]

LEIA_ME = """# Site do projeto

Página estática publicada na Vercel em {endereco}, com a `main` como
produção e a `develop` como prévia.

Não edite esta pasta à mão. A página é gerada pelo site do portfólio, em
[portfolio-dados/site](https://github.com/CamilaRaimundo/Portfolio-Ciencia-de-Dados/tree/main/site),
a partir do `resultados/resultados.json` que este projeto grava: nenhum número
é digitado. Sem script, com CSP fechada e os cabeçalhos de segurança do
`vercel.json`.
"""


# O que a vitrine e os projetos têm em comum. A imagem de compartilhamento
# (og.png) é de cada projeto e vem junto com a página dele.
COMUNS = ("estilo.css", "favicon.svg", "favicon.ico", "apple-touch-icon.png")


def exportar(pasta: str, repositorio: Path) -> Path:
    paginas = SITE / "projetos" / pasta
    if not (paginas / "index.html").exists():
        raise FileNotFoundError(f"{paginas} não existe: rode `uv run python -m gerador` antes")
    destino = repositorio / "site"
    publico = destino / "publico"
    if publico.exists():
        shutil.rmtree(publico)
    shutil.copytree(paginas, publico)
    shutil.copytree(SITE / "publico" / "fontes", publico / "fontes")
    for nome in COMUNS:
        shutil.copyfile(SITE / "publico" / nome, publico / nome)
    shutil.copyfile(SITE / "vercel.json", destino / "vercel.json")
    endereco = f"https://{pasta.lower()}.vercel.app"
    (destino / "README.md").write_text(
        LEIA_ME.format(endereco=endereco), encoding="utf-8", newline="\n"
    )
    documentos = repositorio / "docs"
    documentos.mkdir(exist_ok=True)
    shutil.copyfile(SITE / "figuras" / f"{pasta}.png", documentos / "resultado.png")
    return destino


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(exportar(sys.argv[1], Path(sys.argv[2]).resolve()))
