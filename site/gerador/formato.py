"""Números no jeito brasileiro: ponto no milhar, vírgula no decimal."""

from __future__ import annotations


def inteiro(valor: float) -> str:
    return f"{round(valor):,}".replace(",", ".")


def decimal(valor: float, casas: int = 3) -> str:
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "§").replace(".", ",").replace("§", ".")


def percentual(fracao: float, casas: int = 1) -> str:
    return f"{decimal(fracao * 100, casas)}%"


def reais(valor: float) -> str:
    return f"R$ {inteiro(valor)}"


def pontos(fracao: float, casas: int = 2) -> str:
    """Diferença de proporção em pontos percentuais, com sinal."""
    sinal = "+" if fracao >= 0 else "−"
    return f"{sinal}{decimal(abs(fracao) * 100, casas)} pp"
