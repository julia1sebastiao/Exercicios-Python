# Ex 22 - Avaliador de Poker Simplificado
# Carta = (valor, naipe) ex: ("10", "Copas")
# Valores aceites: 2-10, J, Q, K, A

#integrantes:
#Bráulio Gonçalves António
#Júlia Sebastião
#Victória Binga

def valor_numerico(v):
    mapa = {"J": 11, "Q": 12, "K": 13, "A": 14}
    if v in mapa:
        return mapa[v]
    return int(v)

cartas = []
for i in range(1, 4):
    v = input(f"Carta {i} - valor (2-10, J, Q, K, A): ").strip().upper()
    naipe = input(f"Carta {i} - naipe: ").strip().capitalize()
    cartas.append((v, naipe))

(v1, n1), (v2, n2), (v3, n3) = cartas
valores = sorted([valor_numerico(v1), valor_numerico(v2), valor_numerico(v3)])

mesmo_naipe = (n1 == n2 == n3)
sequencia = (valores[1] == valores[0] + 1 and valores[2] == valores[1] + 1) or valores == [2, 3, 14]  # A-2-3

match (valores[0] == valores[1] == valores[2], sequencia, mesmo_naipe, valores[0] == valores[1] or valores[1] == valores[2] or valores[0] == valores[2]):
    case (True, _, _, _):
        print("TRIO: 3 valores iguais.")
    case (False, True, True, _):
        print("SEQUÊNCIA DE MESMO NAIPE: sequência + flush.")
    case (False, True, False, _):
        print("SEQUÊNCIA SIMPLES: valores em sequência.")
    case (False, False, True, _):
        print("MESMO NAIPE (FLUSH): 3 cartas do mesmo naipe.")
    case (False, False, False, True):
        print("PAR: 2 valores iguais.")
    case _:
        print(f"CARTA ALTA: maior carta é {max(valores)}.")