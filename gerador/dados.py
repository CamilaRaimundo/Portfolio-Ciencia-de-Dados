"""Leitura do que cada projeto mediu.

Nenhum número do site é digitado: tudo sai do `resultados/resultados.json`
de cada projeto (P1, P4 a P8), da tabela de conferência do P2 e do documento
de otimização que o script de medição do P3 grava. Se um desses arquivos
mudar de forma, a construção falha aqui, em vez de publicar número velho.
"""

from __future__ import annotations

import csv
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from gerador import formato as f
from gerador import graficos as g

RAIZ = Path(__file__).resolve().parents[2]
REPOSITORIO = "https://github.com/CamilaRaimundo/portfolio-dados"


class FonteInvalida(ValueError):
    """Um arquivo de resultado não tem o que o site espera."""


@dataclass(frozen=True)
class Numero:
    valor: str
    legenda: str


@dataclass(frozen=True)
class Projeto:
    codigo: str
    pasta: str
    titulo: str
    trilha: str
    pergunta: str
    selo: str
    fonte: str
    numeros: list[Numero]
    achado: str
    grafico: str
    tabela: list[tuple[str, str]]
    ferramentas: list[str] = field(default_factory=list)

    @property
    def link(self) -> str:
        return f"{REPOSITORIO}/tree/main/{self.pasta}"


def _json(raiz: Path, pasta: str) -> dict[str, Any]:
    caminho = raiz / pasta / "resultados" / "resultados.json"
    try:
        dados: dict[str, Any] = json.loads(caminho.read_text(encoding="utf-8"))
    except FileNotFoundError as erro:
        raise FonteInvalida(f"falta {caminho}") from erro
    return dados


def _campo(dados: dict[str, Any], *caminho: str) -> Any:
    atual: Any = dados
    for chave in caminho:
        if not isinstance(atual, dict) or chave not in atual:
            raise FonteInvalida(f"campo ausente: {'.'.join(caminho)}")
        atual = atual[chave]
    return atual


def p1(raiz: Path) -> Projeto:
    pasta = "p1-mis-recuperacao-credito"
    d = _json(raiz, pasta)
    funil = _campo(d, "funil_total")
    etapas = [
        ("Acionamentos", "acionamentos"),
        ("Contatos", "contatos"),
        ("Contato com a pessoa certa", "cpc"),
        ("Promessas", "promessas"),
        ("Acordos", "acordos"),
    ]
    itens = [
        g.Barra(nome, float(funil[chave]), f.inteiro(funil[chave]), chave == "acordos")
        for nome, chave in etapas
    ]
    recuperacao = float(_campo(d, "recuperacao_90_dias_safras_maduras"))
    conversao = float(_campo(d, "conversao_em_acordo"))
    rejeitadas, bronze = int(_campo(d, "linhas_rejeitadas")), int(_campo(d, "linhas_bronze"))
    return Projeto(
        codigo="P1",
        pasta=pasta,
        titulo="MIS de recuperação de crédito",
        trilha="BI",
        pergunta="Quanto a carteira recupera, por qual canal, e onde o funil perde gente?",
        selo="Dados simulados",
        fonte="Gerador próprio com semente fixa",
        numeros=[
            Numero(f.percentual(recuperacao), "recuperado em 90 dias nas safras maduras"),
            Numero(f.percentual(conversao), "dos contatos com a pessoa certa viram acordo"),
            Numero(f.inteiro(rejeitadas), f"linhas barradas na qualidade, de {f.inteiro(bronze)}"),
        ],
        achado="O funil perde mais entre acionar e falar com a pessoa certa.",
        grafico=g.barras(
            itens,
            "Funil de cobrança do P1",
            "Barras horizontais com a contagem de cada etapa do funil, de acionamentos a acordos.",
            anotacao=f"{f.inteiro(funil['acordos'])} acordos de {f.inteiro(funil['acionamentos'])} acionamentos",
        ),
        tabela=[(nome, f.inteiro(funil[chave])) for nome, chave in etapas],
        ferramentas=["Power BI (PBIP)", "DAX", "RLS", "SQL", "Python", "pandera"],
    )


