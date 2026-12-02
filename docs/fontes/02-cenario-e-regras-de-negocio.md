# Cenário e regras de negócio

Fonte: `docs/Instructions.md`.

## Gestor de conteúdo
- Entra no painel com senha.
- Cadastra documentos do Unespão, acompanha a situação deles, reprocessa os que falharam e exclui os desatualizados.
- **Três tentativas falhas** de processamento: o documento fica **bloqueado** e o motivo da última falha é guardado.

## Cliente
- Abre atendimento **sem login**.
- Pergunta sobre cardápio, montagem de lanche, entrega e promoções.
- Pode avaliar cada resposta como **útil ou não útil**, com comentário opcional.

## Conversa
- Reúne mensagens (perguntas e respostas) **na ordem** em que ocorreram; cada mensagem tem data e hora.
- Sem mensagens por **30 minutos**, a conversa é **encerrada**.

## Fontes
- Cada resposta cita os trechos usados, com a **relevância** de cada um e a **posição** em que aparece na resposta.
- Um mesmo trecho pode ser fonte de várias respostas.

## Perguntas sem resposta
- Se o assistente avisa que não encontrou a informação (nenhum trecho relevante), a pergunta fica **marcada**.
- O gestor revisa essa lista para descobrir documentos faltantes (ex.: "faltou a tabela de alergênicos do sanduíche").

## Documentos de fonte
- De 3 a 8 documentos, PDF com texto selecionável ou HTML salvo. **Sem imagens escaneadas: não há OCR.**
- Conferir direitos autorais, principalmente se o repositório for público.

## Requisitos funcionais conhecidos
Lista oficial: `docs/requisitos.md` (cópia do professor, **ainda não está no repositório**). Só estes três foram informados até agora; os demais RF (RF01, RF04 a RF11 etc.) são desconhecidos.

| ID | Requisito | Prazo/Situação | Casos de uso ligados |
|---|---|---|---|
| RF02 | Enviar um documento (PDF ou HTML) | Hoje | 5 Cadastrar documento |
| RF03 | Extrair o texto e registrar sucesso ou falha | Hoje | 9 Processar documento (e 5, que o inclui) |
| RF12 | Usar os documentos do próprio grupo | Hoje (`docs/fontes/`) | tema do Unespão (de 3 a 8 documentos) |

### Detalhes e implicações
- **RF02:** aceitar apenas PDF e HTML. Preencher em Documento: título, tipo de arquivo, origem, enviado em, situação.
- **RF03:** extrair o texto (PDF com texto selecionável ou HTML; sem OCR) e dividir em Trechos. Registrar a **situação** (sucesso ou falha). Em falha, guardar o motivo e contar a tentativa; após 3 falhas, bloquear.
- **RF12:** os documentos devem ser do próprio grupo (cardápio, alergênicos, entrega, promoções), colocados em `docs/fontes/`, conferindo direitos autorais se o repositório for público.
- Esses requisitos correspondem ao módulo de ingestão (aula 6, testes em `tests/modulos/aula06_ingestao/`, ainda não publicados no repo).
