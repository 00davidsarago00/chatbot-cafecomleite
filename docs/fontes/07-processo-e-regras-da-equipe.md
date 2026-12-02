# Processo e regras da equipe

## Regras
1. Diagramas sem IA.
2. O copiloto (IA de código) recebe o diagrama e os testes do módulo como contexto.
3. Os testes do professor não mudam.
4. Todo pull request fecha uma história (`Fecha #N`) e é revisado por outro integrante.

## Fluxo por módulo
1. Modelar (diagrama do módulo, em `docs/modelo/`, .drawio + .png).
2. Copiar os testes do professor para `tests/modulos/`.
3. Implementar com o copiloto, usando diagrama + testes como contexto.
4. Escrever testes do grupo (`tests/grupo/`).
5. Abrir PR com `Fecha #N`; outro integrante revisa.

## Requisitos
Ver a seção "Requisitos funcionais conhecidos" em `02-cenario-e-regras-de-negocio.md` (RF02, RF03, RF12).

## Arquivos que o README menciona mas não existem ainda
- `docs/requisitos.md` (lista oficial de requisitos, cópia do professor)
- `.env.exemplo`

## Histórico do repositório (git)
Commit inicial, ajuste do nome do projeto, criação de `Instructions.md`, depois diagramas de classes e de casos de uso. Autor do repositório: 00davidsarago00.
