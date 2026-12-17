# PEDRO MACEDO
from . import config
from .Utils import formatar_numero


def simulacao_operacional(turnos_ativos, percentual_entrada, tabela_turnos):
    """Calcula capacidade ativa, ociosidade, percentual de utilização, entradas e saídas."""
    try:
        if not (0.0 <= percentual_entrada <= 100.0):
            raise ValueError("Percentual de entradas deve estar entre 0 e 100.")

        total_mes = float(config.CAPACIDADE_TOTAL_MES)
        total_dia = float(total_mes / config.DIAS_OPERACAO_MES)
        total_sem = float(total_dia * config.DIAS_OPERACAO_SEMANA)
        total_ano = float(total_mes * config.MESES_ANO)

        ativa_dia = sum(tabela_turnos[t]["dia"] for t in turnos_ativos)
        ativa_sem = sum(tabela_turnos[t]["semana"] for t in turnos_ativos)
        ativa_mes = sum(tabela_turnos[t]["mes"] for t in turnos_ativos)
        ativa_ano = sum(tabela_turnos[t]["ano"] for t in turnos_ativos)

        ociosa_dia = total_dia - ativa_dia
        ociosa_sem = total_sem - ativa_sem
        ociosa_mes = total_mes - ativa_mes
        ociosa_ano = total_ano - ativa_ano

        utilizacao_perc = (ativa_mes / total_mes) * 100.0

        fator_entrada = percentual_entrada / 100.0
        entradas_dia = ativa_dia * fator_entrada
        entradas_sem = ativa_sem * fator_entrada
        entradas_mes = ativa_mes * fator_entrada
        entradas_ano = ativa_ano * fator_entrada

        saidas_dia = ativa_dia - entradas_dia
        saidas_sem = ativa_sem - entradas_sem
        saidas_mes = ativa_mes - entradas_mes
        saidas_ano = ativa_ano - entradas_ano

        return {
            "turnos_ativos": turnos_ativos,
            "nomes_turnos": [config.TURNOS_CAPACIDADE[t]["nome"] for t in turnos_ativos],
            "percentual_entrada": float(percentual_entrada),
            "percentual_saida": float(100.0 - percentual_entrada),
            "utilizacao": utilizacao_perc,
            "ativa": {"dia": ativa_dia, "semana": ativa_sem, "mes": ativa_mes, "ano": ativa_ano},
            "total": {"dia": total_dia, "semana": total_sem, "mes": total_mes, "ano": total_ano},
            "ociosa": {"dia": ociosa_dia, "semana": ociosa_sem, "mes": ociosa_mes, "ano": ociosa_ano},
            "entradas": {"dia": entradas_dia, "semana": entradas_sem, "mes": entradas_mes, "ano": entradas_ano},
            "saidas": {"dia": saidas_dia, "semana": saidas_sem, "mes": saidas_mes, "ano": saidas_ano},
        }
    except ZeroDivisionError:
        print("Erro de cálculo: a capacidade total mensal não pode ser zero.")
        return None


def resultado_simulacao(resultado):
    """Exibe os indicadores calculados da simulação operacional."""
    nomes = ", ".join(resultado["nomes_turnos"])
    p_ent = formatar_numero(resultado["percentual_entrada"], 0)
    p_sai = formatar_numero(resultado["percentual_saida"], 0)

    print("\n" + "=" * 76)
    print(f"RESULTADO DA SIMULAÇÃO — TURNOS ATIVOS: {nomes.upper()}")
    print("=" * 76)
    print(f"{'Indicador':<24} | {'Dia':>10} | {'Semana':>10} | {'Mês':>12} | {'Ano':>12}")
    print("-" * 76)

    linhas = [
        ("Capacidade ativa", resultado["ativa"]),
        ("Capacidade total (100%)", resultado["total"]),
        ("Ociosidade (diferença)", resultado["ociosa"]),
        (f"Entradas ({p_ent}%)", resultado["entradas"]),
        (f"Saídas ({p_sai}%)", resultado["saidas"]),
    ]

    for rotulo, valores in linhas:
        print(
            f"{rotulo:<24} | "
            f"{formatar_numero(valores['dia'], 0):>10} | "
            f"{formatar_numero(valores['semana'], 0):>10} | "
            f"{formatar_numero(valores['mes'], 0):>12} | "
            f"{formatar_numero(valores['ano'], 0):>12}"
        )

    print("-" * 76)
    print(f"Utilização da capacidade total: {formatar_numero(resultado['utilizacao'], 2)}%")
    print("=" * 76)