# PEDRO MACEDO
from . import config
from .Utils import formatar_numero


def calcular_capacidades_por_turno():
    """Calcula a capacidade (dia, semana, mês e ano) de cada turno cadastrado em config.py."""
    tabela = {}
    for chave, info in config.TURNOS_CAPACIDADE.items():
        cap_mes = float(config.CAPACIDADE_TOTAL_MES * info["percentual"])
        cap_dia = float(cap_mes / config.DIAS_OPERACAO_MES)
        cap_sem = float(cap_dia * config.DIAS_OPERACAO_SEMANA)
        cap_ano = float(cap_mes * config.MESES_ANO)

        tabela[chave] = {
            "nome": info["nome"],
            "percentual": info["percentual"] * 100.0,
            "dia": cap_dia,
            "semana": cap_sem,
            "mes": cap_mes,
            "ano": cap_ano,
        }
    return tabela


def exibir_tabela_turnos(tabela_turnos):
    """Exibe a tabela de capacidade individual por turno e o total (100%)."""
    print("\n" + "=" * 76)
    print("CAPACIDADE DE MOVIMENTAÇÃO POR TURNO (PALLETS)")
    print("=" * 76)
    print(f"{'Turno':<12} | {'% Cap.':>8} | {'Dia':>10} | {'Semana':>10} | {'Mês':>12} | {'Ano':>12}")
    print("-" * 76)

    tot_dia = tot_sem = tot_mes = tot_ano = 0.0

    for dados in tabela_turnos.values():
        tot_dia += dados["dia"]
        tot_sem += dados["semana"]
        tot_mes += dados["mes"]
        tot_ano += dados["ano"]

        print(
            f"{dados['nome']:<12} | "
            f"{formatar_numero(dados['percentual'], 0) + '%':>8} | "
            f"{formatar_numero(dados['dia'], 0):>10} | "
            f"{formatar_numero(dados['semana'], 0):>10} | "
            f"{formatar_numero(dados['mes'], 0):>12} | "
            f"{formatar_numero(dados['ano'], 0):>12}"
        )

    print("-" * 76)
    print(
        f"{'Total (3)':<12} | "
        f"{'100%':>8} | "
        f"{formatar_numero(tot_dia, 0):>10} | "
        f"{formatar_numero(tot_sem, 0):>10} | "
        f"{formatar_numero(tot_mes, 0):>12} | "
        f"{formatar_numero(tot_ano, 0):>12}"
    )
    print("=" * 76)