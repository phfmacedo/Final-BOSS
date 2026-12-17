# ISABELLA LIMA
def registrar_saida(estoque, codigo, quantidade):
    """Valida e registra a retirada de um produto, devolvendo o estoque atualizado."""
    novo_estoque = {chave: valor.copy() for chave, valor in estoque.items()}

    try:
        codigo_limpo = str(codigo).strip()
        qtd_int = int(quantidade)

        if codigo_limpo not in novo_estoque:
            print("Produto não encontrado no estoque.")
            return novo_estoque

        if qtd_int <= 0:
            print("A quantidade de saída deve ser maior que zero.")
            return novo_estoque

        qtd_atual = novo_estoque[codigo_limpo]["quantidade"]
        if qtd_int > qtd_atual:
            print(f"Estoque insuficiente. Disponível: {qtd_atual}.")
            return novo_estoque

        novo_estoque[codigo_limpo]["quantidade"] = qtd_atual - qtd_int
        print(f"Saída registrada: -{qtd_int} em '{novo_estoque[codigo_limpo]['nome']}' (cód. {codigo_limpo}).")
        return novo_estoque

    except (ValueError, TypeError):
        print("Quantidade inválida. Digite um número inteiro.")
        return novo_estoque