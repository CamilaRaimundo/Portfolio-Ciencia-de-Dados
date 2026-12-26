"""Desenha os ícones e a imagem de compartilhamento de cada site.

Uso, dentro de `site/`, com o Chrome ou o Edge instalado:

    uv run --with pillow python scripts/gerar_imagens.py

Grava `publico/favicon.ico`, `publico/apple-touch-icon.png`, `publico/dados/og.png`,
`projetos/<pasta>/og.png` e `figuras/<pasta>.png`, o gráfico que abre o README
de cada projeto. A imagem de compartilhamento leva só o título e a pergunta do projeto,
nunca um número: número muda quando o projeto roda de novo, e uma imagem velha
circulando no LinkedIn não tem como ser corrigida.

Roda à parte porque depende de navegador. O resultado fica versionado, e o
teste confere que todo site tem a sua imagem no tamanho certo.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

from PIL import Image, ImageChops

SITE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SITE))

from gerador import graficos as g  # noqa: E402
from gerador.dados import Projeto, projetos  # noqa: E402

NAVEGADORES = (
    os.environ.get("NAVEGADOR", ""),
    "google-chrome",
    "chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
)
ESTILO_DO_CARTAO = """
body { width: 1200px; height: 630px; overflow: hidden; color-scheme: light; background: var(--bg); }
.cartao { box-sizing: border-box; height: 630px; padding: 80px 88px; display: grid;
  grid-template-rows: auto 1fr auto; border-bottom: 16px solid var(--primary); }
.cartao img { width: 72px; height: 72px; }
.cartao div { align-self: center; display: grid; gap: 28px; }
.cartao h1 { font-size: 76px; }
.cartao p { font-size: 36px; line-height: 1.35; max-width: 26em; color: var(--text-muted); }
.cartao footer { font-family: var(--font-mono); font-size: 28px; color: var(--primary-text); }
"""

ESTILO_DA_FIGURA = """
body { width: 1200px; color-scheme: light; background: var(--bg); }
.figura { padding: 36px 48px 28px; display: grid; gap: 16px; }
.figura h1 { font-size: 34px; }
.figura p { font-size: 22px; color: var(--text-muted); }
.figura svg.grafico { width: 100%; height: auto; }
"""


def _navegador() -> str:
    for candidato in NAVEGADORES:
        if candidato and (achado := shutil.which(candidato)):
            return achado
    raise FileNotFoundError("Chrome ou Edge não encontrado: informe em NAVEGADOR")


def fotografar(navegador: str, html: str, destino: Path, largura: int, altura: int) -> None:
    """Abre o HTML numa pasta com o CSS e as fontes do site e salva a imagem."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as pasta_temporaria:
        pasta = Path(pasta_temporaria)
        shutil.copytree(SITE / "publico" / "fontes", pasta / "fontes")
        shutil.copyfile(SITE / "publico" / "estilo.css", pasta / "estilo.css")
        shutil.copyfile(SITE / "publico" / "favicon.svg", pasta / "favicon.svg")
        (pasta / "cartao.html").write_text(html, encoding="utf-8")
        imagem = pasta / "imagem.png"
        subprocess.run(
            [
                navegador,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--default-background-color=00000000",
                f"--user-data-dir={pasta / 'perfil'}",
                f"--window-size={largura},{altura}",
                f"--screenshot={imagem}",
                (pasta / "cartao.html").as_uri(),
            ],
            check=True,
            capture_output=True,
            timeout=60,
        )
        destino.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(imagem) as aberta:
            cores = aberta.convert("RGBA").quantize(128, method=Image.Quantize.FASTOCTREE)
            cores.save(destino, optimize=True)


def aparar(imagem: Path, folga: int = 28) -> None:
    """Corta a sobra de fundo embaixo: cada gráfico tem a sua altura."""
    with Image.open(imagem) as aberta:
        cheia = aberta.convert("RGB")
    fundo = Image.new("RGB", cheia.size, cheia.getpixel((0, 0)))
    caixa = ImageChops.difference(cheia, fundo).point(lambda v: 255 if v > 8 else 0).getbbox()
    if caixa is None:
        raise ValueError(f"figura vazia: {imagem}")
    altura = min(cheia.height, caixa[3] + folga)
    cheia.crop((0, 0, cheia.width, altura)).quantize(128).save(imagem, optimize=True)


def cartao(titulo: str, texto: str, rodape: str) -> str:
    return (
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        f'<link rel="stylesheet" href="estilo.css"><style>{ESTILO_DO_CARTAO}</style></head>'
        '<body><main class="cartao"><img src="favicon.svg" alt="">'
        f"<div><h1>{escape(titulo)}</h1><p>{escape(texto)}</p></div>"
        f"<footer>{escape(rodape)}</footer></main></body></html>"
    )


def figura(p: Projeto) -> str:
    """O gráfico do projeto com título, achado e selo, para o README."""
    return (
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        f'<link rel="stylesheet" href="estilo.css"><style>{ESTILO_DA_FIGURA}</style></head>'
        f'<body>{g.quadricula()}<main class="figura"><h1>{escape(p.achado)}</h1>{p.grafico}'
        f"<p>{escape(p.selo)}. {escape(p.fonte)}.</p></main></body></html>"
    )


def main() -> None:
    navegador = _navegador()
    publico = SITE / "publico"
    icone = (
        "<!doctype html><style>*{margin:0}img{display:block}</style>"
        '<img src="favicon.svg" width="512" height="512">'
    )
    grande = publico / "apple-touch-icon.png"
    fotografar(navegador, icone, grande, 512, 512)
    with Image.open(grande) as aberta:
        base = aberta.convert("RGBA")
    base.resize((180, 180), Image.Resampling.LANCZOS).save(grande, optimize=True)
    base.save(publico / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    fotografar(
        navegador,
        cartao(
            "Camila Pereira Raimundo",
            "Cientista de Dados. Onze projetos, do SQL ao modelo em produção.",
            "camila-raimundo.vercel.app/dados",
        ),
        publico / "dados" / "og.png",
        1200,
        630,
    )
    for p in projetos():
        fotografar(
            navegador,
            cartao(p.titulo, p.pergunta, "Camila Pereira Raimundo, Cientista de Dados"),
            SITE / "projetos" / p.pasta / "og.png",
            1200,
            630,
        )
        fotografar(navegador, figura(p), SITE / "figuras" / f"{p.pasta}.png", 1200, 1000)
        aparar(SITE / "figuras" / f"{p.pasta}.png")
        print(p.titulo)


if __name__ == "__main__":
    main()
