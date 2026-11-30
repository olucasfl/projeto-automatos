import os
import sys

PASTA_TESTES = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(PASTA_TESTES, "..", "src"))

from automato import processar


def ler_palavras(caminho_arquivo):
    testes = []
    with open(caminho_arquivo, encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha == "":
                continue
            palavra, esperado = linha.split(";")
            if palavra == "<vazia>":
                palavra = ""
            testes.append((palavra, esperado))
    return testes


def main():
    testes = ler_palavras(os.path.join(PASTA_TESTES, "palavras.txt"))

    print(f"{'palavra':<12}{'esperado':<10}{'obtido':<10}{'ok?':<6}caminho")
    print("-" * 70)

    acertos = 0
    for palavra, esperado in testes:
        aceita, caminho = processar(palavra)
        obtido = "aceita" if aceita else "rejeita"
        bateu = obtido == esperado
        if bateu:
            acertos += 1

        nome = palavra if palavra != "" else "(vazia)"
        status = "OK" if bateu else "FALHOU"
        print(f"{nome:<12}{esperado:<10}{obtido:<10}{status:<6}{' -> '.join(caminho)}")

    print("-" * 70)
    print(f"Resultado: {acertos}/{len(testes)} testes passaram")


if __name__ == "__main__":
    main()