def p2(raiz: Path) -> Projeto:
    pasta = "p2-relatorio-gerencial-excel"
    caminho = raiz / pasta / "docs" / "valores_esperados.csv"
    if not caminho.exists():
        raise FonteInvalida(f"falta {caminho}")
    with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
        linhas = [
            linha
            for linha in csv.DictReader(arquivo, delimiter=";")
            if linha["linha_da_dre"] == "Resultado operacional"
        ]
    if len(linhas) < 2:
        raise FonteInvalida("valores esperados sem resultado operacional por mês")

    def numero(texto: str) -> float:
        return float(texto.replace(",", "."))

    meses = [linha["competencia"] for linha in linhas]
    realizado = [numero(linha["realizado"]) for linha in linhas]
    orcado = [numero(linha["orcado"]) for linha in linhas]
    abaixo = sum(1 for r, o in zip(realizado, orcado, strict=True) if r < o)
    total_r, total_o = sum(realizado), sum(orcado)
    return Projeto(
        codigo="P2",
        pasta=pasta,
        titulo="Relatório gerencial automatizado em Excel",
        trilha="BI",
        pergunta="Como fechar o mês em minutos quando cada arquivo chega de um jeito?",
        selo="Dados simulados",
        fonte="Distribuidora fictícia, calibrada contra demonstração pública do setor",
        numeros=[
            Numero(str(len(meses)), "fechamentos mensais conferidos contra a referência"),
            Numero(f.reais(total_r), "de resultado operacional realizado no ano"),
            Numero(f"{abaixo} de {len(meses)}", "meses abaixo do orçado"),
        ],
        achado=(
            f"O ano fechou {f.percentual(abs(total_r / total_o - 1))} "
            f"{'acima' if total_r > total_o else 'abaixo'} do orçado no resultado operacional."
        ),
        grafico=g.linhas(
            [g.Serie("orçado", orcado), g.Serie("realizado", realizado, destaque=True)],
            [meses[0], meses[-1]]
            if len(meses) == 2
            else [meses[0], *[""] * (len(meses) - 2), meses[-1]],
            "Resultado operacional do P2, realizado e orçado",
            "Duas linhas mensais: o resultado operacional orçado e o realizado.",
            f.reais,
        ),
        tabela=[
            (m, f"{f.reais(r)} realizado, {f.reais(o)} orçado")
            for m, r, o in zip(meses, realizado, orcado, strict=True)
        ],
        ferramentas=["Excel", "Power Query", "Power Pivot", "Python"],
    )


# O documento de medição do P3 é gravado sem acento. Aqui só se devolve a grafia.
_ACENTOS = {
    "avaliacoes com nota 1": "avaliações com nota 1",
    "buscar um pedido pelo cliente": "buscar um pedido pelo cliente",
    "itens de um produto": "itens de um produto",
    "todos os pedidos de uma pessoa": "todos os pedidos de uma pessoa",
}
_LINHA_AGREGACAO = re.compile(
    r"^\| \d{2} \| [^|]+ \| [\d.]+ \| [\d.]+ \| (?P<ganho>[+-][\d.]+)% \|"
)
_LINHA_PONTUAL = re.compile(
    r"^\| (?P<nome>[^|]+?) \| (?P<antes>[\d.]+) \| (?P<depois>[\d.]+) \| [+-][\d.]+% \| (?P<vezes>[\d.]+)x \|$"
)


