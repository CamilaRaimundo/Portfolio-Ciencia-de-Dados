"""Copia para `site/dados` os resultados que cada projeto publicou na `main`.

Uso, dentro de `site/`:

    uv run python scripts/sincronizar_resultados.py            # baixa e grava
    uv run python scripts/sincronizar_resultados.py --conferir # só diz o que mudou

Cada projeto mora no seu repositório e grava os próprios números. O site não
tem número digitado à mão: ele lê esta cópia. Depois de sincronizar, rode
`uv run python -m gerador` para o site acompanhar.

Só baixa do GitHub da conta do portfólio, por https, com limite de tamanho e
uma lista fechada de arquivos.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

CONTA = "CamilaRaimundo"
DADOS = Path(__file__).resolve().parents[1] / "dados"
LIMITE_DE_BYTES = 2 * 1024 * 1024
TEMPO_LIMITE = 20

RESULTADOS = [
    "p1-mis-recuperacao-credito",
    "p4-analytics-engineering-dbt",
    "p5-propensao-pagamento",
    "p6-teste-ab-mensagens",
    "p7-previsao-energia-solar",
    "p8-mercado-de-dados",
    "p9-orquestracao-dagster",
    "p10-assistente-dados-rag",
    "p11-robo-conciliacao",
]
OUTROS = [
    ("p2-relatorio-gerencial-excel", "docs/valores_esperados.csv"),
    ("p3-sql-analitico-ecommerce", "docs/otimizacao.md"),
]
PASTA_DE_CONSULTAS = ("p3-sql-analitico-ecommerce", "sql/consultas")


def _baixar(url: str) -> bytes:
    if not url.startswith(("https://raw.githubusercontent.com/", "https://api.github.com/")):
        raise ValueError(f"origem fora da lista: {url}")
    pedido = urllib.request.Request(url, headers={"User-Agent": "portfolio-dados-site"})
    with urllib.request.urlopen(pedido, timeout=TEMPO_LIMITE) as resposta:  # nosec B310
        conteudo: bytes = resposta.read(LIMITE_DE_BYTES + 1)
    if len(conteudo) > LIMITE_DE_BYTES:
        raise ValueError(f"arquivo grande demais: {url}")
    return conteudo


def _bruto(repositorio: str, caminho: str) -> str:
    return f"https://raw.githubusercontent.com/{CONTA}/{repositorio}/main/{caminho}"


def arquivos() -> list[tuple[str, str]]:
    """Pares (repositório, caminho) que o site lê."""
    lista = [(r, "resultados/resultados.json") for r in RESULTADOS] + OUTROS
    repositorio, pasta = PASTA_DE_CONSULTAS
    url = f"https://api.github.com/repos/{CONTA}/{repositorio}/contents/{pasta}?ref=main"
    itens = json.loads(_baixar(url))
    lista += [
        (repositorio, f"{pasta}/{item['name']}")
        for item in itens
        if item["type"] == "file" and item["name"].endswith(".sql")
    ]
    return lista


def main() -> int:
    argumentos = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    argumentos.add_argument("--conferir", action="store_true", help="não grava, só compara")
    opcoes = argumentos.parse_args()

    mudaram: list[str] = []
    for repositorio, caminho in arquivos():
        novo = _baixar(_bruto(repositorio, caminho))
        destino = DADOS / repositorio / caminho
        atual = destino.read_bytes() if destino.exists() else None
        if atual != novo:
            mudaram.append(f"{repositorio}/{caminho}")
            if not opcoes.conferir:
                destino.parent.mkdir(parents=True, exist_ok=True)
                destino.write_bytes(novo)

    for nome in mudaram:
        print(("difere: " if opcoes.conferir else "atualizado: ") + nome)
    if not mudaram:
        print("site/dados igual à main de cada projeto")
    return 1 if opcoes.conferir and mudaram else 0


if __name__ == "__main__":
    sys.exit(main())
