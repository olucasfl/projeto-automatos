import sys

from automato import (
    ESTADOS, ALFABETO, ESTADO_INICIAL, ESTADOS_FINAIS,
    SIGNIFICADO, RESTO, TRANSICOES, processar,
)


def mostrar_automato():
    print("=" * 55)
    print(" AFD - Divisibilidade por 3 em binário")
    print("=" * 55)
    print("Q     =", sorted(ESTADOS))
    print("Sigma =", sorted(ALFABETO))
    print("q0    =", ESTADO_INICIAL)
    print("F     =", sorted(ESTADOS_FINAIS))
    print()
    print("Tabela de transição (delta):")
    print(f"   {'estado':<7}{'0':<8}{'1':<8}significado")
    for estado in ["q0", "q1", "q2", "q3", "qerro"]:
        marca = "*" if estado in ESTADOS_FINAIS else " "
        seta = "->" if estado == ESTADO_INICIAL else "  "
        destino0 = TRANSICOES[(estado, "0")]
        destino1 = TRANSICOES[(estado, "1")]
        print(f"{seta}{marca}{estado:<7}{destino0:<8}{destino1:<8}{SIGNIFICADO[estado]}")
    print("  (-> inicial, * final; símbolo fora do alfabeto vai para qerro)")
    print("=" * 55)


def analisar(palavra):
    aceita, caminho = processar(palavra)

    nome = palavra if palavra != "" else "(vazia)"
    print(f"\nPalavra: {nome}")
    print(f"  {'bit':<6}{'estado':<8}resto")
    print(f"  {'-':<6}{caminho[0]:<8}{RESTO[caminho[0]]}")
    for i in range(len(palavra)):
        estado = caminho[i + 1]
        print(f"  {palavra[i]:<6}{estado:<8}{RESTO[estado]}")

    print("Caminho:", " -> ".join(caminho))
    if aceita:
        print("Resultado: ACEITA (é múltiplo de 3)")
    else:
        print("Resultado: REJEITA")


def main():
    mostrar_automato()

    if len(sys.argv) > 1:
        for palavra in sys.argv[1:]:
            analisar(palavra)
        return

    print("\nDigite um número binário por linha.")
    print("Linha vazia = palavra vazia. Digite 'sair' para terminar.")
    while True:
        try:
            palavra = input("\n> ")
        except EOFError:
            break
        if palavra == "sair":
            break
        analisar(palavra)


if __name__ == "__main__":
    main()
