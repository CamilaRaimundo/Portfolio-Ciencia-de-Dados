"""Monta o site próprio de um projeto dentro do repositório dele.

Uso, dentro de `site/`, depois de `uv run python -m gerador`:

    uv run python scripts/exportar_site_do_projeto.py p3-sql-analitico-ecommerce ../../p3-sql-analitico-ecommerce

Grava em `<repositório>/site/`:

- `publico/index.html`, a página do projeto que o gerador montou;
- `publico/estilo.css` e `publico/fontes/`, os mesmos da vitrine;
- `vercel.json`, com os mesmos cabeçalhos de segurança da vitrine;
- `README.md`, dizendo de onde a página vem.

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
[portfolio-dados/site](https://github.com/CamilaRaimundo/portfolio-dados/tree/main/site),
a partir do `resultados/resultados.json` que este projeto grava: nenhum número
é digitado. Sem script, com CSP fechada e os cabeçalhos de segurança do
`vercel.json`.
"""


def exportar(pasta: str, repositorio: Path) -> Path:
    pagina = SITE / "projetos" / pasta / "index.html"
    if not pagina.exists():
        raise FileNotFoundError(f"{pagina} não existe: rode `uv run python -m gerador` antes")
    destino = repositorio / "site"
    publico = destino / "publico"
    if publico.exists():
        shutil.rmtree(publico)
    (publico / "fontes").mkdir(parents=True)
    shutil.copyfile(pagina, publico / "index.html")
    shutil.copyfile(SITE / "publico" / "estilo.css", publico / "estilo.css")
    for fonte in (SITE / "publico" / "fontes").iterdir():
        shutil.copyfile(fonte, publico / "fontes" / fonte.name)
    shutil.copyfile(SITE / "vercel.json", destino / "vercel.json")
    codigo = pasta.split("-", 1)[0]
    endereco = f"https://camila-raimundo-{codigo}.vercel.app"
    (destino / "README.md").write_text(
        LEIA_ME.format(endereco=endereco), encoding="utf-8", newline="\n"
    )
    return destino


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    print(exportar(sys.argv[1], Path(sys.argv[2]).resolve()))
