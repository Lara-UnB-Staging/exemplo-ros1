"""Converte o log antigo do datalogger (Python 2.7) para CSV.

Mantido como estava em 2017: roda só no Python 2.7, que é o que o computador do
datalogger tem. Uso: python2 converte_log.py entrada.log saida.csv
"""
import sys


def converter(entrada, saida):
    """Troca o separador ';' por ',' linha a linha.

    Args:
        entrada: Caminho do log do datalogger.
        saida: Caminho do CSV a gerar.
    """
    with open(entrada) as origem, open(saida, "w") as destino:
        for linha in origem:
            destino.write(linha.replace(";", ","))
    print "convertido: %s" % saida


def contar_linhas(entrada):
    """Conta quantas linhas o log tem, para conferir se a conversão não perdeu nenhuma.

    Args:
        entrada: Caminho do log do datalogger.

    Returns:
        Número de linhas do arquivo.
    """
    total = 0
    for _ in open(entrada):
        total += 1
    print "linhas: %d" % total
    return total


if __name__ == "__main__":
    converter(sys.argv[1], sys.argv[2])
