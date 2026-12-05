# Portfólio de BI e ciência de dados

Onze projetos, do SQL ao modelo em produção na nuvem, cada um no seu
repositório, com site próprio, testes, guia de estudo e os números que ele
mediu de verdade. Seis na trilha de BI, cinco na de ciência de dados.

**Site:** [camila-raimundo.vercel.app](https://camila-raimundo.vercel.app) ·
Camila Pereira Raimundo ·
[LinkedIn](https://www.linkedin.com/in/camila-pereira-raimundo) ·
[GitHub](https://github.com/CamilaRaimundo)

## Os projetos

### Trilha de BI

| | Projeto | Pergunta | Dado | Destaque medido | Site |
| --- | --- | --- | --- | --- | --- |
| P1 | [MIS de recuperação de crédito](https://github.com/CamilaRaimundo/p1-mis-recuperacao-credito) | quanto a carteira recupera e onde o funil perde gente | simulado | Power BI em PBIP com RLS; 18,0% recuperado em 90 dias | [abrir](https://camila-raimundo-p1.vercel.app) |
| P2 | [Relatório gerencial em Excel](https://github.com/CamilaRaimundo/p2-relatorio-gerencial-excel) | como fechar o mês quando cada arquivo chega de um jeito | simulado | Power Query conferido contra referência em Python | [abrir](https://camila-raimundo-p2.vercel.app) |
| P3 | [SQL analítico na Olist](https://github.com/CamilaRaimundo/p3-sql-analitico-ecommerce) | o que o SQL responde e quando índice ajuda | simulado | 25 consultas em PostgreSQL e T-SQL, testadas nos dois bancos; índice 25,2x mais rápido na consulta pontual, nada nas de agregação | [abrir](https://camila-raimundo-p3.vercel.app) |
| P4 | [Analytics engineering com dbt](https://github.com/CamilaRaimundo/p4-analytics-engineering-dbt) | como virar SQL em warehouse confiável | simulado | 92 nós do dbt, contrato, incremental e SCD2 | [abrir](https://camila-raimundo-p4.vercel.app) |
| P9 | [Orquestração com Dagster](https://github.com/CamilaRaimundo/p9-orquestracao-dagster) | quem roda o quê, em que ordem, e o que acontece com dado ruim | simulado | checagem bloqueante medida: com o limite zerado, o modelo não roda e o warehouse segue | [abrir](https://camila-raimundo-p9.vercel.app) |
| P11 | [Robô de conciliação (RPA)](https://github.com/CamilaRaimundo/p11-robo-conciliacao) | como baixar 2 mil pagamentos num portal instável sem duplicar | simulado | portal falhando 10% das vezes; 0 itens perdidos, conciliação bate | [abrir](https://camila-raimundo-p11.vercel.app) |

### Trilha de ciência de dados

| | Projeto | Pergunta | Dado | Destaque medido | Site |
| --- | --- | --- | --- | --- | --- |
| P5 | [Propensão a pagamento](https://github.com/CamilaRaimundo/p5-propensao-pagamento) | quem vai pagar e se o modelo ganha da regra | simulado | AUC 0,931 contra 0,872 da regra; API com chave, drift por PSI e infraestrutura na AWS | [abrir](https://camila-raimundo-p5.vercel.app) |
| P6 | [Teste A/B de mensagens](https://github.com/CamilaRaimundo/p6-teste-ab-mensagens) | qual mensagem funciona e como saber que não é sorte | simulado | SRM, CUPED, Holm; espiar todo dia leva o falso positivo de 5% a 25% | [abrir](https://camila-raimundo-p6.vercel.app) |
| P7 | [Energia solar no Nordeste](https://github.com/CamilaRaimundo/p7-previsao-energia-solar) | quanto a rede cortou e se dá para prever o dia seguinte | **real, ONS** | 27,0% da energia possível cortada; alerta que separa falha de corte; corte também em PySpark | [abrir](https://camila-raimundo-p7.vercel.app) |
| P8 | [Mercado de dados no Brasil](https://github.com/CamilaRaimundo/p8-mercado-de-dados) | quanto se ganha por cargo e se cresceu acima da inflação | **real, State of Data** | mediana por faixa com bootstrap; salário real parado desde 2021 | [abrir](https://camila-raimundo-p8.vercel.app) |
| P10 | [Assistente com citação (RAG)](https://github.com/CamilaRaimundo/p10-assistente-dados-rag) | dá para perguntar à documentação e ter resposta com fonte | **real, a documentação do portfólio** | trecho certo no top 3 em 100%; 100% de recusa fora do assunto; toda citação aponta trecho real | [abrir](https://camila-raimundo-p10.vercel.app) |

O código comum aos projetos (semente, qualidade de dado, conexões, calendário,
log e métricas) está na
[biblioteca-comum](https://github.com/CamilaRaimundo/biblioteca-comum), que
cada projeto instala do GitHub por versão.

## O que tem neste repositório

| Pasta | O que é |
| --- | --- |
| [site](site) | gerador do site: a vitrine e a página de cada projeto, sem número digitado à mão |
| [docs/vagas-e-projetos.md](docs/vagas-e-projetos.md) | o que as vagas de BI e ciência de dados pedem, e o arquivo que prova cada item |
| [observabilidade](observabilidade) | regras de alerta do Prometheus para a API do P5 e para os pipelines, testadas |

## O que vale para todos

- **Teste em tudo.** 2.210 testes rápidos nos 12 repositórios de código, mais
  os de integração com bancos reais em contêiner (8 do P1 e 101 do P3 com
  PostgreSQL, 86 do P3 com SQL Server), o `dbt build` do P4 com 92 nós, os 15
  da infraestrutura com provider simulado e os 47 do gerador do site.
- **Tipagem estrita** (`mypy --strict`) e `ruff` em todo projeto.
- **Número com origem.** Dado simulado leva o selo "Dados simulados" e
  semente fixa; dado real tem fonte, licença, data de acesso e hash do
  arquivo baixado.
- **Observabilidade.** Todo pipeline grava log JSON com id de execução e
  métricas Prometheus; a API tem métricas RED, trace e SLO com alerta por
  taxa de queima ([observabilidade](observabilidade)).
- **Guia de estudo** em cada projeto, com as perguntas de entrevista e as
  respostas que o próprio projeto sustenta.
- **Resultado ruim também aparece**: o LightGBM do P7 quase empata com a
  persistência, e o README diz isso.

## Como cada repositório trabalha

- Duas branches: `develop` (teste) e `main` (produção). A `main` só recebe
  pull request vindo da `develop`, com o CI verde. As duas são protegidas
  contra exclusão e reescrita de histórico.
- CI em todo push e pull request: lint, formato, tipos e testes com cobertura;
  gitleaks no histórico inteiro, `pip-audit` sobre o lock, Semgrep e Bandit;
  actionlint e zizmor sobre os próprios workflows. Os projetos com banco sobem
  PostgreSQL e SQL Server em contêiner; o P5 também constrói a imagem da API
  com hadolint, SBOM e Grype, e testa a infraestrutura com OpenTofu e Trivy.
- Actions fixadas por SHA, toda ferramenta baixada com hash conferido e
  permissão só de leitura. Os alertas de segurança do GitHub ficam ligados.
- Cada site sai na Vercel com a `main` como produção e a `develop` como
  prévia, sem script e com CSP, HSTS e demais cabeçalhos de segurança.

## Nuvem

A API do P5 está descrita em OpenTofu para a AWS: ECS Fargate em duas zonas,
balanceador só com TLS 1.2 e 1.3, imagem imutável por digest, segredo no
Secrets Manager, logs cifrados, alarmes de SLO e de custo, e deploy pelo
GitHub Actions por OIDC, sem chave guardada. Detalhes e risco aceito em
[p5-propensao-pagamento/infra](https://github.com/CamilaRaimundo/p5-propensao-pagamento/tree/main/infra).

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

Nenhum dado pessoal real. A API do P5 tem chave guardada só como hash, limite
de requisição, contrato fechado e log sem corpo. Download de fonte pública
aceita só a origem oficial, por https, com limite de tamanho e hash. O robô do
P11 recebe a credencial só pelo ambiente. Como reportar falha:
[SECURITY.md](SECURITY.md).

## Licença

O código está sob a [licença MIT](LICENSE). Os dados públicos usados nos
projetos seguem a licença da fonte, citada no README de cada um (a base da
Olist, por exemplo, é CC BY-NC-SA 4.0 e por isso não é versionada), e as
fontes tipográficas do site têm a licença própria em
[site/publico/fontes](site/publico/fontes).
