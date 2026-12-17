# PEDRO MACEDO
"""
Módulo de configurações e constantes do projeto Estoque Certo Ltda.
"""

EMPRESA = "Estoque Certo Ltda."
AUTORES_PROJETO = ["Seu Nome"]


UNIDADE_MOVIMENTACAO = "pallet"
CAPACIDADE_TOTAL_MES = 10000.0
DIAS_OPERACAO_SEMANA = 6
DIAS_OPERACAO_MES = 25
MESES_ANO = 12

TURNOS_CAPACIDADE = {
    "manha": {"nome": "Manhã", "percentual": 0.40},
    "tarde": {"nome": "Tarde", "percentual": 0.40},
    "noite": {"nome": "Noite", "percentual": 0.20},
}

INVESTIMENTO_TOTAL = 5000000.00
PARTICIPACAO_SOCIOS = {
    "majoritario": 0.70,
    "minoritario_1": 0.10,
    "minoritario_2": 0.10,
    "minoritario_3": 0.10,
}