# Testes e fixtures

## Rodar
`py -m pytest`

## Quem mexe em quê
| Caminho | Dono |
|---|---|
| `tests/conftest.py`, `tests/test_sobe.py` | Professor: **não alterar** |
| `tests/modulos/` (ex.: `aula06_ingestao/`) | Professor: copiar sem mudar nada |
| `tests/grupo/` | Grupo: livre |

Os testes do módulo são o **critério de aceitação** das histórias: a história está pronta quando passam.
Aula 6: o revisor confere com `git diff --stat main -- tests/modulos tests/conftest.py tests/test_sobe.py`. Da aula 7 em diante, o CI confere.

## Fixtures (tests/conftest.py)
- `caminho_banco`: caminho de um SQLite novo e vazio em `tmp_path` (`teste.db`).
- `cliente`: `TestClient` da aplicação ligada ao banco temporário.
- `llm_falsa`: instância nova de `LLMFalsa`.
- `LLMFalsa(resposta="Resposta de teste.")`: devolve sempre o mesmo texto e registra cada prompt em `.chamadas`; método `gerar(prompt) -> str`. Nos testes **nunca** se chama a LLM real (resposta varia e gasta cota).

## Teste de fumaça (tests/test_sobe.py)
1. `GET /` retorna 200 e contém "Assistente de dúvidas".
2. `GET /saude` retorna 200 e `{"status": "ok"}`.
3. `cliente.app.state.caminho_banco == caminho_banco`.

## Testes do grupo
Escritos a partir dos critérios "Dado / Quando / Então" das histórias. Revisar cada teste do copiloto: um teste que passa sempre não prova nada; ver o teste falhar antes de confiar nele.