def p3(raiz: Path) -> Projeto:
    pasta = "p3-sql-analitico-ecommerce"
    documento = raiz / pasta / "docs" / "otimizacao.md"
    if not documento.exists():
        raise FonteInvalida(f"falta {documento}")
    texto = documento.read_text(encoding="utf-8")
    secao = texto.split("## O outro lado: consulta pontual", 1)
    if len(secao) != 2:
        raise FonteInvalida("otimizacao.md sem a seção de consulta pontual")
    pontuais = []
    for linha in secao[1].splitlines():
        achou = _LINHA_PONTUAL.match(linha.strip())
        if achou:
            pontuais.append(
                (
                    achou["nome"],
                    float(achou["antes"]),
                    float(achou["depois"]),
                    float(achou["vezes"]),
                )
            )
    if not pontuais:
        raise FonteInvalida("otimizacao.md sem a tabela de consulta pontual")
    ganhos = [
        abs(float(achou["ganho"]))
        for linha in secao[0].splitlines()
        if (achou := _LINHA_AGREGACAO.match(linha.strip()))
    ]
    if not ganhos:
        raise FonteInvalida("otimizacao.md sem a tabela das consultas de agregação")
    consultas = len(list((raiz / pasta / "sql" / "consultas").glob("*.sql")))
    pontuais.sort(key=lambda p: p[3])
    melhor = pontuais[-1]
    return Projeto(
        codigo="P3",
        pasta=pasta,
        titulo="SQL analítico sobre o e-commerce da Olist",
        trilha="BI",
        pergunta="O que o SQL responde sobre vendas, entrega e recompra, e quando índice ajuda?",
        selo="Dados simulados",
        fonte="Esquema e proporções do dataset público da Olist (CC BY-NC-SA 4.0)",
        numeros=[
            Numero(str(consultas), "consultas, do básico a janela e coorte"),
            Numero(
                f"{f.decimal(melhor[3], 1)}x", "mais rápida com índice na melhor consulta pontual"
            ),
            Numero(
                f"±{f.decimal(max(ganhos), 1)}%",
                f"de diferença nas {len(ganhos)} consultas de agregação: índice não ajuda nelas",
            ),
        ],
        achado="Índice serve para achar pouca coisa num monte de dado; para somar tudo, não adianta.",
        grafico=g.barras(
            [
                g.Barra(
                    _ACENTOS.get(nome, nome), vezes, f"{f.decimal(vezes, 1)}x", vezes == melhor[3]
                )
                for nome, _, _, vezes in pontuais
            ],
            "Ganho com índice nas consultas pontuais do P3",
            "Barras com quantas vezes cada consulta pontual ficou mais rápida com índice.",
            anotacao=f"de {f.decimal(melhor[1], 2)} ms para {f.decimal(melhor[2], 2)} ms",
        ),
        tabela=[
            (_ACENTOS.get(n, n), f"{f.decimal(a, 2)} ms para {f.decimal(d, 2)} ms")
            for n, a, d, _ in pontuais
        ],
        ferramentas=["PostgreSQL", "SQL Server", "DuckDB", "EXPLAIN ANALYZE"],
    )


def p4(raiz: Path) -> Projeto:
    pasta = "p4-analytics-engineering-dbt"
    d = _json(raiz, pasta)
    mensal = _campo(d, "receita_mensal")
    meses = [m["ano_mes"] for m in mensal]
    receita = [float(m["receita"]) for m in mensal]
    return Projeto(
        codigo="P4",
        pasta=pasta,
        titulo="Analytics engineering com dbt",
        trilha="BI",
        pergunta="Como transformar SQL num warehouse que outra pessoa consegue manter e confiar?",
        selo="Dados simulados",
        fonte="Base em escala do P3, no esquema da Olist",
        numeros=[
            Numero(f.inteiro(_campo(d, "pedidos")), "pedidos na fato, com contrato de tipos"),
            Numero(
                f"{f.decimal(float(_campo(d, 'taxa_de_recompra_pct')), 1)}%",
                "de recompra, contando a pessoa e não o cadastro",
            ),
            Numero(
                f.percentual(float(_campo(d, "taxa_de_atraso"))), "dos pedidos entregues com atraso"
            ),
        ],
        achado="Agregar antes de juntar: sem isso a receita sai inflada e nenhum erro aparece.",
        grafico=g.linhas(
            [g.Serie("receita", receita, destaque=True)],
            [meses[0], *[""] * (len(meses) - 2), meses[-1]],
            "Receita mensal do mart financeiro do P4",
            "Linha com a receita de cada mês no mart financeiro.",
            f.reais,
            anotacao=f"{f.reais(float(_campo(d, 'receita_total')))} em {len(meses)} meses",
        ),
        tabela=[(m, f.reais(r)) for m, r in zip(meses, receita, strict=True)],
        ferramentas=["dbt", "DuckDB", "SCD2", "testes de dado"],
    )


