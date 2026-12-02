# Visão geral do projeto

**Nome:** chatbot-cafecomleite (título na API: "Assistente de dúvidas")
**Contexto:** disciplina Projeto e Implementação de Sistemas, Unesp. Construído um módulo por aula, a partir da aula 6.
**Tema do grupo:** o "Unespão", uma lanchonete fictícia. Assuntos: cardápio, montagem de lanche, entrega, promoções e alergênicos.

## O que o sistema faz
Chatbot que responde perguntas sobre os documentos do tema, **sempre citando as fontes** (trechos usados). Quando não encontra a informação, avisa e marca a pergunta como "sem resposta", para o gestor descobrir qual documento falta.

## Perfis
- **Cliente:** usa o chat sem login.
- **Gestor de conteúdo:** entra no painel com senha e gerencia os documentos.
- **Serviço de IA (LLM):** externo, gera a resposta.

## Estado atual do repositório (esqueleto)
- Só existem a API FastAPI com `GET /` (página de chat) e `GET /saude`.
- A página de chat está **desabilitada** (campo e botão `disabled`); a pergunta e a busca entram na **aula 8**.
- Ainda não há banco, ingestão, busca, LLM, login nem painel.
- Não há documentos em `docs/fontes/` (a pasta só tem README).

## Tecnologia
Python >= 3.12, FastAPI, Uvicorn, SQLite (caminho configurável), pytest, httpx.

## Estrutura de pastas
| Pasta/arquivo | Conteúdo |
|---|---|
| `app/main.py` | `criar_app()` e instância `app` |
| `app/pagina.html` | página de chat (HTML puro) |
| `tests/` | conftest, teste de fumaça, `modulos/` (professor) e `grupo/` |
| `docs/modelo/` | diagramas UML (.drawio e .png) |
| `docs/fontes/` | documentos do tema (3 a 8; PDF com texto ou HTML salvo) |
| `docs/Instructions.md` | cenário, casos de uso e classes de análise |

## Como rodar
```
py -m venv .venv --prompt chatbot
.venv\Scripts\activate
py -m pip install -r requirements.txt
py -m pytest
py -m uvicorn app.main:app --reload
```
Chat: http://127.0.0.1:8000 · API: http://127.0.0.1:8000/docs
Se o PowerShell bloquear o `activate`: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.
