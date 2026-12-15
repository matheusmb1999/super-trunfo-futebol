# ------------------------------------------------------------------- #
# Super Trunfo Futebol: Regras do sistema, sorteio, limites e placar  #
# ------------------------------------------------------------------- #

# 'random' faz sorteios e escolhas aleatórias
# 'field' é usado para configurar um atributo específico de uma dataclass
import random
from dataclasses import dataclass, field

from models import LIMITE_USOS_CARTA, Atributo, Clube

@dataclass
class PlacarJogo:
    """Controla o placar geral acumulado ao longo de todas as batalhas"""

    titulos_jogador: int = 0   # Quantas batalhas o jogador venceu
    titulos_maquina: int = 0   # Quantas batalhas a máquina venceu
    empates_batalha: int = 0   # Quantas batalhas terminaram empatadas
    batalhas_jogadas: int = 0  # Total de batalhas concluídas

    def registrar_batalha(self, vencedor: str) -> None:
        """Atualiza o placar geral ao final de uma batalha"""
        # Incrementa o total de batalhas jogadas
        self.batalhas_jogadas += 1

        # Soma 1 no contador correspondente ao resultado da batalha
        if vencedor == "jogador":
            self.titulos_jogador += 1
        elif vencedor == "maquina":
            self.titulos_maquina += 1
        else:
            self.empates_batalha += 1


@dataclass
class EstadoBatalha:
    """Guarda o estado de uma única batalha (cartas sorteadas, usos e pontuação)"""

    # Cada lado recebe exatamente 2 cartas
    cartas_jogador: tuple[Clube, Clube]
    cartas_maquina: tuple[Clube, Clube]

    # Contadores de quantas vezes cada carta (índice 0 e 1) já foi usada
    # default_factory com lambda cria uma lista nova [0, 0] para cada batalha
    usos_jogador: list[int] = field(default_factory=lambda: [0, 0])
    usos_maquina: list[int] = field(default_factory=lambda: [0, 0])

    # Pontos conquistados nas rodadas dentro desta batalha
    pontos_jogador: int = 0
    pontos_maquina: int = 0

    def usos_restantes_jogador(self, indice: int) -> int:
        """Retorna quantas vezes o jogador ainda pode usar a carta do índice informado (0 ou 1)"""
        return LIMITE_USOS_CARTA - self.usos_jogador[indice]

    def carta_disponivel_jogador(self, indice: int) -> bool:
        """Verifica se a carta do jogador (0 ou 1) ainda está abaixo do limite de usos"""
        return self.usos_jogador[indice] < LIMITE_USOS_CARTA

    def escolher_carta_maquina(self, atributo: Atributo) -> int:
        """Decide qual carta (índice 0 ou 1) a máquina vai jogar para o atributo da rodada"""
        # Filtra quais das 2 cartas da máquina ainda têm usos disponíveis
        disponiveis = [
            i for i in range(2) if self.usos_maquina[i] < LIMITE_USOS_CARTA
        ]

        # Se apenas uma carta ainda estiver disponível, a máquina é obrigada a usá-la
        if len(disponiveis) == 1:
            return disponiveis[0]

        # Consulta o valor do atributo escolhido nas duas cartas da máquina
        val0 = self.cartas_maquina[0].valor_atributo(atributo.chave)
        val1 = self.cartas_maquina[1].valor_atributo(atributo.chave)

        # Se os valores forem diferentes, escolhe a carta mais forte para esse atributo
        if val0 != val1:
            if atributo.menor_vence:
                # Para atributos em que o menor vence (rebaixamentos), escolhe o menor valor
                return 0 if val0 < val1 else 1
            # Caso padrão: escolhe a carta com o maior valor
            return 0 if val0 > val1 else 1

        # Se as duas cartas tiverem o mesmo valor, escolhe aleatoriamente entre 0 e 1
        return random.choice([0, 1])

    def jogar_rodada(self, indice_jogador: int, atributo: Atributo) -> str:
        """Executa uma rodada completa: valida a jogada, compara os atributos e atualiza pontos"""
        # Validações da escolha do jogador (índice válido e carta dentro do limite de usos)
        if indice_jogador not in (0, 1):
            raise ValueError("Índice de carta inválido!")
        if not self.carta_disponivel_jogador(indice_jogador):
            raise ValueError("Esta carta já atingiu o limite de usos na batalha!")

        # A máquina escolhe a melhor carta disponível para responder ao atributo da rodada
        indice_maquina = self.escolher_carta_maquina(atributo)

        # Contabiliza mais 1 uso para a carta escolhida por cada lado
        self.usos_jogador[indice_jogador] += 1
        self.usos_maquina[indice_maquina] += 1

        # Obtém o valor numérico do atributo disputado em cada carta
        val_jogador = self.cartas_jogador[indice_jogador].valor_atributo(atributo.chave)
        val_maquina = self.cartas_maquina[indice_maquina].valor_atributo(atributo.chave)

        # Se os valores forem iguais, ninguém pontua e a rodada empata
        if val_jogador == val_maquina:
            return "empate"

        # Operador ternário que decide qual comparação será feita dependendo do atributo da rodada
        # Se jogador_venceu der False, a máquina venceu a rodada
        jogador_venceu = (
            val_jogador < val_maquina
            if atributo.menor_vence
            else val_jogador > val_maquina
        )

        # Soma 1 ponto para quem venceu a rodada e retorna o resultado
        if jogador_venceu:
            self.pontos_jogador += 1
            return "jogador"

        self.pontos_maquina += 1
        return "maquina"

    def vencedor_batalha(self) -> str:
        """Determina quem venceu a batalha comparando os pontos acumulados nas rodadas"""
        if self.pontos_jogador > self.pontos_maquina:
            return "jogador"
        if self.pontos_maquina > self.pontos_jogador:
            return "maquina"
        return "empate"


def sortear_batalha(clubes: list[Clube]) -> EstadoBatalha:
    """Sorteia 4 clubes distintos (2 para o jogador e 2 para a máquina) e cria uma nova batalha"""
    # random.sample garante 4 clubes diferentes, sem repetição
    sorteados = random.sample(clubes, 4)
    return EstadoBatalha(
        cartas_jogador=(sorteados[0], sorteados[1]),
        cartas_maquina=(sorteados[2], sorteados[3]),
    )