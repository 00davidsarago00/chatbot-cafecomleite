"""Citação da fonte (RF07): de onde veio cada parte da resposta."""

from app.pergunta.modelo import Citacao, TrechoEncontrado

# Quantos caracteres do trecho aparecem na citação.
LIMITE_RESUMO = 80


# AULA 8 — TODO 17 (Citar a fonte): a regra 5.
# Uma Citacao para cada trecho, na mesma ordem, com documento, título, ordem e texto.
# O mesmo trecho (mesmo documento e mesma ordem) aparece uma vez só.
# Nenhum trecho: lista vazia.
def citar(trechos: list[TrechoEncontrado]) -> list[Citacao]:
    citacoes = []
    vistos = set()
    for t in trechos:
        chave = (t.documento_id, t.ordem)
        if chave in vistos:
            continue
        vistos.add(chave)
        citacoes.append(Citacao(t.documento_id, t.titulo, t.ordem, t.texto))
    return citacoes


# AULA 8 — TODO 18 (Citar a fonte): como a citação aparece para o Usuário.
# Formato:  receitas.pdf, trecho 3: "começo do texto…"
# O começo do texto tem no máximo LIMITE_RESUMO caracteres e não corta palavra;
# se o texto foi cortado, termina com "…". Texto curto aparece inteiro, sem "…".
def formatar(citacao: Citacao) -> str:
    texto = " ".join(citacao.texto.split())
    if len(texto) > LIMITE_RESUMO:
        corte = texto[:LIMITE_RESUMO]
        if texto[LIMITE_RESUMO] != " " and " " in corte:
            corte = corte.rsplit(" ", 1)[0]  # não deixa meia palavra no fim
        texto = corte.rstrip() + "…"
    return f'{citacao.titulo}, trecho {citacao.ordem}: "{texto}"'

