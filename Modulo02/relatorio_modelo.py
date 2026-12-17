# ISABELLA LIMA
from pathlib import Path
from datetime import datetime


def gerar_relatorio_estoque(estoque, caminho_arquivo="relatorios/relatorio_estoque.txt"):
    """Salva o conteúdo do estoque em um arquivo de texto e informa se teve sucesso."""
    try:
        arquivo = Path(caminho_arquivo)
        arquivo.parent.mkdir(parents=True, exist_ok=True)

        linhas = [
            "RELATÓRIO DE ESTOQUE - ESTOQUE CERTO",
            f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
            "-" * 42,
        ]

        if not estoque:
            linhas.append("Nenhum item cadastrado no estoque.")
        else:
            for codigo, dados in estoque.items():
                nome = dados.get("nome", "Sem nome")
                qtd = dados.get("quantidade", 0)
                linhas.append(f"Código: {codigo} | Item: {nome} | Qtd: {qtd}")

        arquivo.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        print(f"Relatório salvo em: {arquivo}")
        return True

    except OSError as erro:
        print(f"Erro ao salvar relatório: {erro}")
        return False