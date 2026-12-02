# Casos de uso

Fontes: `docs/Instructions.md` e `docs/modelo/Diagrama de Casos de Uso.drawio.png`.

## Atores
| Ator | Observação |
|---|---|
| Cliente | usa o chat |
| Gestor de conteúdo | painel administrativo |
| Serviço de IA | externo; no diagrama aparece como **LLM_client** |
| Retriever | aparece **só no diagrama** (liga a Processar documento, Recuperar trechos e Avisar que não encontrou); no texto esses três são "internos" |

## Casos de uso
| # | Caso de uso | Ator |
|---|---|---|
| 1 | Abrir atendimento | Cliente |
| 2 | Perguntar ao Unespão | Cliente |
| 3 | Avaliar resposta | Cliente |
| 4 | Entrar no painel | Gestor |
| 5 | Cadastrar documento | Gestor |
| 6 | Acompanhar documentos | Gestor |
| 7 | Excluir documento | Gestor |
| 8 | Revisar perguntas sem resposta | Gestor |
| 9 | Processar documento | interno (Retriever no diagrama) |
| 10 | Recuperar trechos relevantes | interno (Retriever) |
| 11 | Gerar resposta com fontes | Serviço de IA / LLM_client |
| 12 | Avisar que não encontrou | interno (Retriever) |

## Relações
- Perguntar ao Unespão «include» Recuperar trechos relevantes.
- Perguntar ao Unespão «include» Gerar resposta com fontes.
- Cadastrar documento «include» Processar documento.
- Reprocessar documento «include» Processar documento (**só no texto**; não está na tabela nem no diagrama).
- Avisar que não encontrou «extend» Perguntar ao Unespão, condição [nenhum trecho relevante].

## Divergências a resolver
- O texto diz "13 casos", mas a tabela lista 12 (falta Reprocessar documento).
- O diagrama não tem Reprocessar documento.
- O texto numera "Revisar perguntas sem resposta" como 8 e depois cita "caso de uso 9" para ele; vale o número 8 da tabela.
- Dúvida do professor: os passos internos passam no "teste rápido" (o ator ficaria satisfeito só com esse caso)? Alternativa: fundi-los e usar a vaga para "Consultar histórico da conversa". O limite é de 9 a 13 casos.
