"""O texto de cada página: como o projeto foi feito e onde ele para.

Tudo aqui resume o README do próprio projeto. Número medido não entra: ele
vem de `dados.py`, que lê o resultado gravado. Assim o texto não envelhece
quando um projeto roda de novo.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Conteudo:
    metodo: tuple[tuple[str, str], ...]
    limites: tuple[str, ...]
    creditos: str = ""


OLIST = (
    "Esquema da Olist and André Sionek, Brazilian E-Commerce Public Dataset by Olist, "
    "Kaggle, CC BY-NC-SA 4.0."
)

CONTEUDO: dict[str, Conteudo] = {
    "MIS-Recuperacao-de-Credito": Conteudo(
        metodo=(
            (
                "Janela fixa em vez de acumulado",
                "Comparar safras pelo total recuperado favorece a mais antiga. A medida usa o "
                "mesmo prazo de 90 dias para todas e marca como imatura a que ainda não chegou lá.",
            ),
            (
                "Linha rejeitada tem motivo",
                "O pipeline em bronze, silver e gold separa o que não passa na validação e "
                "registra por quê, em vez de filtrar calado.",
            ),
            (
                "Acesso negado por padrão",
                "O RLS compara o usuário com uma tabela de permissões. Quem não está cadastrado "
                "não vê nada, e a mesma regra é testada em SQL.",
            ),
            (
                "Modelo do Power BI no Git",
                "O modelo semântico é versionado em texto (PBIP e TMDL), com o dicionário de "
                "medidas gerado a partir dele.",
            ),
        ),
        limites=(
            "A base é sintética: os parâmetros vêm de dado público, mas a relação entre canal, "
            "atraso e resposta é hipótese.",
            "As horas logadas são estimadas. Numa operação real viriam da telefonia.",
            "O que é testado é o modelo semântico; os visuais são montados no Power BI Desktop.",
        ),
    ),
    "Relatorio-Gerencial-Excel": Conteudo(
        metodo=(
            (
                "Sujeira conhecida e contada",
                "Separador, data, codificação, grafia da conta e linha de total no meio do "
                "arquivo são injetados de propósito, e cada defeito tem um teste.",
            ),
            (
                "Duas implementações da mesma regra",
                "O Power Query consolida no Excel e o Python refaz a conta. O Python é conferido "
                "contra valores calculados à mão e vira a referência da planilha.",
            ),
            (
                "Total do arquivo como prova",
                "A soma do mês limpo é comparada com a linha de total que o próprio arquivo "
                "declara. Se ela tivesse entrado na conta, o mês daria o dobro.",
            ),
        ),
        limites=(
            "O Excel não roda em teste automatizado: o que é testado é a referência em Python e a "
            "correspondência entre as duas.",
            "A DRE para no resultado operacional, sem resultado financeiro nem imposto sobre o lucro.",
        ),
    ),
    "SQL-Analitico-Ecommerce": Conteudo(
        metodo=(
            (
                "Erros que não dão erro",
                "Duas consultas existem para medir o estrago de um JOIN que multiplica linhas e de "
                "agrupar pelo identificador errado. Nenhuma levanta exceção.",
            ),
            (
                "Os dois bancos das vagas",
                "As mesmas consultas são escritas em PostgreSQL e em T-SQL e rodam nos dois bancos "
                "de verdade, em contêiner, com o resultado comparado.",
            ),
            (
                "Índice medido, não suposto",
                "Cada consulta passa por EXPLAIN ANALYZE com e sem índice. O caso em que o índice "
                "não ajuda também é publicado.",
            ),
            (
                "Views que impedem o erro",
                "Itens e pagamentos são agregados antes de juntar, então quem consome não consegue "
                "repetir a multiplicação de linhas.",
            ),
        ),
        limites=(
            "A base de teste é pequena e serve para conferir resultado; o desempenho é medido na "
            "base em escala, que é sintética.",
            "O dataset real da Olist não é versionado por causa da licença. Um script baixa.",
        ),
        creditos=OLIST,
    ),
    "Analytics-Engineering-dbt": Conteudo(
        metodo=(
            (
                "Agregar antes de juntar",
                "Os modelos intermediários levam itens e pagamentos ao grão do pedido, e um teste "
                "confere a receita do mart por outro caminho.",
            ),
            (
                "Incremental com janela e chave",
                "O status do pedido muda depois da compra, então a carga reprocessa os últimos 30 "
                "dias e substitui pela chave.",
            ),
            (
                "Contrato nos modelos centrais",
                "Nome e tipo de cada coluna são garantidos: o dbt recusa a construção antes de o "
                "painel quebrar.",
            ),
            (
                "Histórico de categoria",
                "Com SCD tipo 2, a receita por categoria do passado não muda quando um produto é "
                "recategorizado.",
            ),
        ),
        limites=(
            "A base é simulada no esquema da Olist, com proporções calibradas pelo dataset real.",
            "Roda no DuckDB. A troca para PostgreSQL pede ajuste na dimensão de datas.",
        ),
        creditos=OLIST,
    ),
    "Orquestracao-com-Dagster": Conteudo(
        metodo=(
            (
                "Checagem que segura o resto",
                "Se a qualidade da carteira passa do limite, o modelo não treina. O warehouse, que "
                "não depende dela, segue.",
            ),
            (
                "Os pipelines são os de verdade",
                "O grafo chama os mesmos pacotes dos outros projetos, instalados por versão, e não "
                "uma cópia simplificada.",
            ),
            (
                "Falha prevista",
                "Nova tentativa com espera, agenda diária e checagem de frescor ficam declaradas "
                "junto do asset.",
            ),
        ),
        limites=(
            "Roda num processo só. Em produção, o executor seria em fila ou no Kubernetes, com "
            "PostgreSQL para a instância.",
            "O painel não tem autenticação e por isso sobe apenas na máquina local.",
        ),
    ),
    "Robo-de-Conciliacao": Conteudo(
        metodo=(
            (
                "Reserva atômica",
                "A fila entrega cada item a um robô só, e carregar o mesmo lote duas vezes não "
                "duplica nada.",
            ),
            (
                "Chave de idempotência",
                "Se o robô cair depois de o portal efetivar a baixa, a nova tentativa recebe o "
                "recibo de antes em vez de pagar de novo.",
            ),
            (
                "Erro de negócio não se repete",
                "Dado errado sai da fila com o motivo. Só falha passageira volta, com espera "
                "crescente e limite de tentativas.",
            ),
            (
                "Conciliação no fim",
                "Sucesso na fila não é sucesso no sistema: o robô confere item a item o que ficou "
                "efetivado no portal.",
            ),
        ),
        limites=(
            "O portal é simulado. Um robô de tela trocaria as chamadas HTTP por seletores; fila, "
            "estados e conciliação seriam os mesmos.",
            "A fila em SQLite atende um robô por máquina.",
        ),
    ),
    "Propensao-a-Pagamento": Conteudo(
        metodo=(
            (
                "Variável só com o passado",
                "Cada linha é um contrato numa data de corte. Um teste prova que apagar os eventos "
                "depois dela não muda nenhuma variável.",
            ),
            (
                "Divisão pelo tempo",
                "Treino, validação e teste seguem a ordem dos meses. A divisão aleatória mistura o "
                "mesmo contrato dos dois lados e infla a métrica.",
            ),
            (
                "O adversário é a regra que já existe",
                "O modelo precisa superar a taxa histórica por faixa de atraso, com intervalo de "
                "confiança acima de zero.",
            ),
            (
                "Do modelo ao serviço",
                "O artefato leva o hash num cartão, e a API recusa subir se ele não bater. A "
                "mudança dos dados é acompanhada por PSI.",
            ),
        ),
        limites=(
            "Os dados são simulados: numa carteira real, o desempenho será menor.",
            "O retreino é manual. O alerta de mudança nos dados pede revisão, não um modelo novo "
            "sozinho.",
            "A base não tem variável sensível, então equidade não foi medida, e o cartão do modelo "
            "diz isso.",
        ),
    ),
    "Teste-AB-de-Mensagens": Conteudo(
        metodo=(
            (
                "Planejar antes de rodar",
                "Tamanho de amostra e duração saem do efeito mínimo que interessa, e não do "
                "momento em que o resultado agrada.",
            ),
            (
                "Conferir a divisão dos grupos",
                "Se o teste de proporção acusa sorteio desbalanceado, a análise para e o registro é "
                "investigado.",
            ),
            (
                "Menos ruído, mesma amostra",
                "O CUPED usa o comportamento anterior ao teste para reduzir a variância, e Holm "
                "corrige as várias comparações.",
            ),
            (
                "Descadastro como proteção",
                "Uma mensagem que recupera mais e irrita mais não ganha: a métrica de proteção tem "
                "teste próprio.",
            ),
        ),
        limites=(
            "O efeito simulado é constante no tempo. Na prática, novidade costuma perder força.",
            "A correção usada para olhar o resultado todo dia é conservadora; o caminho seguinte é "
            "um teste sequencial próprio.",
        ),
    ),
    "Previsao-Energia-Solar": Conteudo(
        metodo=(
            (
                "Prever o recurso, não o despacho",
                "O alvo é a geração de referência do ONS, o que a usina geraria sem limitação. A "
                "medida mistura sol com decisão de operação.",
            ),
            (
                "Fator de capacidade",
                "O parque cresceu muito no período. Prever a fração da capacidade evita que o "
                "modelo tenha de extrapolar um nível que nunca viu.",
            ),
            (
                "Tudo defasado em 24 horas",
                "Um teste troca os valores posteriores ao horário da previsão e confere que "
                "nenhuma variável muda.",
            ),
            (
                "Falha separada de corte",
                "O alerta compara a usina com as vizinhas: se todas caem juntas é corte da rede; se "
                "cai uma só, é investigação.",
            ),
        ),
        limites=(
            "Sem previsão do tempo, o ganho sobre repetir o dia anterior é pequeno. Está medido e "
            "publicado.",
            "A geração de referência é uma estimativa do ONS, não uma medida direta do sol.",
            "O período é curto: o modelo viu cada estação uma ou duas vezes.",
        ),
        creditos="ONS, Dados Abertos, CC BY.",
    ),
    "Mercado-de-Dados": Conteudo(
        metodo=(
            (
                "Mediana de dado em faixa",
                "A pesquisa pergunta faixa salarial. A conta acha a faixa da pessoa do meio e "
                "interpola dentro dela, sem inventar valor para a faixa aberta do topo.",
            ),
            (
                "Incerteza junto do número",
                "Cada mediana leva intervalo de 95% por bootstrap, e célula pequena não é "
                "publicada.",
            ),
            (
                "Salário no mesmo real",
                "Cada edição é corrigida pelo IPCA antes de comparar anos.",
            ),
        ),
        limites=(
            "A pesquisa é respondida por quem quer responder: descreve a comunidade, não todo o "
            "mercado.",
            "Fica de fora quem mora no exterior, quem não informou salário e a edição de 2019, que "
            "não tem senioridade.",
        ),
        creditos="State of Data Brazil, Data Hackers e Bain & Company, CC BY-NC-SA 4.0.",
    ),
    "Assistente-de-Dados-RAG": Conteudo(
        metodo=(
            (
                "Duas buscas, uma lista",
                "BM25 acerta pelo termo exato e o TF-IDF de caractere acerta quando a palavra vem "
                "digitada errado. A fusão usa só o que cada busca de fato achou.",
            ),
            (
                "Sem citação, sem resposta",
                "Resposta que não aponta para um trecho recuperado é recusada, e a citação é "
                "conferida.",
            ),
            (
                "Recusar também é acertar",
                "A cobertura dos termos raros decide se a pergunta pertence ao assunto. Se não "
                "pertence, a resposta é que não encontrou.",
            ),
            (
                "Documento é dado",
                "Instrução escondida num documento não vira comando, e há teste para isso.",
            ),
        ),
        limites=(
            "O corte de cobertura foi escolhido no mesmo conjunto que o avalia, que é pequeno: há "
            "risco de sobreajuste.",
            "Sem chave de API, a resposta é montada com frases dos documentos, com qualidade "
            "limitada.",
        ),
    ),
}
