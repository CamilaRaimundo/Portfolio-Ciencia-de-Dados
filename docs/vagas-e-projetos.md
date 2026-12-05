# O que as vagas pedem e onde cada coisa está provada

Mapa entre os requisitos que mais aparecem nas vagas de BI, ciência de dados e
engenharia de dados no Brasil e o arquivo deste repositório que mostra cada um
funcionando. Serve para quem recruta conferir em minutos e para eu preparar
entrevista pela vaga.

**De onde vêm os requisitos:** leitura de vagas abertas no Brasil entre agosto
e novembro de 2026 (Analista de BI pleno e sênior, Cientista de Dados pleno e
sênior, Engenheiro de Dados e Analytics Engineer) e documentação oficial das
ferramentas. A coluna "pedido" diz o quanto o item aparece: **núcleo** está em
quase toda vaga da área, **forte** em boa parte, **diferencial** em poucas.

## BI

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| Power BI com modelo em estrela, grão por fato, tabela de datas | núcleo | [P1, modelo semântico em TMDL](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/tree/main/powerbi/MIS-Recuperacao.SemanticModel/definition), [DDL da estrela](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/sql/ddl/01_modelo_estrela.sql) |
| DAX: `CALCULATE`, `DIVIDE`, `DISTINCTCOUNT`, inteligência de tempo | núcleo | [P1, 34 medidas](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/powerbi/MIS-Recuperacao.SemanticModel/definition/tables/Medidas.tmdl) |
| Calculation group (comparação de período sem multiplicar medidas) | forte | [P1, `SAMEPERIODLASTYEAR` e `DATESYTD`](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/powerbi/MIS-Recuperacao.SemanticModel/definition/tables/Comparacao.tmdl) |
| RLS dinâmico com `USERPRINCIPALNAME()` e negação por padrão | núcleo | [P1, papel único com tabela de permissão](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/powerbi/MIS-Recuperacao.SemanticModel/definition/roles.tmdl), [teste no SQL](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/sql/consultas/08_rls_simulado.sql) |
| Power BI em Git (PBIP, TMDL) e teste do modelo | forte | [P1, modelo em texto e testes do modelo](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito) |
| Dicionário de métricas, definição única | forte | [P1, dicionário gerado do modelo](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/docs/dicionario_de_medidas.md) |
| Power Query (M) e Excel avançado | núcleo | [P2, consultas `.pq`](https://github.com/CamilaRaimundo/p2-relatorio-gerencial-excel/tree/main/excel/power_query), [P2, valores esperados](https://github.com/CamilaRaimundo/p2-relatorio-gerencial-excel/blob/main/docs/VALORES_ESPERADOS.md) |
| SQL avançado: janela, CTE, coorte, RFM, curva ABC | núcleo | [P3, 25 consultas](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce/tree/main/sql/consultas), [P1, safra e roll rate](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/tree/main/sql/consultas) |
| Desempenho de SQL: índice e plano de execução | forte | [P3, medição com `EXPLAIN ANALYZE`](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce/blob/main/docs/otimizacao.md) |
| PostgreSQL | núcleo | [P3, as 25 consultas testadas em PostgreSQL real](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce) |
| SQL Server (T-SQL) | forte | [P3, as 25 consultas portadas para T-SQL](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce/tree/main/sql/tsql) e [testadas no SQL Server 2022 real no CI](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce/blob/main/tests/integration/test_sqlserver_real.py), com o resultado comparado ao do PostgreSQL |
| Medalhão bronze, silver, gold e qualidade com quarentena | forte | [P1, pipeline com rejeição por motivo](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/tree/main/src/mis_credito) |
| Storytelling: uma pergunta por página, número com fonte | forte | [P1, páginas do relatório](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/docs/paginas_do_relatorio.md), [site](https://github.com/CamilaRaimundo/portfolio-dados/tree/main/site) |
| Automação e RPA (UiPath, Power Automate, Python) | forte em BI de operação | [P11, robô com fila, retry e conciliação](https://github.com/CamilaRaimundo/p11-robo-conciliacao) |

## Ciência de dados

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| Python com pandas e scikit-learn | núcleo | todos os projetos de ciência de dados |
| Modelagem tabular com gradient boosting e baseline | núcleo | [P5, regra da operação, logística e LightGBM](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/src/propensao/application/treino.py) |
| Divisão por tempo e teste de vazamento | forte | [P5, base no ponto do tempo](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/src/propensao/application/dataset.py) |
| Avaliação: AUC, KS, calibração, captura no topo, subgrupo | núcleo | [P5, métricas conferidas à mão](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/src/propensao/domain/metricas.py) |
| Explicabilidade (SHAP) e model card | forte | [P5, contribuição por variável e cartão com hash](https://github.com/CamilaRaimundo/p5-propensao-pagamento) |
| Estatística: intervalo de confiança, bootstrap, poder | núcleo | [P5, IC da diferença entre modelos](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/src/propensao/domain/metricas.py), [P8, mediana com bootstrap](https://github.com/CamilaRaimundo/p8-mercado-de-dados/blob/main/src/mercado_dados/domain/faixas.py) |
| Teste A/B: tamanho de amostra, SRM, CUPED, múltiplas comparações | forte | [P6](https://github.com/CamilaRaimundo/p6-teste-ab-mensagens/tree/main/src/teste_ab/domain) |
| O custo de espiar o teste | diferencial | [P6, simulação da espiada diária](https://github.com/CamilaRaimundo/p6-teste-ab-mensagens/blob/main/src/teste_ab/application/espiada.py) |
| Série temporal com baseline e backtest | forte | [P7, persistência contra LightGBM, origem móvel](https://github.com/CamilaRaimundo/p7-previsao-energia-solar/blob/main/src/energia_solar/application/previsao.py) |
| Dado público real, com fonte e licença | forte | [P7, ONS](https://github.com/CamilaRaimundo/p7-previsao-energia-solar/blob/main/src/energia_solar/infrastructure/ons.py), [P8, State of Data](https://github.com/CamilaRaimundo/p8-mercado-de-dados/blob/main/src/mercado_dados/infrastructure/fonte.py) |
| Spark | forte em parte das vagas | [P7, corte em PySpark conferido contra o pandas](https://github.com/CamilaRaimundo/p7-previsao-energia-solar/blob/main/src/energia_solar/infrastructure/spark.py) |
| MLOps: MLflow, registro do modelo, reprodutibilidade | forte | [P5, MLflow com SQLite](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/src/propensao/application/experimento.py) |
| Modelo servido por API | forte | [P5, FastAPI com chave, limite e contrato](https://github.com/CamilaRaimundo/p5-propensao-pagamento/tree/main/src/propensao/api) |
| Drift (PSI) e monitoramento | forte | [P5](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/src/propensao/domain/drift.py) |
| Nuvem (AWS) | forte | [infraestrutura em OpenTofu com testes](https://github.com/CamilaRaimundo/p5-propensao-pagamento/tree/main/infra) |
| GenAI: LLM e RAG com avaliação | diferencial em crescimento | [P10, busca híbrida, citação obrigatória e avaliação](https://github.com/CamilaRaimundo/p10-assistente-dados-rag) |

## Engenharia de dados e analytics engineering

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| dbt: staging, marts, testes, contrato, incremental, snapshot | forte | [P4](https://github.com/CamilaRaimundo/p4-analytics-engineering-dbt/tree/main/dbt_ecommerce) |
| Orquestração (Airflow, Dagster, Prefect) | forte | [P9, assets, checagem bloqueante, retry, agenda, frescor](https://github.com/CamilaRaimundo/p9-orquestracao-dagster) |
| Qualidade de dado: contrato, unicidade, volume, frescor | forte | [P1 com pandera](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito), [P4 com testes do dbt](https://github.com/CamilaRaimundo/p4-analytics-engineering-dbt), [P9](https://github.com/CamilaRaimundo/p9-orquestracao-dagster) |
| Pipeline idempotente e reprocessável | forte | [P9](https://github.com/CamilaRaimundo/p9-orquestracao-dagster), [P11, chave de idempotência](https://github.com/CamilaRaimundo/p11-robo-conciliacao/blob/main/src/robo_conciliacao/domain/item.py) |
| CI/CD e Git | forte | CI em cada um dos 13 repositórios, com `main` (produção) e `develop` (teste) e merge só por pull request com CI verde: [P3, com PostgreSQL e SQL Server reais](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce/blob/main/.github/workflows/ci.yml), [P5, com imagem, SBOM e infraestrutura](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/.github/workflows/ci.yml), [deploy por OIDC](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/.github/workflows/deploy-api.yml) |
| Docker | forte | [imagem da API endurecida](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/Dockerfile), [compose com PostgreSQL e SQL Server](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce/blob/main/docker-compose.yml) |
| Observabilidade: log estruturado, métrica, alerta | forte | [módulo comum e regras do Prometheus](https://github.com/CamilaRaimundo/portfolio-dados/tree/main/observabilidade) |
| LGPD e governança | forte em banco e cobrança | [P1, LGPD](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito/blob/main/docs/lgpd.md), [P5, ameaças e privacidade](https://github.com/CamilaRaimundo/p5-propensao-pagamento/blob/main/docs/ameacas.md) |

## O que não está aqui, e por quê

Melhor dizer antes que perguntem.

| Item | Situação |
| --- | --- |
| Microsoft Fabric e Databricks | aparecem em vagas de BI sênior; exigem conta paga. O medalhão do P1 e o dbt do P4 são o mesmo conceito, e a trilha de estudo é a certificação DP-600 |
| Tableau, Looker, Qlik | o portfólio é Power BI; os conceitos de modelagem e storytelling valem para os três |
| Inferência causal além do A/B (diferenças em diferenças, uplift) | o P6 cobre o experimento; causal observacional é o próximo estudo |
| Deep learning | nenhum problema do portfólio pede; dado tabular se resolve melhor com gradient boosting |
| Streaming (Kafka) | o portfólio é batch, que é o caso mais comum em BI e cobrança |
| Nuvem em execução | a infraestrutura é código testado sem conta; nada está no ar na AWS |
| Certificação | nenhuma ainda; PL-300 é a primeira da fila |
