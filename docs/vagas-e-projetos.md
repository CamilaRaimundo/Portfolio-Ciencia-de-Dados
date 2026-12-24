# O que as vagas pedem e onde cada coisa está provada

Mapa entre os requisitos que mais aparecem nas vagas de ciência de dados,
análise de dados e engenharia de dados no Brasil e o arquivo dos repositórios
do portfólio que mostra cada um funcionando. Serve para quem recruta conferir em minutos.

**De onde vêm os requisitos:** leitura de vagas abertas no Brasil entre agosto
e novembro de 2026 (Analista de BI pleno e sênior, Cientista de Dados pleno e
sênior, Engenheiro de Dados e Analytics Engineer) e documentação oficial das
ferramentas. A coluna "pedido" diz o quanto o item aparece: **núcleo** está em
quase toda vaga da área, **forte** em boa parte, **diferencial** em poucas.

## Análise de dados

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| Power BI com modelo em estrela, grão por fato, tabela de datas | núcleo | [MIS de Recuperação de Crédito, modelo semântico em TMDL](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/tree/main/powerbi/MIS-Recuperacao.SemanticModel/definition), [DDL da estrela](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/sql/ddl/01_modelo_estrela.sql) |
| DAX: `CALCULATE`, `DIVIDE`, `DISTINCTCOUNT`, inteligência de tempo | núcleo | [MIS de Recuperação de Crédito, 34 medidas](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/powerbi/MIS-Recuperacao.SemanticModel/definition/tables/Medidas.tmdl) |
| Calculation group (comparação de período sem multiplicar medidas) | forte | [MIS de Recuperação de Crédito, `SAMEPERIODLASTYEAR` e `DATESYTD`](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/powerbi/MIS-Recuperacao.SemanticModel/definition/tables/Comparacao.tmdl) |
| RLS dinâmico com `USERPRINCIPALNAME()` e negação por padrão | núcleo | [MIS de Recuperação de Crédito, papel único com tabela de permissão](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/powerbi/MIS-Recuperacao.SemanticModel/definition/roles.tmdl), [teste no SQL](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/sql/consultas/08_rls_simulado.sql) |
| Power BI em Git (PBIP, TMDL) e teste do modelo | forte | [MIS de Recuperação de Crédito, modelo em texto e testes do modelo](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito) |
| Dicionário de métricas, definição única | forte | [MIS de Recuperação de Crédito, dicionário gerado do modelo](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/docs/dicionario_de_medidas.md) |
| Power Query (M) e Excel avançado | núcleo | [Relatório Gerencial em Excel, consultas `.pq`](https://github.com/CamilaRaimundo/Relatorio-Gerencial-Excel/tree/main/excel/power_query), [Relatório Gerencial em Excel, valores esperados](https://github.com/CamilaRaimundo/Relatorio-Gerencial-Excel/blob/main/docs/VALORES_ESPERADOS.md) |
| SQL avançado: janela, CTE, coorte, RFM, curva ABC | núcleo | [SQL Analítico, 25 consultas](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce/tree/main/sql/consultas), [MIS de Recuperação de Crédito, safra e roll rate](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/tree/main/sql/consultas) |
| Desempenho de SQL: índice e plano de execução | forte | [SQL Analítico, medição com `EXPLAIN ANALYZE`](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce/blob/main/docs/otimizacao.md) |
| PostgreSQL | núcleo | [SQL Analítico, as 25 consultas testadas em PostgreSQL real](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce) |
| SQL Server (T-SQL) | forte | [SQL Analítico, as 25 consultas portadas para T-SQL](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce/tree/main/sql/tsql) e [testadas no SQL Server 2022 real no CI](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce/blob/main/tests/integration/test_sqlserver_real.py), com o resultado comparado ao do PostgreSQL |
| Medalhão bronze, silver, gold e qualidade com quarentena | forte | [MIS de Recuperação de Crédito, pipeline com rejeição por motivo](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/tree/main/src/mis_credito) |
| Storytelling: uma pergunta por página, número com fonte | forte | [MIS de Recuperação de Crédito, páginas do relatório](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/docs/paginas_do_relatorio.md), [site](https://github.com/CamilaRaimundo/Portfolio-Ciencia-de-Dados/tree/main/site) |
| Automação e RPA (UiPath, Power Automate, Python) | forte em BI de operação | [Robô de Conciliação, robô com fila, retry e conciliação](https://github.com/CamilaRaimundo/Robo-de-Conciliacao) |

## Ciência de dados

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| Python com pandas e scikit-learn | núcleo | todos os projetos de ciência de dados |
| Modelagem tabular com gradient boosting e baseline | núcleo | [Propensão a Pagamento, regra da operação, logística e LightGBM](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/src/propensao/application/treino.py) |
| Divisão por tempo e teste de vazamento | forte | [Propensão a Pagamento, base no ponto do tempo](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/src/propensao/application/dataset.py) |
| Avaliação: AUC, KS, calibração, captura no topo, subgrupo | núcleo | [Propensão a Pagamento, métricas conferidas à mão](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/src/propensao/domain/metricas.py) |
| Explicabilidade (SHAP) e model card | forte | [Propensão a Pagamento, contribuição por variável e cartão com hash](https://github.com/CamilaRaimundo/Propensao-a-Pagamento) |
| Estatística: intervalo de confiança, bootstrap, poder | núcleo | [Propensão a Pagamento, IC da diferença entre modelos](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/src/propensao/domain/metricas.py), [Mercado de Dados, mediana com bootstrap](https://github.com/CamilaRaimundo/Mercado-de-Dados/blob/main/src/mercado_dados/domain/faixas.py) |
| Teste A/B: tamanho de amostra, SRM, CUPED, múltiplas comparações | forte | [Teste A/B de Mensagens](https://github.com/CamilaRaimundo/Teste-AB-de-Mensagens/tree/main/src/teste_ab/domain) |
| O custo de espiar o teste | diferencial | [Teste A/B de Mensagens, simulação da espiada diária](https://github.com/CamilaRaimundo/Teste-AB-de-Mensagens/blob/main/src/teste_ab/application/espiada.py) |
| Série temporal com baseline e backtest | forte | [Energia Solar, persistência contra LightGBM, origem móvel](https://github.com/CamilaRaimundo/Previsao-Energia-Solar/blob/main/src/energia_solar/application/previsao.py) |
| Dado público real, com fonte e licença | forte | [Energia Solar, ONS](https://github.com/CamilaRaimundo/Previsao-Energia-Solar/blob/main/src/energia_solar/infrastructure/ons.py), [Mercado de Dados, State of Data](https://github.com/CamilaRaimundo/Mercado-de-Dados/blob/main/src/mercado_dados/infrastructure/fonte.py) |
| Spark | forte em parte das vagas | [Energia Solar, corte em PySpark conferido contra o pandas](https://github.com/CamilaRaimundo/Previsao-Energia-Solar/blob/main/src/energia_solar/infrastructure/spark.py) |
| MLOps: MLflow, registro do modelo, reprodutibilidade | forte | [Propensão a Pagamento, MLflow com SQLite](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/src/propensao/application/experimento.py) |
| Modelo servido por API | forte | [Propensão a Pagamento, FastAPI com chave, limite e contrato](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/tree/main/src/propensao/api) |
| Drift (PSI) e monitoramento | forte | [Propensão a Pagamento](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/src/propensao/domain/drift.py) |
| Nuvem (AWS) | forte | [infraestrutura em OpenTofu com testes](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/tree/main/infra) |
| GenAI: LLM e RAG com avaliação | diferencial em crescimento | [Assistente com RAG, busca híbrida, citação obrigatória e avaliação](https://github.com/CamilaRaimundo/Assistente-de-Dados-RAG) |

## Engenharia de dados e analytics engineering

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| dbt: staging, marts, testes, contrato, incremental, snapshot | forte | [Analytics Engineering](https://github.com/CamilaRaimundo/Analytics-Engineering-dbt/tree/main/dbt_ecommerce) |
| Orquestração (Airflow, Dagster, Prefect) | forte | [Orquestração com Dagster, assets, checagem bloqueante, retry, agenda, frescor](https://github.com/CamilaRaimundo/Orquestracao-com-Dagster) |
| Qualidade de dado: contrato, unicidade, volume, frescor | forte | [MIS de Recuperação de Crédito com pandera](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito), [Analytics Engineering com testes do dbt](https://github.com/CamilaRaimundo/Analytics-Engineering-dbt), [Orquestração com Dagster](https://github.com/CamilaRaimundo/Orquestracao-com-Dagster) |
| Pipeline idempotente e reprocessável | forte | [Orquestração com Dagster](https://github.com/CamilaRaimundo/Orquestracao-com-Dagster), [Robô de Conciliação, chave de idempotência](https://github.com/CamilaRaimundo/Robo-de-Conciliacao/blob/main/src/robo_conciliacao/domain/item.py) |
| CI/CD e Git | forte | CI em cada um dos 13 repositórios, com `main` (produção) e `develop` (homologação) e merge só por pull request com CI verde: [SQL Analítico, com PostgreSQL e SQL Server reais](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce/blob/main/.github/workflows/ci.yml), [Propensão a Pagamento, com imagem, SBOM e infraestrutura](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/.github/workflows/ci.yml), [deploy por OIDC](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/.github/workflows/deploy-api.yml) |
| Docker | forte | [imagem da API endurecida](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/Dockerfile), [compose com PostgreSQL e SQL Server](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce/blob/main/docker-compose.yml) |
| Observabilidade: log estruturado, métrica, alerta | forte | [painel e alertas dos pipelines](https://github.com/CamilaRaimundo/Portfolio-Ciencia-de-Dados/tree/main/observabilidade), [painel, SLO e fumaça da API](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/tree/main/observabilidade) |
| LGPD e governança | forte em banco e cobrança | [MIS de Recuperação de Crédito, LGPD](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito/blob/main/docs/lgpd.md), [Propensão a Pagamento, ameaças e privacidade](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/docs/ameacas.md) |

## O que não está aqui, e por quê

Melhor dizer antes que perguntem.

| Item | Situação |
| --- | --- |
| Microsoft Fabric e Databricks | aparecem em vagas de BI sênior; exigem conta paga. O medalhão do MIS de Recuperação de Crédito e o dbt do Analytics Engineering são o mesmo conceito, e a trilha de estudo é a certificação DP-600 |
| Tableau, Looker, Qlik | o portfólio é Power BI; os conceitos de modelagem e storytelling valem para os três |
| Inferência causal além do A/B (diferenças em diferenças, uplift) | o Teste A/B de Mensagens cobre o experimento; causal observacional é o próximo estudo |
| Deep learning | nenhum problema do portfólio pede; dado tabular se resolve melhor com gradient boosting |
| Streaming (Kafka) | o portfólio é batch, que é o caso mais comum em BI e cobrança |
| Nuvem em execução | a infraestrutura é código testado sem conta; nada está no ar na AWS |
| Certificação | nenhuma ainda; PL-300 é a primeira da fila |
