# Observabilidade do portfólio

Todo projeto é medido, e não só o que tem API. Serviço tem requisição; pipeline
e modelo têm execução.

## O que cada projeto emite

| Projeto | Comando medido | Log JSON | Métricas |
| --- | --- | --- | --- |
| MIS de Recuperação de Crédito | `executar` | id da execução em toda linha | linhas lidas, gravadas e rejeitadas por motivo |
| Relatório Gerencial em Excel | `fechar` | idem | linhas lidas e rejeitadas por data e valor |
| SQL Analítico | `rodar` | idem | linhas devolvidas |
| Analytics Engineering | `construir` | idem | nós e avisos do dbt |
| Propensão a Pagamento | `treinar`, `monitorar` e a API | idem; a API ainda leva `trace_id` | linhas de treino, validação e teste; variáveis em alerta de drift; API com RED e prioridade |
| Teste A/B de Mensagens | `analisar` | idem | pessoas no experimento |
| Energia Solar | `analisar` | idem | linhas lidas e horas da série |
| Mercado de Dados | `analisar` | idem | respondentes |
| Orquestração com Dagster | cada asset (`carteira_cobranca`, `modelo_propensao`, `warehouse_ecommerce`) | idem; o Dagster guarda também os metadados de cada materialização | linhas de modelagem e nós do dbt |
| Assistente com RAG | `avaliar` | idem; a pergunta nunca vai para o log | trechos indexados |
| Robô de Conciliação | `demonstrar`, `rodar` | idem; o log de evidência leva o id do item e o motivo, nunca o valor | itens por estado (feito, erro de negócio, erro de sistema) |

Toda execução grava, na pasta `PIPELINE_METRICAS_DIR` (padrão `metricas/`):

- `<projeto>_<etapa>.prom`: duração, linhas por tipo, rejeitadas por motivo e o
  fim da última execução com o status;
- `<projeto>_<etapa>_sucesso.prom`: o fim do último **sucesso**, num arquivo à
  parte para a falha seguinte não apagar essa data.

O módulo é `biblioteca-comum/src/shared/execucao.py`. Log em JSON com
`LOG_JSON=1`.

## Subir localmente

```bash
# gravar as métricas de um projeto numa pasta (rodar no repositório dele)
PIPELINE_METRICAS_DIR=/tmp/metricas uv run python -m mis_credito executar

# neste repositório: painel em http://localhost:3001 e Prometheus em http://localhost:9091
PIPELINE_METRICAS_DIR=/tmp/metricas docker compose -f observabilidade/docker-compose.yml up -d
```

## Alertas

Regras em [`regras/`](regras/), checadas e testadas no CI com
`promtool test rules teste-regras.yml`. O mesmo job sobe a pilha com
[`fumaca.sh`](fumaca.sh) e confere que o alerta dispara.

### Pipeline não rodou

`time() - pipeline_ultimo_sucesso_timestamp_segundos > 26h`. É o alerta mais
importante de dados: pipeline parado não dá erro, só deixa o painel com número
velho.

1. Ver se a execução começou (log com `execução iniciada` do projeto).
2. Se não começou, é o agendador: o cron ou o orquestrador parou.
3. Se começou e não terminou, ver o último log com o id da execução.

### Pipeline falhou

A última execução tem status `falha` e é mais nova que o último sucesso.

1. Filtrar o log pelo id da execução: a linha `execução falhou` traz duração e
   contagens até o ponto da falha.
2. Rodar de novo só depois de entender a causa: as camadas são idempotentes, e
   repetir não duplica.

### Rejeição alta

Mais de 5% das linhas lidas rejeitadas. Quase sempre é a origem que mudou
(coluna nova, formato de data, domínio novo). Ver o motivo com mais linhas em
`pipeline_linhas_rejeitadas` e conversar com quem produz o dado antes de afrouxar
a regra.

## SLO da API

A API de propensão tem pilha, painel e regras de SLO próprios, no repositório
dela. Ver [`docs/operacao.md`](https://github.com/CamilaRaimundo/Propensao-a-Pagamento/blob/main/docs/operacao.md).
