# Design system: Caderno de dados

> Os valores ficam só em [`src/styles/tokens.css`](src/styles/tokens.css). Este documento registra o porquê e as regras.

## 1. Visão geral

- **Produto:** site estático do portfólio de BI e ciência de dados de Camila Pereira Raimundo, com os onze projetos e o plano de carreira.
- **Quem usa:** recrutadora técnica e gestora de dados, entre 25 e 50 anos, acostumadas a painel e a planilha; também a própria Camila, revendo o que vai explicar em entrevista.
- **Onde usa:** computador no escritório, abrindo o link do currículo; celular, abrindo o link do LinkedIn. Conexão qualquer: a página não tem script e pesa menos de 100 KB sem as fontes.
- **Tarefa principal:** entender em um minuto o que cada projeto mediu e abrir o código no GitHub.
- **É:** exato, legível, anotado. **Não é:** vitrine de efeito, painel escuro de usina, currículo genérico.
- **Princípios:**
  1. Número com fonte: todo número vem do resultado do projeto e diz se o dado é simulado ou real.
  2. O achado é anotado, como no caderno: uma frase em tinta azul.
  3. Ler primeiro: legibilidade vence estilo em toda decisão de tipo e cor.
  4. Funciona sem script, em qualquer largura a partir de 320px.

## 2. De onde vem o visual

- **Referência física ou cultural:** o caderno de medição em papel milimetrado da iniciação científica em energia solar, onde a medida é anotada à mão, o gráfico é riscado sobre a quadrícula e a caneta azul circula o ponto que importa.
- **Assinatura:** o gráfico de cada projeto desenhado sobre a quadrícula de 1 e 5 mm, com a série do achado em tinta azul e a anotação ao pé.
- **Ficou de fora, de propósito:** grade de cartões iguais (o projeto é uma entrada de caderno, separada por linha); número gigante abrindo a página; fundo creme com serifada; fundo quase preto com acento neon e o painel de usina, que seria o óbvio para o Energia Solar; gradiente; ícone e emoji.

Três direções foram consideradas:

| Direção | Origem | Decisão |
| --- | --- | --- |
| Caderno de medição em papel milimetrado | iniciação científica e o hábito de conferir conta no papel | **escolhida** |
| Formulário contínuo zebrado | relatório impresso de cobrança | recusada: nostalgia que atrapalha a leitura no celular |
| Painel de instrumento de usina | o projeto de energia | recusada: é o clichê do fundo escuro com um acento |

| Ativo | Origem | Situação |
| --- | --- | --- |
| Logo | não há; o nome em texto | oficial |
| Cores | derivadas do papel milimetrado e da caneta esferográfica azul | provisório até a aprovação da Camila |
| Fontes | Atkinson Hyperlegible Next e IBM Plex Mono, OFL 1.1 | oficial |
| Fotos | nenhuma | não se aplica |

## 3. Cores

| Token | De onde vem | Para que serve | Nunca usar para |
| --- | --- | --- | --- |
| `primary`, `primary-text` | tinta de caneta azul | o achado no gráfico, link, ação principal | status, decoração |
| `bg`, `surface` | folha do caderno, branco frio levemente verde; grafite no escuro | página e gráfico | texto |
| `serie-base` | grafite do lápis | série de comparação no gráfico | o achado |
| `grade-fina`, `grade-grossa` | quadrícula de 1 e 5 mm | fundo do gráfico | texto e dado |
| `success`, `warning`, `danger`, `info` | convenção | status, sempre com texto | decoração |

- Combinações aprovadas: [`src/styles/contraste.json`](src/styles/contraste.json), 62 pares, todos acima do mínimo.
- Temas: claro e escuro, pela preferência do sistema, sem botão (não há script). O escuro é grafite, não preto.

## 4. Tipografia

