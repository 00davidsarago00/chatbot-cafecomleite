"""Decisão do grupo (aula 8): quais palavras a busca ignora.

Palavras como "de", "para" e "que" aparecem em quase toda frase. Se contassem,
toda pergunta acharia quase todo trecho e a ordem por palavras em comum perderia
o sentido (regra 4, RF06). Estes testes justificam a lista PALAVRAS_IGNORADAS.
"""

import pytest

from app.pergunta.busca import PALAVRAS_IGNORADAS, BuscaPalavraChave, palavras
from app.pergunta.modelo import TrechoEncontrado


class FonteFalsa:
    def __init__(self, textos):
        self.textos = textos

    def trechos_disponiveis(self):
        return [TrechoEncontrado(1, "doc.pdf", i, t) for i, t in enumerate(self.textos, start=1)]


@pytest.mark.parametrize("palavra", sorted(PALAVRAS_IGNORADAS))
def test_palavra_ignorada_sozinha_nao_acha_trecho(palavra):
    busca = BuscaPalavraChave(FonteFalsa([f"texto com {palavra} e outras coisas sobre padaria"]))

    assert busca.buscar(f"{palavra}?") == []


def test_palavra_ignorada_nao_decide_a_ordem_dos_trechos():
    busca = BuscaPalavraChave(
        FonteFalsa(
            [
                "o de da que para com em no na",  # só palavras ignoradas
                "pedido de lanche pelo totem",
            ]
        )
    )

    achados = busca.buscar("o pedido de lanche para o totem?")

    assert [t.ordem for t in achados] == [2]


def test_palavra_de_conteudo_continua_valendo():
    assert palavras("Qual o prazo de entrega?") == {"qual", "prazo", "entrega"}
