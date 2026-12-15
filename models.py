# ----------------------------------------------- #
# Super Trunfo Futebol: Regras e Modelos do Jogo  #
# ----------------------------------------------- #

# 'dataclasses' cria classes focadas em armazenar dados; gera métodos automaticamente evitando repetição (__init__, __repr__, etc)
from dataclasses import dataclass

# Constantes de regras da partida
LIMITE_USOS_CARTA = 4
TITULOS_TRIPLICE_COROA = 3
MINIMO_CLUBES = 4


class SairDoJogo(Exception):
    """Exceção personalizada para encerrar o fluxo do jogo quando o jogador decide sair"""


# frozen=True torna a instância imutável após a criação
@dataclass(frozen=True)
class Atributo:
    """Representa um atributo que será usado na disputa entre cartas"""

    chave: str                 # Nome do atributo/property correspondente na classe Clube
    nome_exibicao: str         # Nome formatado para exibir ao jogador
    menor_vence: bool = False  # True quando o menor valor vence (usado em rebaixamentos)


# Tupla com todos os atributos disponíveis para disputa
# ... = N itens do tipo Atributo
ATRIBUTOS: tuple[Atributo, ...] = (
    Atributo("mundial", "Mundial"),
    Atributo("libertadores", "Libertadores"),
    Atributo("brasileirao", "Brasileirão A"),
    Atributo("copa_brasil", "Copa do Brasil"),
    Atributo("estadual", "Estadual"),
    Atributo("rebaixamento", "Rebaixamentos", menor_vence=True),
    Atributo("super_poder", "Super Poder"),
)


@dataclass(frozen=True)
class Clube:
    """Representa a carta de um clube e suas estatísticas"""

    nome: str
    mundial: int
    libertadores: int
    brasileirao: int
    copa_brasil: int
    estadual: int
    rebaixamento: int

    # '@property' transforma um método em um atributo, permitindo o uso sem parênteses
    @property
    def letra_inicial(self) -> str:
        """Retorna a primeira letra do nome do clube em maiúscula"""
        return self.nome[0].upper()

    @property
    def super_poder(self) -> int:
        """Calcula o Super Poder, cada atributo tem um peso diferente"""
        pontuacao = (
            (self.mundial * 10)
            + (self.libertadores * 8)
            + (self.brasileirao * 5)
            + (self.copa_brasil * 4)
            + (self.estadual * 1)
            - (self.rebaixamento * 3)
        )
        # Garante que a pontuação mínima seja 0 (sem valores negativos)
        return max(0, pontuacao)

    # 'getattr' acessa um atributo de um objeto usando o nome dele como texto (string)
    def valor_atributo(self, chave: str) -> int:
        """Retorna o valor de um atributo pelo nome (chave)"""
        return getattr(self, chave)