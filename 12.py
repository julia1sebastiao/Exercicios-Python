# Ex 12 - Processador de Comandos de Terminal Simulado

#integrantes:
#Bráulio Gonçalves António
#Júlia Sebastião
#Victória Binga

print("comandos válidos:")
print("  sair | atacar | mover <direção> [distância] | usar <item> [alvo]")

while True:
    
    comando = input("Digite o comando: ").strip().lower()
    partes = comando.split()
    
    match partes:
        case ["sair"]:
            print("A sair do jogo...")
            break

        case ["atacar"]:
            print("Atacaste o inimigo!")

        case ["mover", direcao] if direcao in ("norte", "sul", "este", "oeste"):
            print(f"Moveste 1 passo para {direcao}.")

        case ["mover", direcao, distancia] if direcao in ("norte", "sul", "este", "oeste") and distancia.isdigit():
            print(f"Moveste {distancia} passos para {direcao}.")

        case ["usar", item]:
            print(f"Usaste: {item}")

        case ["usar", item, alvo]:
            print(f"Usaste {item} em {alvo}")

        case _:
            print("Sintaxe incorreta. Comandos válidos:")
            print("  sair | atacar | mover <direção> [distância] | usar <item> [alvo]")
            