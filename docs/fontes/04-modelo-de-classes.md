# Modelo de classes de análise

Fontes: `docs/Instructions.md` e `docs/modelo/classe.drawio` (+ PNG).

## Classes e atributos
| Classe | Atributos |
|---|---|
| Documento | título, tipo de arquivo, origem, enviado em, situação, motivo da falha, tentativas |
| Trecho | ordem, texto |
| Conversa | início, última atividade, encerrada |
| **Mensagem** (superclasse) | texto, enviada em |
| Pergunta (herda de Mensagem) | marcada sem resposta |
| Resposta (herda de Mensagem) | encontrou informação |
| Avaliação | útil, comentário, avaliada em |
| **Fonte** (classe de associação) | relevância, posição na resposta |

## Relacionamentos
- Documento ◆ 1 — 1..* Trecho: composição, "dividido em".
- Conversa ◆ 1 — 1..* Mensagem: composição, "composta por", {ordenadas}.
- Generalização: Pergunta e Resposta herdam de Mensagem.
- Pergunta 1 — 0..1 Resposta: "respondida por".
- Resposta 1 — 0..1 Avaliação: "recebe".
- Resposta 0..* — 0..* Trecho: "cita", com **Fonte** como classe de associação.

## Por que assim
Pergunta e Resposta ficam dentro da Conversa por herdarem de Mensagem; ordem e horário ficam em um lugar só.

## Divergências do .drawio em relação ao texto
- A classe **Fonte** no diagrama mostra "marcada sem resposta" e "posição na resposta"; o correto é **relevância** e **posição na resposta**.
- O diagrama não mostra a "Pergunta 1 — 0..1 Resposta" de forma legível nos rótulos extraídos; conferir o PNG.
- Ao descobrir conceito novo do domínio, ajustar o diagrama no mesmo PR da história.
- Regra do curso: diagramas feitos **sem IA**.

## Sugestão de mapeamento para tabelas SQLite (ainda não implementado)
`documento`, `trecho` (FK documento), `conversa`, `mensagem` (FK conversa, tipo pergunta/resposta), `avaliacao` (FK resposta), `fonte` (FK resposta + trecho, relevância, posição).
