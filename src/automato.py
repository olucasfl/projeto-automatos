ESTADOS = {"q0", "q1", "q2", "q3", "qerro"}

ALFABETO = {"0", "1"}

ESTADO_INICIAL = "q0"

ESTADOS_FINAIS = {"q1"}

SIGNIFICADO = {
    "q0": "início: nenhum bit lido ainda",
    "q1": "o que foi lido até agora tem resto 0 (divisível por 3)",
    "q2": "o que foi lido até agora tem resto 1",
    "q3": "o que foi lido até agora tem resto 2",
    "qerro": "poço: apareceu um símbolo fora do alfabeto",
}

RESTO = {
    "q0": "-",
    "q1": "0",
    "q2": "1",
    "q3": "2",
    "qerro": "erro",
}

TRANSICOES = {
    ("q0", "0"): "q1",
    ("q0", "1"): "q2",
    ("q1", "0"): "q1",
    ("q1", "1"): "q2",
    ("q2", "0"): "q3",
    ("q2", "1"): "q1",
    ("q3", "0"): "q2",
    ("q3", "1"): "q3",
    ("qerro", "0"): "qerro",
    ("qerro", "1"): "qerro",
}


def proximo_estado(estado, simbolo):
    if simbolo not in ALFABETO:
        return "qerro"
    if (estado, simbolo) not in TRANSICOES:
        return "qerro"
    return TRANSICOES[(estado, simbolo)]


def processar(palavra):
    estado = ESTADO_INICIAL
    caminho = [estado]

    for simbolo in palavra:
        estado = proximo_estado(estado, simbolo)
        caminho.append(estado)

    aceita = estado in ESTADOS_FINAIS
    return aceita, caminho