def p5(raiz: Path) -> Projeto:
    pasta = "p5-propensao-pagamento"
    d = _json(raiz, pasta)
    teste, frio = _campo(d, "teste"), _campo(d, "teste_sem_acordo_em_aberto")
    nomes = {
        "regra_da_operacao": "Regra da operação",
        "logistica": "Regressão logística",
        "lightgbm": "LightGBM",
    }
    escolhido = _campo(d, "modelo_escolhido")
    diferenca = _campo(d, "diferenca_de_auc_para_a_regra")
    return Projeto(
        codigo="P5",
        pasta=pasta,
        titulo="Propensão a pagamento, do dado ao serviço",
        trilha="Ciência de Dados",
        pergunta="Quem tem mais chance de pagar nos próximos 30 dias, e o modelo ganha da regra que já existe?",
        selo="Dados simulados",
        fonte="Carteira do P1, montada no ponto do tempo",
        numeros=[
            Numero(
                f.decimal(teste[escolhido]["auc"]),
                f"de AUC, contra {f.decimal(teste['regra_da_operacao']['auc'])} da regra",
            ),
            Numero(
                f.percentual(teste[escolhido]["captura_30"]),
                "de quem paga está nos 30% de maior score",
            ),
            Numero(
                f.decimal(frio[escolhido]["auc"]),
                "de AUC sem acordo em andamento: onde o modelo ajuda pouco",
            ),
        ],
        achado=(
            f"Ganho de {f.decimal(diferenca['pontual'])} de AUC sobre a regra, com intervalo de "
            f"{f.decimal(diferenca['ic95_baixo'])} a {f.decimal(diferenca['ic95_alto'])}."
        ),
        grafico=g.pontos(
            [
                g.Ponto(
                    nomes[n], teste[n]["auc"], f.decimal(teste[n]["auc"]), destaque=n == escolhido
                )
                for n in ("regra_da_operacao", "logistica", "lightgbm")
            ],
            0.5,
            1.0,
            "AUC de cada candidato no período de teste do P5",
            "Pontos num eixo de 0,5 a 1,0 com o AUC da regra, da logística e do LightGBM.",
            referencia=(0.5, "acaso"),
        ),
        tabela=[
            (nomes[n], f"AUC {f.decimal(teste[n]['auc'])}; sem acordo {f.decimal(frio[n]['auc'])}")
            for n in nomes
        ],
        ferramentas=["LightGBM", "scikit-learn", "MLflow", "FastAPI", "PSI"],
    )


def p6(raiz: Path) -> Projeto:
    pasta = "p6-teste-ab-mensagens"
    d = _json(raiz, pasta)
    bracos = _campo(d, "bracos")
    espiada = _campo(d, "espiada")
    nomes = {"valor_e_link": "Valor e link", "lembrete_curto": "Lembrete curto"}
    itens = [
        g.Ponto(
            nomes[b],
            r["pagou_7d"]["diferenca"] * 100,
            f.pontos(r["pagou_7d"]["diferenca"]),
            r["pagou_7d"]["ic_baixo"] * 100,
            r["pagou_7d"]["ic_alto"] * 100,
            destaque=bool(r["vencedor"]),
        )
        for b, r in bracos.items()
    ]
    limite = max(abs(p.alto or 0) for p in itens) + 1
    vencedor = bracos["valor_e_link"]["pagou_7d"]
    return Projeto(
        codigo="P6",
        pasta=pasta,
        titulo="Teste A/B de mensagens de cobrança",
        trilha="Ciência de Dados",
        pergunta="Qual mensagem faz mais gente pagar, e como saber que o resultado não é sorte?",
        selo="Dados simulados",
        fonte="Experimento simulado com efeito verdadeiro conhecido",
        numeros=[
            Numero(f.pontos(vencedor["diferenca"]), "de pagamento em 7 dias com valor e link"),
            Numero(
                f.percentual(espiada["espiada_diaria"]),
                "de falso positivo olhando o resultado todo dia",
            ),
            Numero(f.percentual(espiada["horizonte_fixo"]), "olhando só no dia planejado"),
        ],
        achado="SRM antes do resultado, Holm na decisão e o segmento como hipótese, nunca como decisão.",
        grafico=g.pontos(
            itens,
            -limite,
            limite,
            "Efeito de cada mensagem no P6, com intervalo de 95%",
            "Pontos com intervalo da diferença de pagamento em 7 dias contra o controle; a linha marca o zero.",
            referencia=(0.0, "sem efeito"),
            anotacao="pontos percentuais contra o controle",
        ),
        tabela=[
            (
                nomes[b],
                f"{f.pontos(r['pagou_7d']['diferenca'])}, de {f.pontos(r['pagou_7d']['ic_baixo'])} a {f.pontos(r['pagou_7d']['ic_alto'])}",
            )
            for b, r in bracos.items()
        ],
        ferramentas=["SciPy", "SRM", "CUPED", "Holm", "Benjamini-Hochberg"],
    )


