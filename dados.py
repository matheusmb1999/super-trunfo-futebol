# ---------------------------------------- #
# Super Trunfo Futebol: Leitura de dados   #
# ---------------------------------------- #

import csv
from pathlib import Path

from models import MINIMO_CLUBES, Clube

# Campos numéricos do CSV que serão convertidos para 'int' ao montar cada Clube
CAMPOS_NUMERICOS = (
    "mundial",
    "libertadores",
    "brasileirao",
    "copa_brasil",
    "estadual",
    "rebaixamento",
)

# Caminho padrão do arquivo CSV de onde as cartas serão carregadas
CAMINHO_PADRAO_CSV = Path(__file__).parent / "clubes.csv"


def carregar_clubes(caminho: Path = CAMINHO_PADRAO_CSV) -> list[Clube]:
    """Lê o arquivo CSV e retorna a lista de clubes para o jogo."""
    # Lista que guarda as cartas (objetos da classe Clube de 'models.py')
    clubes: list[Clube] = []

    # Abre o arquivo CSV e lê cada linha como dicionário (cabeçalho -> valor)
    with caminho.open(mode="r", encoding="utf-8-sig", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            # Ignora linhas totalmente em branco no CSV
            if not any((valor or "").strip() for valor in linha.values()):
                continue

            # Extrai o nome do clube da linha atual
            nome = (linha["nome"] or "").strip()
            # Impede de cadastrar uma carta sem nome
            if not nome:
                raise ValueError("Existe um clube sem nome no CSV.")

            # Converte os campos numéricos para inteiro e cria o objeto Clube
            # **valores_numericos serve para desempacotar o dicionário 'valores_numericos' em argumentos nomeados para a classe Clube
            valores_numericos = {
                campo: int((linha[campo] or "").strip())
                for campo in CAMPOS_NUMERICOS
            }
            clubes.append(Clube(nome=nome, **valores_numericos))

    # Garante que há clubes suficientes para a partida poder começar
    if len(clubes) < MINIMO_CLUBES:
        raise ValueError(
            f"São necessários pelo menos {MINIMO_CLUBES} clubes para iniciar o jogo (encontrados: {len(clubes)})."
        )

    # Entrega a lista final de clubes pronta para a partida
    return clubes