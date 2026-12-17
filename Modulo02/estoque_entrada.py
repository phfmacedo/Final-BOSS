# ISABELLA LIMA
def registrar_entrada(estoque, codigo, nome, quantidade):
    """Valida e registra a entrada de um produto, devolvendo o estoque atualizado."""
    novo_estoque = {chave: valor.copy() for chave, valor in estoque.items()}

    try:
        codigo_limpo = str(codigo).strip()
        nome_limpo = str(nome).strip()
        qtd_int = int(quantidade)

        if not codigo_limpo or not nome_limpo:
            print("Código e nome não podem ficar vazios.")
            return novo_estoque

        if qtd_int <= 0:
            print("A quantidade de entrada deve ser maior que zero.")
            return novo_estoque

        if codigo_limpo in novo_estoque:
            novo_estoque[codigo_limpo]["quantidade"] += qtd_int
            if nome_limpo:
                novo_estoque[codigo_limpo]["nome"] = nome_limpo
        else:
            novo_estoque[codigo_limpo] = {
                "nome": nome_limpo,
                "quantidade": qtd_int,
            }

        print(f"Entrada registrada: +{qtd_int} em '{novo_estoque[codigo_limpo]['nome']}' (cód. {codigo_limpo}).")
        return novo_estoque

    except (ValueError, TypeError):
        print("Quantidade inválida. Digite um número inteiro.")
        return novo_estoque