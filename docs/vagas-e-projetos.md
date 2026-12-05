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
| Power BI com modelo em estrela, grão por fato, tabela de datas | núcleo | [P1, modelo semântico em TMDL](../p1-mis-recuperacao-credito/powerbi/MIS-Recuperacao.SemanticModel/definition), [DDL da estrela](../p1-mis-recuperacao-credito/sql/ddl/01_modelo_estrela.sql) |
| DAX: `CALCULATE`, `DIVIDE`, `DISTINCTCOUNT`, inteligência de tempo | núcleo | [P1, 34 medidas](../p1-mis-recuperacao-credito/powerbi/MIS-Recuperacao.SemanticModel/definition/tables/Medidas.tmdl) |
| Calculation group (comparação de período sem multiplicar medidas) | forte | [P1, `SAMEPERIODLASTYEAR` e `DATESYTD`](../p1-mis-recuperacao-credito/powerbi/MIS-Recuperacao.SemanticModel/definition/tables/Comparacao.tmdl) |
| RLS dinâmico com `USERPRINCIPALNAME()` e negação por padrão | núcleo | [P1, papel único com tabela de permissão](../p1-mis-recuperacao-credito/powerbi/MIS-Recuperacao.SemanticModel/definition/roles.tmdl), [teste no SQL](../p1-mis-recuperacao-credito/sql/consultas/08_rls_simulado.sql) |
| Power BI em Git (PBIP, TMDL) e teste do modelo | forte | [P1, modelo em texto e testes do modelo](../p1-mis-recuperacao-credito) |
| Dicionário de métricas, definição única | forte | [P1, dicionário gerado do modelo](../p1-mis-recuperacao-credito/docs/dicionario_de_medidas.md) |
| Power Query (M) e Excel avançado | núcleo | [P2, consultas `.pq`](../p2-relatorio-gerencial-excel/excel/power_query), [P2, valores esperados](../p2-relatorio-gerencial-excel/docs/VALORES_ESPERADOS.md) |
| SQL avançado: janela, CTE, coorte, RFM, curva ABC | núcleo | [P3, 25 consultas](../p3-sql-analitico-ecommerce/sql/consultas), [P1, safra e roll rate](../p1-mis-recuperacao-credito/sql/consultas) |
| Desempenho de SQL: índice e plano de execução | forte | [P3, medição com `EXPLAIN ANALYZE`](../p3-sql-analitico-ecommerce/docs/otimizacao.md) |
| PostgreSQL | núcleo | [P3, as 25 consultas testadas em PostgreSQL real](../p3-sql-analitico-ecommerce) |
| Medalhão bronze, silver, gold e qualidade com quarentena | forte | [P1, pipeline com rejeição por motivo](../p1-mis-recuperacao-credito/src/mis_credito) |
| Storytelling: uma pergunta por página, número com fonte | forte | [P1, páginas do relatório](../p1-mis-recuperacao-credito/docs/paginas_do_relatorio.md), [site](../site) |
| Automação e RPA (UiPath, Power Automate, Python) | forte em BI de operação | [P11, robô com fila, retry e conciliação](../p11-robo-conciliacao) |

