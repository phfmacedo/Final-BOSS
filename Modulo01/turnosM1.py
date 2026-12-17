# PEDRO MACEDO
from . import config
from .Utils import ler_inteiro, ler_opcao


def selecionar_turnos_ativos():
    """Solicita a quantidade (1 a 3) e os nomes dos turnos ativos sem repetição."""
    qtd_turnos = ler_inteiro("Quantos turnos ficarão ativos (1 a 3)? ", minimo=1, maximo=3)
    opcoes_validas = list(config.TURNOS_CAPACIDADE.keys())
    turnos_escolhidos = []

    while len(turnos_escolhidos) < qtd_turnos:
        try:
            escolha = ler_opcao(
                f"Informe o {len(turnos_escolhidos) + 1}º turno (manha / tarde / noite): ",
                opcoes_validas,
            )
            if escolha in turnos_escolhidos:
                raise ValueError(
                    f"o turno '{config.TURNOS_CAPACIDADE[escolha]['nome']}' já foi selecionado."
                )
            turnos_escolhidos.append(escolha)
        except ValueError as erro:
            print(f"Seleção inválida: {erro} Escolha um turno diferente.")

    return turnos_escolhidos