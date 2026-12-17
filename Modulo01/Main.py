# PEDRO MACEDO
from . import CESM1
from . import ComparativoM1
from . import Utils
from . import config
from . import operacionalM1
from . import relatorio
from . import turnosM1


def exibir_menu_principal():
    """Mostra as opções disponíveis no menu do Módulo 1."""
    empresa = getattr(config, "EMPRESA", "Estoque Certo Ltda.")
    print("\n" + "=" * 64)
    print(f"{str(empresa).upper()} - MENU PRINCIPAL")
    print("=" * 64)
    print("1 - Turnos e capacidade")
    print("2 - Simulação operacional e entradas/saídas")
    print("3 - Quadro comparativo de turnos ")
    print("4 - Relatórios")
    print("5 - Executar fluxo operacional completo ")
    print("0 - Sair")
    print("=" * 64)


def main():
    """Mantém o estado em memória e coordena os módulos da pasta."""
    dados_sistema = {
        "movimentacao_mensal": None,
        "tabela_turnos": None,
        "ultimo_resultado": None,
    }

    while True:
        exibir_menu_principal()
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            tabela = operacionalM1.calcular_capacidades_por_turno()
            dados_sistema["tabela_turnos"] = tabela
            operacionalM1.exibir_tabela_turnos(tabela)

        elif escolha == "2":
            if dados_sistema["tabela_turnos"] is None:
                dados_sistema["tabela_turnos"] = operacionalM1.calcular_capacidades_por_turno()

            tabela = dados_sistema["tabela_turnos"]
            operacionalM1.exibir_tabela_turnos(tabela)
            turnos_ativos = turnosM1.selecionar_turnos_ativos()
            percentual_entrada = Utils.ler_float(
                "Informe o percentual de entradas (0 a 100): ",
                minimo=0.0,
                maximo=100.0,
            )
            resultado = CESM1.simulacao_operacional(
                turnos_ativos,
                percentual_entrada,
                tabela,
            )
            dados_sistema["ultimo_resultado"] = resultado
            if resultado is not None:
                dados_sistema["movimentacao_mensal"] = resultado["ativa"]["mes"]
                CESM1.resultado_simulacao(resultado)

        elif escolha == "3":
            if dados_sistema["tabela_turnos"] is None:
                dados_sistema["tabela_turnos"] = operacionalM1.calcular_capacidades_por_turno()
            ComparativoM1.quadro_comparativo(dados_sistema["tabela_turnos"])

        elif escolha == "4":
            resultado = dados_sistema["ultimo_resultado"]
            if resultado is None:
                print("Realize primeiro uma simulação (opção 2) para gerar o relatório.")
            else:
                formato = Utils.ler_opcao(
                    "Formato do relatório (txt/json): ",
                    ["txt", "json"],
                )
                relatorio.gerar_relatorio_operacional(resultado, formato)

        elif escolha == "5":
            mov_mensal = relatorio.executar_modulo()
            if mov_mensal is not None:
                dados_sistema["movimentacao_mensal"] = mov_mensal
                print(f"\nMovimentação mensal guardada: {mov_mensal}")

        elif escolha == "0":
            print("A encerrar o programa...")
            break

        else:
            print("Opção inválida. Escolha um número de 0 a 5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExecução interrompida pelo utilizador (Ctrl+C). A encerrar com segurança.")