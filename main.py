# ------------------------------------------------------------------------------------ #
# Super Trunfo Futebol: Controle de interface com 'rich', revelação e limpeza de tela  #
# ------------------------------------------------------------------------------------ #

# Biblioteca 'rich' usada para imprimir textos coloridos, formatados e em grade no terminal
from rich.console import Console
from rich.table import Table

from dados import carregar_clubes
from engine import EstadoBatalha, PlacarJogo, sortear_batalha
from models import (
    ATRIBUTOS,
    LIMITE_USOS_CARTA,
    TITULOS_TRIPLICE_COROA,
    Atributo,
    Clube,
    SairDoJogo,
)

# Instância global do console do 'rich' para exibir saídas e limpar a tela
console = Console()


def ler_entrada(mensagem: str) -> str:
    """Lê a entrada do usuário no terminal, disparando SairDoJogo em '0', Ctrl+C ou EOF"""
    try:
        resposta = console.input(mensagem).strip()
    except (KeyboardInterrupt, EOFError) as erro:
        # Quebra a linha para manter o terminal limpo antes de encerrar o jogo
        console.print()
        raise SairDoJogo() from erro

    # Aceita '0' como atalho para sair imediatamente da partida
    if resposta == "0":
        raise SairDoJogo()

    return resposta


def formatar_ficha_clube(clube: Clube, titulo: str, cor_titulo: str) -> str:
    """Monta a ficha (com marcação do rich) contendo todos os dados de um clube"""
    linhas = [
        f"[bold {cor_titulo}]{titulo} — {clube.nome}[/]",
        f"  Mundial: {clube.mundial}",
        f"  Libertadores: {clube.libertadores}",
        f"  Brasileirão A: {clube.brasileirao}",
        f"  Copa do Brasil: {clube.copa_brasil}",
        f"  Estadual: {clube.estadual}",
        f"  Rebaixamentos: {clube.rebaixamento}",
        f"  [bold]Super Poder: {clube.super_poder}[/]",
    ]
    # Une todas as linhas em uma única string separada por quebras de linha
    return "\n".join(linhas)


def escolher_modo_jogo() -> str:
    """Exibe o menu inicial e retorna o modo escolhido ('infinito' ou 'triplice_coroa')"""
    console.print("[bold cyan]SUPER TRUNFO — FUTEBOL BRASILEIRO[/]")
    console.print("[dim]Digite 0 a qualquer momento para sair do jogo! [/]\n")
    console.print("Escolha o modo de jogo:")
    console.print("  [bold]1[/] - Infinito")
    console.print(
        f"  [bold]2[/] - Tríplice Coroa (vence quem conquistar {TITULOS_TRIPLICE_COROA} títulos)"
    )

    # Repete até o jogador digitar uma opção válida (1, 2 ou 0 para sair)
    while True:
        escolha = ler_entrada("\n[bold]Modo (1 ou 2): [/]")
        if escolha == "1":
            return "infinito"
        if escolha == "2":
            return "triplice_coroa"
        console.print("[yellow]Opção inválida! Digite 1, 2 ou 0 para sair![/]")


def revelar_cartas_jogador(batalha: EstadoBatalha) -> None:
    """Mostra a letra inicial e revela passo a passo as 2 cartas sorteadas para o jogador"""
    console.print("\n[bold cyan]=== SORTEIO DAS SUAS CARTAS ===[/]")

    # Exibe primeiro apenas a letra inicial e revela a ficha após o Enter
    # enumerate inicia com indice = 1
    for indice, clube in enumerate(batalha.cartas_jogador, start=1):
        console.print(
            f"\nCarta {indice} — Letra sorteada: "
            f"[bold yellow]{clube.letra_inicial}[/]"
        )
        ler_entrada("[dim]Pressione Enter para revelar a carta... [/]")
        console.print(formatar_ficha_clube(clube, f"Carta {indice}", "cyan"))

    console.print(
        "\n[dim]As cartas do Computador também foram sorteadas![/]"
    )


def escolher_carta_rodada(batalha: EstadoBatalha, numero_rodada: int, atributo: Atributo) -> int:
    """Exibe o atributo da rodada, lista as cartas do jogador e retorna o índice escolhido (0 ou 1)"""
    # Destaca quando a regra do atributo é o rebaixamento (menor valor vence)
    regra = " [dim](menor valor vence)[/]" if atributo.menor_vence else ""
    console.print(
        f"\n[bold]Rodada {numero_rodada}/{len(ATRIBUTOS)} — {atributo.nome_exibicao}[/]{regra}"
    )

    # Lista as 2 cartas do jogador mostrando o valor do atributo atual e quantos usos restam
    for i, clube in enumerate(batalha.cartas_jogador):
        valor = clube.valor_atributo(atributo.chave)
        restantes = batalha.usos_restantes_jogador(i)

        if restantes > 0:
            console.print(
                f"  [bold]{i + 1}[/] - {clube.nome} | "
                f"{atributo.nome_exibicao}: [bold]{valor}[/] "
                f"[dim](usos restantes: {restantes}/{LIMITE_USOS_CARTA})[/]"
            )
        else:
            # Carta esgotada aparece apagada ([dim]) para sinalizar que não pode mais ser usada
            console.print(
                f"  [dim]{i + 1} - {clube.nome} | "
                f"{atributo.nome_exibicao}: {valor} (limite de usos atingido)[/]"
            )

    # Valida a escolha do jogador até receber uma carta existente e ainda disponível
    while True:
        escolha = ler_entrada("[bold]Escolha a carta (1 ou 2): [/]")
        if escolha not in ("1", "2"):
            console.print("[yellow]Opção inválida! Digite 1, 2 ou 0 para sair![/]")
            continue

        # Converte a opção do menu (1 ou 2) para índice de lista/tupla (0 ou 1)
        indice = int(escolha) - 1
        if not batalha.carta_disponivel_jogador(indice):
            console.print(
                f"[yellow]Essa carta já foi usada {LIMITE_USOS_CARTA} vezes nesta batalha! Escolha a outra carta![/]"
            )
            continue

        return indice


