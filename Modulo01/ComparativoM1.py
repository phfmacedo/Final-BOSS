# PEDRO MACEDO
from . import config
from .Utils import formatar_numero


def quadro_comparativo(tabela_turnos):
    """Exibe o quadro comparativo entre 1 turno (Manhã), 2 turnos (Manhã+Tarde) e 3 turnos."""
    cenarios = [
        ("1 turno (Manhã)", ["manha"]),
        ("2 turnos (Manhã + Tarde)", ["manha", "tarde"]),
        ("3 turnos (Todos)", ["manha", "tarde", "noite"]),
    ]

    print("\n" + "=" * 76)
    print("QUADRO COMPARATIVO DE CONFIGURAÇÕES DE TURNOS")
    print("=" * 76)
    print(f"{'Configuração':<28} | {'Pallets/Dia':>12} | {'Pallets/Mês':>14} | {'Utilização':>12}")
    print("-" * 76)

    for descricao, lista_turnos in cenarios:
        cap_dia = sum(tabela_turnos[t]["dia"] for t in lista_turnos)
        cap_mes = sum(tabela_turnos[t]["mes"] for t in lista_turnos)
        util = (cap_mes / config.CAPACIDADE_TOTAL_MES) * 100.0
        print(
            f"{descricao:<28} | "
            f"{formatar_numero(cap_dia, 0):>12} | "
            f"{formatar_numero(cap_mes, 0):>14} | "
            f"{formatar_numero(util, 2) + '%':>12}"
        )
    print("=" * 76)