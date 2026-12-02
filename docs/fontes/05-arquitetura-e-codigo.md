# Arquitetura e código atual

## app/main.py
- `criar_app(caminho_banco: str | None = None) -> FastAPI` monta a aplicação.
  - Guarda `app.state.caminho_banco` = argumento, ou variável de ambiente `CHATBOT_DB`, ou `"chatbot.db"`.
  - O caminho é parâmetro para que os testes usem um banco temporário e nunca toquem no banco real.
- Rotas:
  - `GET /` devolve `app/pagina.html` (HTMLResponse).
  - `GET /saude` devolve `{"status": "ok"}`.
- `app = criar_app()` é a instância usada pelo Uvicorn: `app.main:app`.

## app/pagina.html
Página estática em pt-BR com título "Assistente de dúvidas", área `#conversa`, formulário com campo e botão desabilitados e aviso de que a busca entra na aula 8. O teste de fumaça exige o texto "Assistente de dúvidas" na página.

## Dependências (requirements.txt)
`fastapi>=0.115`, `uvicorn>=0.30`, `pytest>=8.0`, `httpx2` e `httpx>=0.27` (versões novas do FastAPI usam httpx2; as antigas, httpx).

## Configuração (pyproject.toml)
Python >= 3.12; pytest com `testpaths=["tests"]`, `pythonpath=["."]` e `--import-mode=importlib` (permite arquivos de teste com o mesmo nome em pastas diferentes).

## Segredos
Senhas e chaves só no `.env` (fora do Git). O README cita `.env.exemplo`, que **não existe** no repositório.

## Roteiro por aula (inferido do repo)
- Aula 5: casos de uso e classes de análise.
- Aula 6: ingestão de documentos (pasta de testes `aula06_ingestao`).
- Aula 7: arquitetura (`aula07_arquitetura`); a partir daqui o CI confere os testes do professor.
- Aula 8: pergunta e busca.
- Aula 10: interface definitiva da LLM.
- Diagramas por módulo: estados, classes de projeto, pacotes, sequência, implantação, atividades.

## Pontos ainda em aberto
Estratégia de busca (retriever), divisão em trechos, contrato da LLM (hoje só o dublê com `gerar(prompt) -> str`), autenticação do gestor, esquema do banco.