## Ciência de dados

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| Python com pandas e scikit-learn | núcleo | todos os projetos de ciência de dados |
| Modelagem tabular com gradient boosting e baseline | núcleo | [P5, regra da operação, logística e LightGBM](../p5-propensao-pagamento/src/propensao/application/treino.py) |
| Divisão por tempo e teste de vazamento | forte | [P5, base no ponto do tempo](../p5-propensao-pagamento/src/propensao/application/dataset.py) |
| Avaliação: AUC, KS, calibração, captura no topo, subgrupo | núcleo | [P5, métricas conferidas à mão](../p5-propensao-pagamento/src/propensao/domain/metricas.py) |
| Explicabilidade (SHAP) e model card | forte | [P5, contribuição por variável e cartão com hash](../p5-propensao-pagamento) |
| Estatística: intervalo de confiança, bootstrap, poder | núcleo | [P5, IC da diferença entre modelos](../p5-propensao-pagamento/src/propensao/domain/metricas.py), [P8, mediana com bootstrap](../p8-mercado-de-dados/src/mercado_dados/domain/faixas.py) |
| Teste A/B: tamanho de amostra, SRM, CUPED, múltiplas comparações | forte | [P6](../p6-teste-ab-mensagens/src/teste_ab/domain) |
| O custo de espiar o teste | diferencial | [P6, simulação da espiada diária](../p6-teste-ab-mensagens/src/teste_ab/application/espiada.py) |
| Série temporal com baseline e backtest | forte | [P7, persistência contra LightGBM, origem móvel](../p7-previsao-energia-solar/src/energia_solar/application/previsao.py) |
| Dado público real, com fonte e licença | forte | [P7, ONS](../p7-previsao-energia-solar/src/energia_solar/infrastructure/ons.py), [P8, State of Data](../p8-mercado-de-dados/src/mercado_dados/infrastructure/fonte.py) |
| Spark | forte em parte das vagas | [P7, corte em PySpark conferido contra o pandas](../p7-previsao-energia-solar/src/energia_solar/infrastructure/spark.py) |
| MLOps: MLflow, registro do modelo, reprodutibilidade | forte | [P5, MLflow com SQLite](../p5-propensao-pagamento/src/propensao/application/experimento.py) |
| Modelo servido por API | forte | [P5, FastAPI com chave, limite e contrato](../p5-propensao-pagamento/src/propensao/api) |
| Drift (PSI) e monitoramento | forte | [P5](../p5-propensao-pagamento/src/propensao/domain/drift.py) |
| Nuvem (AWS) | forte | [infraestrutura em OpenTofu com testes](../infra) |
| GenAI: LLM e RAG com avaliação | diferencial em crescimento | [P10, busca híbrida, citação obrigatória e avaliação](../p10-assistente-dados-rag) |

## Engenharia de dados e analytics engineering

| Requisito | Pedido | Onde está provado |
| --- | --- | --- |
| dbt: staging, marts, testes, contrato, incremental, snapshot | forte | [P4](../p4-analytics-engineering-dbt/dbt_ecommerce) |
| Orquestração (Airflow, Dagster, Prefect) | forte | [P9, assets, checagem bloqueante, retry, agenda, frescor](../p9-orquestracao-dagster) |
| Qualidade de dado: contrato, unicidade, volume, frescor | forte | [P1 com pandera](../p1-mis-recuperacao-credito), [P4 com testes do dbt](../p4-analytics-engineering-dbt), [P9](../p9-orquestracao-dagster) |
| Pipeline idempotente e reprocessável | forte | [P9](../p9-orquestracao-dagster), [P11, chave de idempotência](../p11-robo-conciliacao/src/robo_conciliacao/domain/item.py) |
| CI/CD e Git | forte | [CI com nove jobs](../.github/workflows/ci.yml), [deploy por OIDC](../.github/workflows/deploy-api.yml) |
| Docker | forte | [imagem da API endurecida](../p5-propensao-pagamento/Dockerfile), [compose](../docker-compose.yml) |
| Observabilidade: log estruturado, métrica, alerta | forte | [módulo comum e regras do Prometheus](../observabilidade) |
| LGPD e governança | forte em banco e cobrança | [P1, LGPD](../p1-mis-recuperacao-credito/docs/lgpd.md), [P5, ameaças e privacidade](../p5-propensao-pagamento/docs/ameacas.md) |

## O que não está aqui, e por quê

Melhor dizer antes que perguntem.

| Item | Situação |
| --- | --- |
| Microsoft Fabric e Databricks | aparecem em vagas de BI sênior; exigem conta paga. O medalhão do P1 e o dbt do P4 são o mesmo conceito, e a trilha de estudo é a certificação DP-600 |
| Tableau, Looker, Qlik | o portfólio é Power BI; os conceitos de modelagem e storytelling valem para os três |
| Inferência causal além do A/B (diferenças em diferenças, uplift) | o P6 cobre o experimento; causal observacional é o próximo estudo |
| Deep learning | nenhum problema do portfólio pede; dado tabular se resolve melhor com gradient boosting |
| SQL Server (T-SQL) | o banco sobe no compose e a conexão é testada, mas as consultas ainda não foram portadas para T-SQL; é a próxima etapa do P3 |
| Streaming (Kafka) | o portfólio é batch, que é o caso mais comum em BI e cobrança |
| Nuvem em execução | a infraestrutura é código testado sem conta; nada está no ar na AWS |
| Certificação | nenhuma ainda; PL-300 é a primeira da fila |
