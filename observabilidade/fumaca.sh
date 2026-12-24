#!/usr/bin/env bash
# Sobe a pilha com uma execução de exemplo e confere que o número chega ao
# Prometheus, que o alerta de rejeição dispara e que o painel existe.
set -euo pipefail

aqui="$(cd "$(dirname "$0")" && pwd)"
metricas="$(mktemp -d)"
agora="$(date +%s)"
export PIPELINE_METRICAS_DIR="$metricas"

parar() {
  docker compose -f "$aqui/docker-compose.yml" down -v >/dev/null 2>&1 || true
  rm -rf "$metricas"
}
trap parar EXIT

rotulos='etapa="executar",projeto="exemplo"'
cat > "$metricas/exemplo_executar.prom" <<METRICAS
pipeline_execucao_duracao_segundos{$rotulos} 12
pipeline_ultima_execucao_timestamp_segundos{$rotulos,status="sucesso"} $agora
pipeline_ultimo_sucesso_timestamp_segundos{$rotulos} $agora
pipeline_linhas{$rotulos,tipo="lidas"} 1000
pipeline_linhas_rejeitadas{$rotulos,motivo="data_invalida"} 80
METRICAS
chmod 755 "$metricas"
chmod 644 "$metricas"/*.prom

docker compose -f "$aqui/docker-compose.yml" up -d --wait --wait-timeout 180

consultar() {
  curl -fsS --get --data-urlencode "query=$1" http://127.0.0.1:9091/api/v1/query |
    python3 -c 'import json,sys; print(len(json.load(sys.stdin)["data"]["result"]))'
}
esperar() {
  for _ in $(seq 1 45); do
    if [ "$(consultar "$2")" -gt 0 ]; then
      echo "ok    $1"
      return 0
    fi
    sleep 2
  done
  echo "FALHA $1"
  return 1
}

esperar "linhas lidas no Prometheus" 'pipeline_linhas{projeto="exemplo",tipo="lidas"} == 1000'
esperar "8% de rejeição dispara o alerta" 'ALERTS{alertname="PipelineRejeicaoAlta",projeto="exemplo",alertstate="firing"}'
curl -fsS http://127.0.0.1:3001/api/dashboards/uid/pipelines >/dev/null
echo "ok    painel publicado no Grafana"
