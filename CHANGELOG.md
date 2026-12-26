# Mudanças

O que mudou em cada publicação, da mais nova para a mais antiga.

## 25/12/2026

### Novo

- Página inicial com visual novo: figuras de blocos que mudam conforme a área, um caso para resolver, telas dos projetos, experiência, segurança e contato.

### Mudou

- A vitrine dos projetos de dados passou para `/dados`, com os mesmos números e links.
- O cabeçalho do site aceita script só da própria origem, para a página inicial. As páginas de dados seguem sem script.

## 24/12/2026

### Novo

- Pilha local de observabilidade dos pipelines, com Prometheus e Grafana, conferida no CI com `observabilidade/fumaca.sh`.
- Figura de resultado no README de cada projeto, gerada da mesma fonte do site.
- Segurança em esteira própria: segredos e autoria no histórico, OSV-Scanner e `pip-audit`, Semgrep e Bandit, e CodeQL, a cada mudança e toda semana.
- Teste dinâmico do site com o OWASP ZAP, toda semana.
- O site manda `Cross-Origin-Embedder-Policy`, o único aviso que restava na varredura do ZAP.
- Site com favicon em todos os formatos, imagem de compartilhamento, página 404, mapa do site, seção de método e limites e espaçamento revisto no celular.
- `AMBIENTES.md`: como a homologação (`develop`) vira produção (`main`).

## 05/12/2026

- Primeira publicação em repositório próprio.
