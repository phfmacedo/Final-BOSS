from Modulo01 import Main as modulo1
from Modulo02 import Main as modulo2

def exibir_menu_principal():
    print("\n" + "=" * 48)
    print("MENU PRINCIPAL - SISTEMA DE LOGÍSTICA")
    print("=" * 48)
    print("1 - Módulo 1")
    print("2 - Módulo 2")
    print("0 - Sair")
    print("=" * 48)


def main():
    while True:
        exibir_menu_principal()
        escolha = input("Escolha um módulo: ").strip()

        if escolha == "1":
            modulo1.main()
        elif escolha == "2":
            modulo2.main()
        elif escolha == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Escolha 0, 1 ou 2.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExecução interrompida. Encerrando o sistema.")
