# ISABELLA LIMA
from .estoque_entrada import registrar_entrada
from .estoque_saida import registrar_saida
from .relatorio_modelo import gerar_relatorio_estoque


def exibir_menu():
    """Mostra as operações disponíveis para controlar o estoque."""
    print("\n" + "=" * 48)
    print("MÓDULO 2 - CONTROLE DE ESTOQUE")
    print("=" * 48)
    print("1 - Registrar entrada")
    print("2 - Registrar saída")
    print("3 - Exibir estoque")
    print("4 - Gerar relatório")
    print("0 - Voltar ao menu principal")
    print("=" * 48)


def exibir_estoque(estoque):
    """Lista os produtos cadastrados e suas quantidades atuais."""
    print("\n--- ESTOQUE ATUAL ---")
    if not estoque:
        print("Nenhum item cadastrado no estoque.")
        return

    for codigo, dados in estoque.items():
        print(f"Código: {codigo} | Item: {dados['nome']} | Quantidade: {dados['quantidade']}")


def main():
    """Coordena o menu do Módulo 2 e mantém o estoque durante a sessão."""
    estoque = {}

    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            codigo = input("Código do produto: ")
            nome = input("Nome do produto: ")
            quantidade = input("Quantidade recebida: ")
            estoque = registrar_entrada(estoque, codigo, nome, quantidade)
        elif escolha == "2":
            codigo = input("Código do produto: ")
            quantidade = input("Quantidade retirada: ")
            estoque = registrar_saida(estoque, codigo, quantidade)
        elif escolha == "3":
            exibir_estoque(estoque)
        elif escolha == "4":
            gerar_relatorio_estoque(estoque)
        elif escolha == "0":
            print("Retornando ao menu principal.")
            break
        else:
            print("Opção inválida. Escolha um número de 0 a 4.")
