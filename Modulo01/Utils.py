# PEDRO MACEDO
def ler_inteiro(mensagem, minimo=None, maximo=None):
    """Lê um número inteiro, repetindo a pergunta até receber um valor válido."""
    while True:
        try:
            valor = int(input(mensagem))
            if minimo is not None and valor < minimo:
                raise ValueError(f"o valor deve ser maior ou igual a {minimo}.")
            if maximo is not None and valor > maximo:
                raise ValueError(f"o valor deve ser menor ou igual a {maximo}.")
            return valor
        except ValueError as erro:
            print(f"Entrada inválida: {erro} Tente novamente.")


def ler_float(mensagem, minimo=None, maximo=None):
    """Lê um número decimal (float), aceitando ponto ou vírgula."""
    while True:
        try:
            entrada = input(mensagem).strip().replace(",", ".")
            valor = float(entrada)
            if minimo is not None and valor < minimo:
                raise ValueError(f"o valor deve ser maior ou igual a {minimo}.")
            if maximo is not None and valor > maximo:
                raise ValueError(f"o valor deve ser menor ou igual a {maximo}.")
            return valor
        except ValueError as erro:
            print(f"Entrada inválida: {erro} Tente novamente.")


def ler_texto(mensagem, obrigatorio=True):
    """Lê uma cadeia de caracteres, garantindo que não seja vazia se obrigatório."""
    while True:
        try:
            texto = input(mensagem).strip()
            if obrigatorio and not texto:
                raise ValueError("o campo não pode ficar vazio.")
            return texto
        except ValueError as erro:
            print(f"Entrada inválida: {erro} Tente novamente.")


def ler_opcao(mensagem, opcoes_validas):
    """Lê uma opção textual e valida se pertence à lista permitida."""
    opcoes_norm = [str(op).strip().lower() for op in opcoes_validas]
    while True:
        try:
            escolha = input(mensagem).strip().lower()
            if escolha not in opcoes_norm:
                raise KeyError(
                    f"opção '{escolha}' inexistente. Escolha entre: {', '.join(opcoes_validas)}."
                )
            return escolha
        except KeyError as erro:
            print(f"Opção inválida: {erro}")


def formatar_numero(valor, casas=2):
    """Formata um número no padrão brasileiro (ex.: 1.234,56 ou 1.234)."""
    if casas == 0:
        return f"{valor:,.0f}".replace(",", ".")
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")