| Papel | Família | Uso |
| --- | --- | --- |
| Título de página | Atkinson Hyperlegible Next 700 | o nome, um por página |
| Título de seção | Atkinson Hyperlegible Next 700 | trilha e projeto |
| Corpo | Atkinson Hyperlegible Next 400 | leitura |
| Rótulo e anotação | IBM Plex Mono 400 e 500 | código do projeto, número, anotação do achado, texto do gráfico |
| Número | IBM Plex Mono com `tabular-nums lining-nums` | indicador e tabela |

Por que essas fontes: a Atkinson foi desenhada para legibilidade com baixa visão e separa letras parecidas (I, l, 1), o que importa numa página cheia de número; a Plex Mono lembra a anotação técnica do caderno e alinha os algarismos. Licença SIL OFL 1.1, com o texto ao lado dos arquivos. Servidas do próprio domínio.

## 5. Layout e espaçamento

- Escala de 4px. Densidade confortável: é página de leitura.
- Computador: índice em três colunas e cada projeto com texto e gráfico lado a lado a partir de 60rem. Celular: uma coluna; o gráfico rola dentro da própria área a partir de 400px para o texto dele nunca cair abaixo de 12px, com a tabela dos mesmos números logo abaixo.
- Larguras conferidas: 320, 390 e 1440px.

## 6. Forma e profundidade

- Cantos de 4px, quase retos, como régua.
- Planos separados por linha (`border`, `border-strong`), nunca por sombra.
- Ícones: nenhum.

## 7. Movimento

- Nenhuma animação. Só a mudança de cor no foco e no passar do mouse. `prefers-reduced-motion` é respeitado.

## 8. Voz e conteúdo

| Situação | Assim | Assim não |
| --- | --- | --- |
| Botão | Ver os projetos no GitHub | Saiba mais |
| Número | 0,931 de AUC, contra 0,872 da regra | Modelo de alta performance |
| Resultado ruim | 5,1% de ganho sobre a persistência, sem previsão do tempo | (omitir) |

Glossário: "dados simulados" e "dados reais", sempre com a fonte; "achado" para a frase anotada.

## 9. Componentes

| Componente | Variantes | Estados | Onde aparece |
| --- | --- | --- | --- |
| Botão | principal | padrão, hover, foco | topo |
| Link | texto | padrão, hover, foco, visitado | topo, projetos |
| Selo de dado | simulados, reais | padrão | projetos |
| Lista de números | 3 itens | padrão | projetos |
| Gráfico na quadrícula | barras, linhas, pontos com intervalo, colunas | padrão; tabela alternativa aberta e fechada | projetos |
| Tabela | simples, com legenda | padrão, rolagem horizontal | gráficos, carreira |

## 10. Telas e fluxos

| Tela | Pergunta que responde | Ação principal | Perfil | Celular |
| --- | --- | --- | --- | --- |
| Página única | o que ela fez, o que mediu e para onde vai | Ver os projetos no GitHub | público | sim, mesma página em uma coluna |

Estados que não se aplicam: vazio, erro e sem permissão. A página é estática; se um resultado de projeto faltar, a construção falha antes de publicar.

## 11. Faça e não faça

- Faça: tirar todo número do resultado do projeto; dizer a origem do dado; anotar o achado em uma frase.
- Não faça: digitar número no HTML; usar cor fora dos tokens; esconder resultado ruim; adicionar script.

## 12. Decisões e pendências

| Data | Decisão ou pendência | Motivo | Confirmar com |
| --- | --- | --- | --- |
| 23/11/2026 | Direção "caderno de medição" escolhida entre três | origem no próprio trabalho dela | Camila |
| 23/11/2026 | Site sem script, gerado em Python | CSP fechada, leve, e o número vem do JSON | |
| 23/11/2026 | Links apontam para github.com/CamilaRaimundo/portfolio-dados, que ainda não existe | publicação depende dela | Camila |
| 23/11/2026 | Publicação na Vercel ainda não feita | depende da conta dela | Camila |
