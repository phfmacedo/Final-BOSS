# PEDRO MACEDO
from datetime import datetime
import json
import os
from .CESM1 import simulacao_operacional, resultado_simulacao
from .ComparativoM1 import quadro_comparativo
from .operacionalM1 import calcular_capacidades_por_turno, exibir_tabela_turnos
from .turnosM1 import selecionar_turnos_ativos
from . import config
from .Utils import formatar_numero, ler_float, ler_inteiro, ler_texto


def gerar_relatorio_operacional(resultado, formato):
    """Gera o relatório do módulo operacional em TXT ou JSON na pasta relatorios/."""
    if resultado is None:
        print("Aviso: execute uma simulação operacional antes de gerar o relatório.")
        return None

    agora = datetime.now()
    timestamp_arquivo = agora.strftime("%Y%m%d_%H%M%S")
    fmt = str(formato).strip().lower()

    try:
        if fmt not in ("txt", "json"):
            raise ValueError(f"Formato inválido '{formato}'. Utilize 'txt' ou 'json'.")

        os.makedirs("relatorios", exist_ok=True)
        caminho = os.path.join("relatorios", f"operacional_{timestamp_arquivo}.{fmt}")
        nomes_turnos = ", ".join(resultado["nomes_turnos"])

        if fmt == "txt":
            linhas = [
                "=" * 72,
                f"{config.EMPRESA.upper()} - RELATÓRIO OPERACIONAL",
                f"Gerado em: {agora.strftime('%d/%m/%Y %H:%M:%S')} | Autor(es): {', '.join(config.AUTORES_PROJETO)}",
                "=" * 72,
                "",
                f"[1] TURNOS ATIVOS: {nomes_turnos}",
                "-" * 72,
                f"{'Período':<10} | {'Ativa':>10} | {'Total':>10} | {'Ociosa':>10} | {'Entradas':>10} | {'Saídas':>10}",
                "-" * 72,
                f"{'Dia':<10} | {formatar_numero(resultado['ativa']['dia'], 0):>10} | {formatar_numero(resultado['total']['dia'], 0):>10} | {formatar_numero(resultado['ociosa']['dia'], 0):>10} | {formatar_numero(resultado['entradas']['dia'], 0):>10} | {formatar_numero(resultado['saidas']['dia'], 0):>10}",
                f"{'Semana':<10} | {formatar_numero(resultado['ativa']['semana'], 0):>10} | {formatar_numero(resultado['total']['semana'], 0):>10} | {formatar_numero(resultado['ociosa']['semana'], 0):>10} | {formatar_numero(resultado['entradas']['semana'], 0):>10} | {formatar_numero(resultado['saidas']['semana'], 0):>10}",
                f"{'Mês':<10} | {formatar_numero(resultado['ativa']['mes'], 0):>10} | {formatar_numero(resultado['total']['mes'], 0):>10} | {formatar_numero(resultado['ociosa']['mes'], 0):>10} | {formatar_numero(resultado['entradas']['mes'], 0):>10} | {formatar_numero(resultado['saidas']['mes'], 0):>10}",
                f"{'Ano':<10} | {formatar_numero(resultado['ativa']['ano'], 0):>10} | {formatar_numero(resultado['total']['ano'], 0):>10} | {formatar_numero(resultado['ociosa']['ano'], 0):>10} | {formatar_numero(resultado['entradas']['ano'], 0):>10} | {formatar_numero(resultado['saidas']['ano'], 0):>10}",
                "",
                "[2] RESUMO",
                "-" * 72,
                f"Utilização: {formatar_numero(resultado['utilizacao'], 2)}% da capacidade total",
                f"Proporção configurada: {formatar_numero(resultado['percentual_entrada'], 0)}% entradas / {formatar_numero(resultado['percentual_saida'], 0)}% saídas",
                "",
            ]
            with open(caminho, "w", encoding="utf-8") as arquivo:
                arquivo.write("\n".join(linhas))

        else:
            estrutura_json = {
                "empresa": config.EMPRESA,
                "modulo": "operacional",
                "titulo": "Capacidade de movimentação",
                "gerado_em": agora.strftime("%Y-%m-%d %H:%M:%S"),
                "autores": config.AUTORES_PROJETO,
                "dados": {
                    "turnos_ativos": resultado["turnos_ativos"],
                    "percentual_entrada": resultado["percentual_entrada"],
                },
                "resumo": {
                    "pallets_dia": resultado["ativa"]["dia"],
                    "pallets_semana": resultado["ativa"]["semana"],
                    "pallets_mes": resultado["ativa"]["mes"],
                    "pallets_ano": resultado["ativa"]["ano"],
                    "utilizacao": round(resultado["utilizacao"], 2),
                },
            }
            with open(caminho, "w", encoding="utf-8") as arquivo:
                json.dump(estrutura_json, arquivo, indent=4, ensure_ascii=False)

    except (ValueError, OSError, PermissionError) as erro:
        print(f"Erro ao gerar relatório: {erro}")
        return None
    else:
        print(f"Relatório gerado com sucesso em: {caminho}")
        return caminho
    finally:
        print("Retornando ao menu operacional...")


def executar_modulo():
    """Menu principal do Módulo 1. Retorna movimentacao_mensal dos turnos ativos ao main.py."""
    tabela_turnos = calcular_capacidades_por_turno()
    ultimo_resultado = None
    movimentacao_mensal = None

    while True:
        print("\n--- MÓDULO 1: OPERACIONAL ---")
        print("1 - Exibir tabela de capacidade por turno")
        print("2 - Simular operação com turnos ativos e quadro comparativo")
        print("3 - Gerar relatório (1-TXT / 2-JSON)")
        print("0 - Sair / Voltar")

        opcao = ler_inteiro("Escolha uma opção: ", minimo=0, maximo=3)

        if opcao == 1:
            exibir_tabela_turnos(tabela_turnos)

        elif opcao == 2:
            exibir_tabela_turnos(tabela_turnos)
            turnos_ativos = selecionar_turnos_ativos()
            perc_entrada = ler_float("Informe o percentual de entradas (0 a 100): ", minimo=0.0, maximo=100.0)
            ultimo_resultado = simulacao_operacional(turnos_ativos, perc_entrada, tabela_turnos)
            if ultimo_resultado:
                movimentacao_mensal = ultimo_resultado["ativa"]["mes"]
                resultado_simulacao(ultimo_resultado)
                quadro_comparativo(tabela_turnos)

        elif opcao == 3:
            if ultimo_resultado is None:
                print("Realize primeiro a simulação (opção 2) para gerar o relatório.")
            else:
                escolha_fmt = ler_texto("Formato do relatório (1-TXT / 2-JSON ou digite txt/json): ")
                mapa_fmt = {"1": "txt", "2": "json"}
                formato = mapa_fmt.get(escolha_fmt, escolha_fmt)
                gerar_relatorio_operacional(ultimo_resultado, formato)

        elif opcao == 0:
            return movimentacao_mensal