def exibir_revelacao(batalha: EstadoBatalha) -> None:
    """Exibe lado a lado as fichas das cartas do jogador e da máquina"""
    console.print("\n[bold cyan]=== CARTAS DA BATALHA ===[/]")

    # Monta o bloco com as 2 cartas do jogador
    bloco_jogador = "\n\n".join(
        formatar_ficha_clube(clube, f"Sua Carta {i}", "cyan")
        for i, clube in enumerate(batalha.cartas_jogador, start=1)
    )

    # Monta o bloco com as 2 cartas da máquina (reveladas ao fim da batalha)
    bloco_maquina = "\n\n".join(
        formatar_ficha_clube(clube, f"Carta do Computador {i}", "magenta")
        for i, clube in enumerate(batalha.cartas_maquina, start=1)
    )

    # Usa uma grade do 'rich' para alinhar jogador à esquerda e máquina à direita
    grade = Table.grid(padding=(0, 6))
    grade.add_column()
    grade.add_column()
    grade.add_row(bloco_jogador, bloco_maquina)
    console.print(grade)


def exibir_placar_jogo(placar: PlacarJogo, titulo: str = "PLACAR DO JOGO") -> None:
    """Imprime o placar acumulado de títulos (jogador, máquina e empates)"""
    console.print(f"\n[bold]{titulo}[/]")
    console.print(
        f"  [green]Jogador: {placar.titulos_jogador} título(s)[/]  |  "
        f"[red]Computador: {placar.titulos_maquina} título(s)[/]  |  "
        f"[yellow]Empates: {placar.empates_batalha}[/]"
    )


def executar_batalha(batalha: EstadoBatalha, numero_batalha: int, placar: PlacarJogo) -> None:
    """Conduz uma batalha completa: revela cartas, roda todos os atributos e atualiza o placar"""
    console.print(f"[bold cyan]BATALHA #{numero_batalha}[/]")
    revelar_cartas_jogador(batalha)

    # Disputa uma rodada para cada atributo
    for num_rodada, atributo in enumerate(ATRIBUTOS, start=1):
        indice_escolhido = escolher_carta_rodada(batalha, num_rodada, atributo)
        resultado = batalha.jogar_rodada(indice_escolhido, atributo)

        # Informa imediatamente o desfecho da rodada atual
        if resultado == "jogador":
            console.print("[bold green]Você venceu a rodada![/]")
        elif resultado == "maquina":
            console.print("[bold red]O Computador venceu a rodada![/]")
        else:
            console.print("[bold yellow]Empate![/]")

    # Após encerrar todas as rodadas, revela as cartas da máquina e o vencedor da batalha
    exibir_revelacao(batalha)
    vencedor = batalha.vencedor_batalha()
    placar.registrar_batalha(vencedor)

    console.print(
        f"\n[bold]Placar da batalha:[/] "
        f"Jogador {batalha.pontos_jogador} x {batalha.pontos_maquina} Computador"
    )

    # Exibe a mensagem final da batalha
    if vencedor == "jogador":
        console.print("[bold green]VOCÊ VENCEU A BATALHA! (+1 título)[/]")
    elif vencedor == "maquina":
        console.print("[bold red]O COMPUTADOR VENCEU A BATALHA! (+1 título)[/]")
    else:
        console.print("[bold yellow]BATALHA EMPATADA! Ninguém conquistou o título![/]")

    exibir_placar_jogo(placar)


def main() -> None:
    """Ponto de entrada do jogo: carrega os clubes, gerencia o loop de batalhas e trata saída"""
    # Carrega a base de clubes do CSV
    try:
        clubes = carregar_clubes()
    except (FileNotFoundError, ValueError) as erro:
        console.print(f"[bold red]Erro ao carregar base de clubes:[/] {erro}")
        return

    placar = PlacarJogo()
    console.clear()

    # Bloco principal do jogo: qualquer 'SairDoJogo' cai no except abaixo
    try:
        modo = escolher_modo_jogo()
        console.clear()

        numero_batalha = 1
        while True:
            # Sorteia 4 novos clubes e executa uma batalha completa
            batalha = sortear_batalha(clubes)
            executar_batalha(batalha, numero_batalha, placar)

            # No modo Tríplice Coroa, encerra o loop assim que alguém atingir a meta
            if modo == "triplice_coroa":
                if placar.titulos_jogador >= TITULOS_TRIPLICE_COROA:
                    console.print("\n[bold green]PARABÉNS! Você conquistou a Tríplice Coroa![/]")
                    break
                if placar.titulos_maquina >= TITULOS_TRIPLICE_COROA:
                    console.print("\n[bold red]O computador conquistou a Tríplice Coroa![/]")
                    break

            # Aguarda confirmação para limpar a tela e iniciar a próxima batalha
            ler_entrada("\n[dim]Pressione Enter para a próxima batalha (ou 0 para sair)! [/]")
            console.clear()
            numero_batalha += 1

    except SairDoJogo:
        # Encerramento quando o jogador sai durante a partida
        console.print("\n[bold yellow]Jogo encerrado pelo jogador![/]")
        exibir_placar_jogo(placar, titulo="PLACAR FINAL")


# Garante que main() só seja executada quando main.py for rodado diretamente (e não importado)
if __name__ == "__main__":
    main()