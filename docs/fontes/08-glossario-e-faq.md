# Glossário e FAQ

## Glossário
- **Unespão:** lanchonete fictícia do tema do grupo.
- **Documento:** arquivo-fonte (PDF/HTML) cadastrado pelo gestor.
- **Trecho:** pedaço de um documento, com ordem e texto; é a unidade de busca.
- **Retriever:** componente que recupera trechos relevantes (e aparece como ator no diagrama).
- **LLM / Serviço de IA:** modelo de linguagem externo que gera a resposta.
- **Fonte:** ligação entre uma Resposta e um Trecho citado (relevância + posição).
- **Pergunta sem resposta:** pergunta para a qual não havia trecho relevante; fica marcada.
- **Situação do documento:** estado do processamento; vira bloqueado após 3 falhas.
- **Dublê (LLMFalsa):** substituto da LLM nos testes.
- **Copiloto:** assistente de IA usado para gerar código.

## FAQ
**O chat já responde?** Não. A página está desabilitada; a pergunta e a busca entram na aula 8.

**Preciso de login para perguntar?** Não. Só o gestor entra no painel (com senha).

**Quando uma conversa termina?** Após 30 minutos sem mensagens.

**O que acontece se o documento falhar ao processar?** Pode ser reprocessado; após 3 falhas fica bloqueado, guardando o motivo da última.

**Posso usar PDF escaneado?** Não, não há OCR.

**Posso editar os testes do professor?** Não. Os do grupo vão em `tests/grupo/`.

**Onde fica o banco?** Caminho em `CHATBOT_DB` (padrão `chatbot.db`); testes usam um banco temporário.

**Posso gerar diagramas com IA?** Não, a regra 1 proíbe.

**Como a resposta cita fontes?** Cada resposta liga-se a trechos via Fonte, com relevância e posição.