def p7(raiz: Path) -> Projeto:
    pasta = "p7-previsao-energia-solar"
    d = _json(raiz, pasta)
    corte = _campo(d, "corte")
    por_mes = _campo(corte, "por_mes")
    maior = max(por_mes, key=lambda m: m["fracao_cortada"])
    alertas = _campo(d, "alertas")
    skill = _campo(d, "backtest", "skill_contra_persistencia")
    return Projeto(
        codigo="P7",
        pasta=pasta,
        titulo="Energia solar no Nordeste: previsão, corte e falha",
        trilha="Ciência de Dados",
        pergunta="Quanto da energia solar possível a rede deixou de usar, e dá para prever o dia seguinte?",
        selo="Dados reais",
        fonte="ONS, Dados Abertos, restrição por constrained-off fotovoltaico (CC BY)",
        numeros=[
            Numero(
                f.percentual(corte["fracao_cortada"]),
                f"da energia solar possível foi cortada em {len(por_mes)} meses",
            ),
            Numero(
                f.inteiro(alertas["so_pela_verificada"]),
                "alertas que só apareceriam pela geração medida: corte da rede, não falha",
            ),
            Numero(
                f.percentual(skill["lightgbm"]),
                "de ganho sobre a persistência, sem previsão do tempo",
            ),
        ],
        achado=f"O pior mês foi {maior['mes']}, com {f.percentual(maior['fracao_cortada'])} cortado.",
        grafico=g.colunas(
            [
                g.Barra(
                    m["mes"], m["fracao_cortada"], f.percentual(m["fracao_cortada"]), m is maior
                )
                for m in por_mes
            ],
            "Fração da geração solar cortada por mês no Nordeste, P7",
            "Colunas mensais com a fração da geração de referência que não foi realizada por corte.",
            lambda v: f.percentual(v, 0),
            anotacao=f"pior mês: {maior['mes']}, {f.percentual(maior['fracao_cortada'])}",
        ),
        tabela=[(m["mes"], f.percentual(m["fracao_cortada"])) for m in por_mes],
        ferramentas=["dado aberto do ONS", "LightGBM", "backtest", "pandas"],
    )


def _trilha(d: dict[str, Any]) -> list[dict[str, Any]]:
    degraus = _campo(d, "trilha_de_carreira")
    if any(not c.get("publicada") for c in degraus):
        raise FonteInvalida("degrau da trilha sem número publicado")
    return list(degraus)


def p8(raiz: Path) -> Projeto:
    pasta = "p8-mercado-de-dados"
    d = _json(raiz, pasta)
    degraus = _trilha(d)
    remoto = _campo(d, "remoto_por_edicao")
    primeiro, ultimo = min(remoto), max(remoto)
    return Projeto(
        codigo="P8",
        pasta=pasta,
        titulo="Mercado de dados no Brasil",
        trilha="Ciência de Dados",
        pergunta="Quanto se ganha por cargo e senioridade, e isso cresceu acima da inflação?",
        selo="Dados reais",
        fonte="State of Data Brazil, Data Hackers e Bain & Company (CC BY-NC-SA 4.0)",
        numeros=[
            Numero(
                f.inteiro(_campo(d, "recorte", "respostas_no_recorte")),
                "respostas em cinco edições",
            ),
            Numero(
                f"{f.percentual(remoto[primeiro])} → {f.percentual(remoto[ultimo])}",
                f"de trabalho 100% remoto, de {primeiro} a {ultimo}",
            ),
            Numero("n < 30", "célula pequena não é publicada"),
        ],
        achado="Corrigida pelo IPCA, a mediana ficou parada ou caiu em todos os cargos acompanhados.",
        grafico=g.barras(
            [
                g.Barra(
                    f"{c['cargo']} {c['nivel']}",
                    c["valor"],
                    f.reais(c["valor"]),
                    c["cargo"] == "Cientista de Dados",
                )
                for c in degraus
            ],
            "Mediana salarial de cada degrau da trilha, P8",
            "Barras com a mediana mensal estimada de cada degrau, de Analista de BI Júnior a Cientista de Dados Sênior.",
            anotacao="mediana mensal, edição 2025/26",
        ),
        tabela=[
            (f"{c['cargo']} {c['nivel']}", f"{f.reais(c['valor'])} ({c['respostas']} respostas)")
            for c in degraus
        ],
        ferramentas=["estatística de dado agrupado", "bootstrap", "IPCA", "pandas"],
    )


def projetos(raiz: Path = RAIZ) -> list[Projeto]:
    return [p1(raiz), p2(raiz), p3(raiz), p4(raiz), p5(raiz), p6(raiz), p7(raiz), p8(raiz)]


def trilha_de_carreira(raiz: Path = RAIZ) -> list[dict[str, Any]]:
    return _trilha(_json(raiz, "p8-mercado-de-dados"))
