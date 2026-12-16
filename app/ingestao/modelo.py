"""Modelo da ingestão: o Documento e a máquina de estados dele.

Cada seta do diagrama de estados (docs/modelo/estados-documento.md) vira um
método aqui. Uma seta que não existe no diagrama vira TransicaoInvalidaError.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

LIMITE_DE_TENTATIVAS = 3


class Situacao(str, Enum):
    """As 6 situações do contrato. O valor é o texto que a API devolve."""

    ENVIADO = "enviado"
    EXTRAINDO_TEXTO = "extraindo_texto"
    FRAGMENTANDO = "fragmentando"
    GERANDO_EMBEDDINGS = "gerando_embeddings"
    DISPONIVEL = "disponivel"
    FALHA = "falha"


# Caminho feliz, na ordem do diagrama: cada situação e a seguinte.
PROXIMA = {
    Situacao.EXTRAINDO_TEXTO: Situacao.FRAGMENTANDO,
    Situacao.FRAGMENTANDO: Situacao.GERANDO_EMBEDDINGS,
    Situacao.GERANDO_EMBEDDINGS: Situacao.DISPONIVEL,
}

# Etapas de processamento: de qualquer uma delas o documento pode falhar.
EM_PROCESSAMENTO = set(PROXIMA)


class TransicaoInvalidaError(Exception):
    """Pediram uma mudança de situação que o diagrama de estados não tem."""


@dataclass
class Trecho:
    ordem: int
    texto: str


@dataclass
class Tentativa:
    data_hora: datetime
    resultado: str = "em andamento"  # "em andamento", "sucesso" ou "falha"
    motivo_falha: str | None = None


@dataclass
class Documento:
    titulo: str
    tipo: str  # "pdf" ou "html"
    caminho: str = ""
    id: int | None = None
    situacao: Situacao = Situacao.ENVIADO
    trechos: list[Trecho] = field(default_factory=list)
    tentativas: list[Tentativa] = field(default_factory=list)

    @property
    def motivo_falha(self) -> str | None:
        """Motivo da última tentativa, se ela falhou."""
        return self.tentativas[-1].motivo_falha if self.tentativas else None

    # TODO 1 — iniciar e avancar: as setas do caminho feliz do diagrama de estados.
    # Por quê: a regra de "o que pode acontecer e em que ordem" fica num lugar só.
    # iniciar: só a partir de ENVIADO; registra uma Tentativa nova e vai para EXTRAINDO_TEXTO.
    # avancar(nova): só para a próxima etapa (use PROXIMA); ao chegar a DISPONIVEL,
    #   a última tentativa termina com resultado "sucesso".
    # Qualquer outra mudança: raise TransicaoInvalidaError.
    def iniciar(self) -> None:
        if self.situacao != Situacao.ENVIADO:
            raise TransicaoInvalidaError(f"só documento enviado inicia (está em {self.situacao.value})")
        self.tentativas.append(Tentativa(data_hora=datetime.now()))
        self.situacao = Situacao.EXTRAINDO_TEXTO

    def avancar(self, nova: Situacao) -> None:
        if PROXIMA.get(self.situacao) != nova:
            raise TransicaoInvalidaError(f"não dá para ir de {self.situacao.value} para {nova.value}")
        self.situacao = nova
        if nova == Situacao.DISPONIVEL:
            self.tentativas[-1].resultado = "sucesso"

    # TODO 2 — falhar: a seta de qualquer etapa de processamento para FALHA.
    # Por quê: o Curador precisa ver por que um documento não ficou disponível.
    # Só de uma etapa EM_PROCESSAMENTO; vai para FALHA e a última tentativa fica
    # com resultado "falha" e o motivo. Fora disso: raise TransicaoInvalidaError.
    def falhar(self, motivo: str) -> None:
        if self.situacao not in EM_PROCESSAMENTO:
            raise TransicaoInvalidaError(f"só documento em processamento falha (está em {self.situacao.value})")
        # O Curador sempre precisa ver um motivo, mesmo se o erro veio sem mensagem.
        motivo = (motivo or "").strip() or "falha sem motivo informado"
        self.situacao = Situacao.FALHA
        self.tentativas[-1].resultado = "falha"
        self.tentativas[-1].motivo_falha = motivo

    # TODO 7 — pode_reprocessar: a guarda [tentativas com falha < 3] do diagrama.
    # Regras 1 e 3 do RF16: só documento em FALHA, e com menos de LIMITE_DE_TENTATIVAS falhas.
    def pode_reprocessar(self) -> bool:
        if self.situacao != Situacao.FALHA:
            return False
        falhas = sum(1 for tentativa in self.tentativas if tentativa.resultado == "falha")
        return falhas < LIMITE_DE_TENTATIVAS

    # TODO 8 — reenviar: a seta reprocessar, de FALHA para ENVIADO.
    # Regras 2 e 4 do RF16: limpa os trechos e mantém as tentativas antigas com o motivo;
    # a tentativa nova é criada depois pelo iniciar().
    def reenviar(self) -> None:
        if not self.pode_reprocessar():
            raise TransicaoInvalidaError(
                f"só documento em falha com menos de {LIMITE_DE_TENTATIVAS} tentativas reprocessa "
                f"(está em {self.situacao.value}, {len(self.tentativas)} tentativas)"
            )
        self.situacao = Situacao.ENVIADO
        self.trechos = []
