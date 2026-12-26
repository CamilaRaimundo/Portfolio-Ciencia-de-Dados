"""O site mostra o que os projetos mediram, e só com tokens, sem script."""

from __future__ import annotations

import json
import re
from html import escape
from html.parser import HTMLParser
from pathlib import Path

import pytest

from gerador import formato as f
from gerador import graficos as g
from gerador.__main__ import construir
from gerador.conteudo import CONTEUDO
from gerador.dados import RAIZ, FonteInvalida, Projeto, p5, projetos, trilha_de_carreira
from gerador.pagina import montar_projeto

SITE = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def pagina(tmp_path_factory: pytest.TempPathFactory) -> str:
    destino = tmp_path_factory.mktemp("publico")
    return construir(destino, destino / "projetos").read_text(encoding="utf-8")


class TestFormato:
    def test_numeros_no_jeito_brasileiro(self):
        assert f.inteiro(190841) == "190.841"
        assert f.decimal(0.93149, 3) == "0,931"
        assert f.decimal(4647647.75, 2) == "4.647.647,75"
        assert f.percentual(0.18019) == "18,0%"
        assert f.reais(9265.4) == "R$ 9.265"
        assert f.pontos(0.0255) == "+2,55 pp"
        assert f.pontos(-0.0032) == "−0,32 pp"


class TestNumerosVemDosProjetos:
    def test_onze_projetos_nas_duas_trilhas(self):
        lista = projetos()
        assert sorted(int(p.codigo[1:]) for p in lista) == list(range(1, 12))
        assert {p.trilha for p in lista} == {"Análise e engenharia de dados", "Ciência de Dados"}

    def test_auc_do_p5_e_a_do_json(self, pagina):
        dados = json.loads(
            (RAIZ / "Propensao-a-Pagamento/resultados/resultados.json").read_text(encoding="utf-8")
        )
        auc = dados["teste"][dados["modelo_escolhido"]]["auc"]
        assert f.decimal(auc) in pagina

    def test_corte_do_p7_e_o_do_json(self, pagina):
        dados = json.loads(
            (RAIZ / "Previsao-Energia-Solar/resultados/resultados.json").read_text(encoding="utf-8")
        )
        assert f.percentual(dados["corte"]["fracao_cortada"]) in pagina
        assert f.inteiro(dados["alertas"]["so_pela_verificada"]) in pagina

    def test_trilha_de_carreira_tem_os_cinco_degraus(self, pagina):
        degraus = trilha_de_carreira()
        assert len(degraus) == 5
        for c in degraus:
            assert f.reais(c["valor"]) in pagina

    def test_cada_projeto_tem_selo_de_origem_do_dado(self):
        for p in projetos():
            assert p.selo in {"Dados simulados", "Dados reais"}
            assert p.fonte

    def test_resultado_faltando_derruba_a_construcao(self, tmp_path):
        with pytest.raises(FonteInvalida):
            p5(tmp_path)

    def test_campo_faltando_derruba_a_construcao(self, tmp_path):
        pasta = tmp_path / "Propensao-a-Pagamento" / "resultados"
        pasta.mkdir(parents=True)
        (pasta / "resultados.json").write_text('{"teste": {}}', encoding="utf-8")
        with pytest.raises(FonteInvalida, match="campo ausente"):
            p5(tmp_path)


