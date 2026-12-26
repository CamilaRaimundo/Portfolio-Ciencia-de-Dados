# Portfólio de Ciência de Dados

Onze projetos, do SQL ao modelo em produção na nuvem, cada um no seu
repositório, com site próprio, testes, guia de estudo e os números que ele
mediu de verdade.

**Site:** [camila-raimundo.vercel.app](https://camila-raimundo.vercel.app) · [projetos de dados](https://camila-raimundo.vercel.app/dados) ·
Camila Pereira Raimundo, Cientista de Dados ·
[LinkedIn](https://www.linkedin.com/in/camila-pereira-raimundo) ·
[GitHub](https://github.com/CamilaRaimundo)

## Os projetos

### Ciência de dados

| Projeto | Pergunta | Dado | Destaque medido | Site |
| --- | --- | --- | --- | --- |
| [Propensão a Pagamento](https://github.com/CamilaRaimundo/Propensao-a-Pagamento) | quem vai pagar e se o modelo ganha da regra | simulado | AUC 0,931 contra 0,872 da regra; API com chave, drift por PSI e infraestrutura na AWS | [abrir](https://propensao-a-pagamento.vercel.app) |
| [Teste A/B de Mensagens](https://github.com/CamilaRaimundo/Teste-AB-de-Mensagens) | qual mensagem funciona e como saber que não é sorte | simulado | SRM, CUPED, Holm; espiar todo dia leva o falso positivo de 5% a 25% | [abrir](https://teste-ab-de-mensagens.vercel.app) |
| [Previsão de Energia Solar no Nordeste](https://github.com/CamilaRaimundo/Previsao-Energia-Solar) | quanto a rede cortou e se dá para prever o dia seguinte | **real, ONS** | 27,0% da energia possível cortada; alerta que separa falha de corte; corte também em PySpark | [abrir](https://previsao-energia-solar.vercel.app) |
| [Mercado de Dados no Brasil](https://github.com/CamilaRaimundo/Mercado-de-Dados) | quanto se ganha por cargo e se cresceu acima da inflação | **real, State of Data** | mediana por faixa com bootstrap; salário real parado desde 2021 | [abrir](https://mercado-de-dados.vercel.app) |
| [Assistente de Dados com RAG](https://github.com/CamilaRaimundo/Assistente-de-Dados-RAG) | dá para perguntar à documentação e ter resposta com fonte | **real, a documentação do portfólio** | trecho certo no top 3 em 100%; 100% de recusa fora do assunto; toda citação aponta trecho real | [abrir](https://assistente-de-dados-rag.vercel.app) |

### Análise e engenharia de dados

| Projeto | Pergunta | Dado | Destaque medido | Site |
| --- | --- | --- | --- | --- |
| [MIS de Recuperação de Crédito](https://github.com/CamilaRaimundo/MIS-Recuperacao-de-Credito) | quanto a carteira recupera e onde o funil perde gente | simulado | Power BI em PBIP com RLS; 18,0% recuperado em 90 dias | [abrir](https://mis-recuperacao-de-credito.vercel.app) |
| [SQL Analítico em E-commerce](https://github.com/CamilaRaimundo/SQL-Analitico-Ecommerce) | o que o SQL responde e quando índice ajuda | simulado | 25 consultas em PostgreSQL e T-SQL, testadas nos dois bancos; índice 25,2x mais rápido na consulta pontual, nada nas de agregação | [abrir](https://sql-analitico-ecommerce.vercel.app) |
| [Analytics Engineering com dbt](https://github.com/CamilaRaimundo/Analytics-Engineering-dbt) | como virar SQL em warehouse confiável | simulado | 92 nós do dbt, contrato, incremental e SCD2 | [abrir](https://analytics-engineering-dbt.vercel.app) |
| [Orquestração com Dagster](https://github.com/CamilaRaimundo/Orquestracao-com-Dagster) | quem roda o quê, em que ordem, e o que acontece com dado ruim | simulado | checagem bloqueante medida: com o limite zerado, o modelo não roda e o warehouse segue | [abrir](https://orquestracao-com-dagster.vercel.app) |
| [Relatório Gerencial em Excel](https://github.com/CamilaRaimundo/Relatorio-Gerencial-Excel) | como fechar o mês quando cada arquivo chega de um jeito | simulado | Power Query conferido contra referência em Python | [abrir](https://relatorio-gerencial-excel.vercel.app) |
| [Robô de Conciliação (RPA)](https://github.com/CamilaRaimundo/Robo-de-Conciliacao) | como baixar 2 mil pagamentos num portal instável sem duplicar | simulado | portal falhando 10% das vezes; 0 itens perdidos, conciliação bate | [abrir](https://robo-de-conciliacao.vercel.app) |

O código comum aos projetos (semente, qualidade de dado, conexões, calendário,
log e métricas) está na
[Biblioteca Comum](https://github.com/CamilaRaimundo/Biblioteca-Comum), que
cada projeto instala do GitHub por versão.

## O que tem neste repositório

| Pasta | O que é |
| --- | --- |
| [site](site) | gerador do site: a vitrine e a página de cada projeto, sem número digitado à mão |
| [docs/vagas-e-projetos.md](docs/vagas-e-projetos.md) | o que as vagas de dados pedem, e o arquivo que prova cada item |
| [observabilidade](observabilidade) | painel no Grafana e alertas do Prometheus para os pipelines, testados com a pilha no ar |

## O que vale para todos

- **Teste em tudo.** 2.215 testes rápidos nos 12 repositórios de código, mais
  os de integração com bancos reais em contêiner (8 do MIS de Recuperação de
  Crédito e 101 do SQL Analítico com PostgreSQL, 86 do SQL Analítico com SQL
  Server), o `dbt build` com 92 nós, os 15 da infraestrutura com provider
  simulado e os 69 do gerador do site.
- **Tipagem estrita** (`mypy --strict`) e `ruff` em todo projeto.
- **Número com origem.** Dado simulado leva o selo "Dados simulados" e
  semente fixa; dado real tem fonte, licença, data de acesso e hash do
  arquivo baixado.
- **Observabilidade.** Todo pipeline grava log JSON com id de execução e
  métricas Prometheus; a API tem métricas RED, trace e SLO com alerta por
  taxa de queima ([observabilidade](observabilidade)).
- **Guia de estudo** em cada projeto, com as decisões do projeto e o porquê
  de cada uma.
- **Resultado ruim também aparece**: o LightGBM da previsão solar quase
  empata com a persistência, e o README diz isso.

## Como cada repositório trabalha

- Duas branches: `develop` (homologação) e `main` (produção). A `main` só recebe
  pull request vindo da `develop`, com o CI verde. As duas são protegidas
  contra exclusão e reescrita de histórico.
- CI em todo push e pull request: lint, formato, tipos e testes com cobertura;
  gitleaks no histórico inteiro, OSV-Scanner e `pip-audit` sobre o lock,
  Semgrep, Bandit e CodeQL;
  actionlint e zizmor sobre os próprios workflows. Os projetos com banco sobem
  PostgreSQL e SQL Server em contêiner; a API de propensão também constrói a
  imagem com hadolint, SBOM e Grype, sobe a pilha com Prometheus e Grafana,
  passa a varredura ativa do OWASP ZAP na API e testa a infraestrutura com
  OpenTofu e Trivy.
- Todo site passa pelo OWASP ZAP toda semana, em produção.
- Actions fixadas por SHA, toda ferramenta baixada com hash conferido e
  permissão só de leitura. Os alertas de segurança do GitHub ficam ligados.
- Cada site sai na Vercel, sem script inline e com CSP, HSTS e demais cabeçalhos de
  segurança.

## Nuvem

A API de propensão a pagamento está descrita em OpenTofu para a AWS: ECS
Fargate em duas zonas, balanceador só com TLS 1.2 e 1.3, imagem imutável por
digest, segredo no Secrets Manager, logs cifrados, alarmes de SLO e de custo,
e deploy pelo GitHub Actions por OIDC, sem chave guardada. Detalhes e risco
aceito em
[Propensao-a-Pagamento/infra](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/tree/main/infra).

## Como rodar o site

```bash
uv sync --all-groups
cd site
uv run python scripts/sincronizar_resultados.py   # copia os resultados da main de cada projeto
uv run python -m gerador                          # vitrine e páginas dos projetos
uv run pytest                                     # na raiz do repositório
```

Cada projeto tem no seu README os comandos próprios.

## Segurança e LGPD

Nenhum dado pessoal real. A API de propensão tem chave guardada só como hash,
limite de requisição, contrato fechado e log sem corpo. Download de fonte
pública aceita só a origem oficial, por https, com limite de tamanho e hash.
O robô de conciliação recebe a credencial só pelo ambiente. Como reportar
falha: [SECURITY.md](SECURITY.md).

## Licença

O código está sob a [licença MIT](LICENSE). Os dados públicos usados nos
projetos seguem a licença da fonte, citada no README de cada um (a base da
Olist, por exemplo, é CC BY-NC-SA 4.0 e por isso não é versionada), e as
fontes tipográficas do site têm a licença própria em
[site/publico/fontes](site/publico/fontes).