class _Contador(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags: list[tuple[str, dict[str, str | None]]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append((tag, dict(attrs)))


class TestSegurancaEAcessibilidade:
    def test_sem_script_e_sem_estilo_inline(self, pagina):
        leitor = _Contador()
        leitor.feed(pagina)
        assert not any(tag == "script" for tag, _ in leitor.tags)
        assert not any(tag == "style" for tag, _ in leitor.tags)
        assert not any("style" in attrs for _, attrs in leitor.tags)
        assert not any(k.startswith("on") for _, attrs in leitor.tags for k in attrs)

    def test_csp_fecha_script_e_origem_externa(self, pagina):
        assert "script-src 'none'" in pagina
        assert "default-src 'self'" in pagina

    def test_idioma_e_titulo(self, pagina):
        assert '<html lang="pt-BR">' in pagina
        assert "<title>" in pagina

    def test_todo_grafico_tem_titulo_descricao_e_tabela(self, pagina):
        graficos = re.findall(r'<svg class="grafico".*?</svg>', pagina, flags=re.DOTALL)
        assert len(graficos) == 11
        for svg in graficos:
            assert 'role="img"' in svg and "<title>" in svg and "<desc>" in svg
        assert pagina.count("Ver os números do gráfico") == 11

    def test_texto_de_arquivo_e_escapado(self):
        svg = g.barras([g.Barra("<script>x</script>", 1.0, "1")], "t", "d")
        assert "<script>" not in svg
        assert "&lt;script&gt;" in svg

    def test_sem_travessao(self, pagina):
        assert "—" not in pagina


class TestTokens:
    def test_css_dos_componentes_nao_tem_cor_solta(self):
        css = (SITE / "src/styles/site.css").read_text(encoding="utf-8")
        assert not re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|oklch\(", css)

    def test_gerador_nao_escreve_cor(self):
        for arquivo in (SITE / "gerador").glob("*.py"):
            texto = arquivo.read_text(encoding="utf-8")
            assert not re.search(r"#[0-9a-fA-F]{6}\b", texto), arquivo.name

    def test_bloco_do_exportador_nao_vai_para_o_navegador(self, tmp_path):
        construir(tmp_path, tmp_path / "projetos")
        assert "@theme" not in (tmp_path / "estilo.css").read_text(encoding="utf-8")


class TestGraficos:
    def test_barra_com_base_zero_recusa_negativo(self):
        with pytest.raises(ValueError):
            g.barras([g.Barra("a", -1.0, "-1")], "t", "d")

    def test_barras_usam_uma_escala(self):
        svg = g.barras([g.Barra("a", 10.0, "10"), g.Barra("b", 5.0, "5")], "t", "d")
        larguras = [
            float(x)
            for x in re.findall(
                r'<rect class="barra[^"]*" x="[^"]+" y="[^"]+" width="([\d.]+)"', svg
            )
        ]
        assert larguras[0] == pytest.approx(2 * larguras[1])

    def test_linha_exige_um_valor_por_rotulo(self):
        with pytest.raises(ValueError):
            g.linhas([g.Serie("a", [1.0, 2.0])], ["x"], "t", "d", str)

    def test_eixo_invalido_e_recusado(self):
        with pytest.raises(ValueError):
            g.pontos([g.Ponto("a", 1.0, "1")], 1.0, 1.0, "t", "d")
        with pytest.raises(ValueError):
            g.colunas([g.Barra("a", 1.0, "1")], "t", "d", str)


def test_publico_versionado_esta_atualizado(tmp_path):
    """O site do repositório é o que o gerador produz agora: nada desatualizado."""
    construir(tmp_path / "publico", tmp_path / "projetos")
    for nome in ("dados/index.html", "404.html", "robots.txt", "sitemap.xml", "estilo.css"):
        novo = (tmp_path / "publico" / nome).read_text(encoding="utf-8")
        versionado = (SITE / "publico" / nome).read_text(encoding="utf-8")
        assert novo == versionado, f"rode `uv run python -m gerador` em site/: {nome} mudou"
    for p in projetos():
        for nome in ("index.html", "404.html", "robots.txt", "sitemap.xml"):
            novo = (tmp_path / "projetos" / p.pasta / nome).read_text(encoding="utf-8")
            versionado = (SITE / "projetos" / p.pasta / nome).read_text(encoding="utf-8")
            assert novo == versionado, f"rode `uv run python -m gerador`: {p.pasta}/{nome} mudou"


def _pagina_de(projeto: Projeto) -> str:
    return montar_projeto(projeto, projetos()[0], projetos()[1])


class TestSiteDeCadaProjeto:
    @pytest.mark.parametrize("projeto", projetos(), ids=lambda p: p.codigo)
    def test_pagina_propria_com_grafico_numeros_e_links(self, projeto):
        html = _pagina_de(projeto)
        assert html.count('<svg class="grafico"') == 1
        assert "Ver os números do gráfico" in html
        assert f"https://github.com/CamilaRaimundo/{projeto.pasta}" in html
        assert "https://camila-raimundo.vercel.app" in html
        assert projeto.codigo not in re.sub(r"<svg.*?</svg>", "", html, flags=re.DOTALL)
        for numero in projeto.numeros:
            assert escape(numero.valor) in html

    @pytest.mark.parametrize("projeto", projetos(), ids=lambda p: p.codigo)
    def test_pagina_propria_sem_script_com_csp_e_sem_travessao(self, projeto):
        html = _pagina_de(projeto)
        leitor = _Contador()
        leitor.feed(html)
        assert not any(tag in {"script", "style"} for tag, _ in leitor.tags)
        assert not any("style" in attrs for _, attrs in leitor.tags)
        assert "script-src 'none'" in html
        assert '<html lang="pt-BR">' in html
        assert "—" not in html

    def test_a_vitrine_aponta_para_o_site_de_cada_projeto(self, pagina):
        for p in projetos():
            assert p.site == f"https://{p.pasta.lower()}.vercel.app"
            assert f'href="{p.site}"' in pagina

    def test_o_exportador_monta_o_site_completo(self, tmp_path):
        import importlib.util

        caminho = SITE / "scripts" / "exportar_site_do_projeto.py"
        especificacao = importlib.util.spec_from_file_location("exportador", caminho)
        assert especificacao and especificacao.loader
        modulo = importlib.util.module_from_spec(especificacao)
        especificacao.loader.exec_module(modulo)
        destino = modulo.exportar("SQL-Analitico-Ecommerce", tmp_path)
        assert (destino / "publico" / "index.html").exists()
        assert (destino / "publico" / "estilo.css").exists()
        assert list((destino / "publico" / "fontes").glob("*.woff2"))
        for nome in ("favicon.svg", "favicon.ico", "apple-touch-icon.png", "og.png", "404.html"):
            assert (destino / "publico" / nome).exists(), nome
        assert (destino / "vercel.json").read_text(encoding="utf-8") == (
            SITE / "vercel.json"
        ).read_text(encoding="utf-8")


def test_fontes_tem_licenca_ao_lado():
    fontes = SITE / "publico" / "fontes"
    assert list(fontes.glob("*.woff2"))
    assert list(fontes.glob("LICENCA-*.txt"))


class TestAcabamento:
    """O que quebra sem dar erro: ícone, cartão de compartilhamento e texto."""

    @pytest.mark.parametrize("projeto", projetos(), ids=lambda p: p.codigo)
    def test_todo_projeto_tem_metodo_e_limites(self, projeto):
        conteudo = CONTEUDO[projeto.pasta]
        assert len(conteudo.metodo) >= 3
        assert len(conteudo.limites) >= 2
        html = _pagina_de(projeto)
        assert "Como foi feito" in html and "Até onde vale" in html

    def test_nao_sobra_conteudo_de_projeto_que_nao_existe(self):
        assert set(CONTEUDO) == {p.pasta for p in projetos()}

    def test_titulo_do_projeto_aparece_uma_vez_como_titulo(self):
        for p in projetos():
            assert _pagina_de(p).count(f">{escape(p.titulo)}</h") == 1, p.titulo

    def test_icone_e_cartao_em_todas_as_paginas(self, pagina):
        for html in [pagina, *(_pagina_de(p) for p in projetos())]:
            assert 'rel="icon" href="/favicon.svg"' in html
            assert 'property="og:image" content="https://' in html
            assert 'rel="canonical"' in html

    def test_imagem_de_compartilhamento_no_tamanho_certo(self):
        imagens = [SITE / "publico" / "og.png", SITE / "publico" / "dados" / "og.png"]
        imagens += [SITE / "projetos" / p.pasta / "og.png" for p in projetos()]
        for imagem in imagens:
            dados = imagem.read_bytes()
            assert dados[:8] == b"\x89PNG\r\n\x1a\n", imagem
            largura, altura = (int.from_bytes(dados[i : i + 4], "big") for i in (16, 20))
            assert (largura, altura) == (1200, 630), imagem

    def test_ciencia_de_dados_vem_primeiro(self, pagina):
        assert pagina.index('id="trilha-ciencia"') < pagina.index('id="trilha-analise"')


@pytest.fixture(scope="module")
def inicio() -> str:
    return (SITE / "publico" / "index.html").read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def tags(inicio: str) -> list[tuple[str, dict[str, str | None]]]:
    leitor = _Contador()
    leitor.feed(inicio)
    return leitor.tags


class TestPaginaInicial:
    """A página inicial é escrita à mão: aqui ficam as regras que ela cumpre."""

    def test_nada_inline_e_csp_fechada(self, inicio, tags):
        assert not any(tag == "style" or "style" in a for tag, a in tags)
        assert not any(k.startswith("on") for _, a in tags for k in a)
        assert all(a.get("src") for tag, a in tags if tag == "script")
        assert "script-src 'self'" in inicio
        assert "unsafe" not in inicio

    def test_todo_arquivo_usado_existe(self, inicio):
        caminhos = set(re.findall(r'(?:src|href|data-src)="(/[^"]+)"', inicio))
        for css in ("camila.css", "inicio.css"):
            texto = (SITE / "publico" / css).read_text(encoding="utf-8")
            caminhos |= set(re.findall(r"url\((/[^)]+)\)", texto))
        assert len(caminhos) > 15
        for caminho in caminhos:
            assert (SITE / "publico" / caminho[1:]).is_file(), caminho

    def test_imagem_tem_texto_e_tamanho(self, tags):
        imagens = [a for tag, a in tags if tag == "img"]
        assert len(imagens) >= 7
        for a in imagens:
            assert a.get("alt") and a.get("width") and a.get("height"), a

    def test_menu_leva_a_secao_que_existe(self, tags):
        ids = {a["id"] for _, a in tags if a.get("id")}
        alvos = {str(a["href"])[1:] for _, a in tags if str(a.get("href", "")).startswith("#")}
        assert alvos and alvos <= ids

    def test_sem_texto_de_modelo(self, inicio):
        assert "Espaço para" not in inicio
        assert "Espaço reservado" not in inicio
        assert "—" not in inicio


def test_site_manda_os_cabecalhos_de_seguranca():
    regra = json.loads((SITE / "vercel.json").read_text(encoding="utf-8"))["headers"][0]
    assert regra["source"] == "/(.*)"
    enviados = {c["key"]: c["value"] for c in regra["headers"]}
    assert "frame-ancestors 'none'" in enviados["Content-Security-Policy"]
    assert "script-src 'self'" in enviados["Content-Security-Policy"]
    assert enviados["X-Content-Type-Options"] == "nosniff"
    assert enviados["Cross-Origin-Opener-Policy"] == "same-origin"
    assert enviados["Cross-Origin-Embedder-Policy"] == "require-corp"
    assert enviados["Cross-Origin-Resource-Policy"] == "same-origin"
