# Ex 02 -  forms do triângulo e as classificacões.

#integrantes:
#Bráulio Gonçalves António
#Júlia Sebastião
#Victória Binga

a = float(input("Lado a: "))
b = float(input("Lado b: "))
c = float(input("Lado c: "))

if a <= 0 or b <= 0 or c <= 0:
    print("Lados inválidos: devem ser positivos.")
elif a + b <= c or a + c <= b or b + c <= a:
    print("Não forma um triângulo válido.")
else:
    # 1. Classificação pelos lados
    if a == b and b == c:
        lados = "Equilátero"
    elif a == b or a == c or b == c:
        lados = "Isósceles"
    else:
        lados = "Escaleno"

    # 2. Achar o maior lado.
    # Vamos colocar o maior em 'maior' e os outros dois em 'x' e 'y'
    if a >= b and a >= c:
        maior = a
        x = b
        y = c
    elif b >= a and b >= c:
        maior = b
        x = a
        y = c
    else:
        maior = c
        x = a
        y = b

    # 3. Fórmula do Pitágoras generalizado para o maior ângulo
    soma_quadrados = x * x + y * y
    quadrado_maior = maior * maior

    if soma_quadrados == quadrado_maior:
        angulos = "Retângulo"
    elif soma_quadrados < quadrado_maior:
        angulos = "Obtusângulo"
    else:
        angulos = "Acutângulo"

    # 4. mostrar os ângulos com a Lei dos Cossenos
    # cos(A) = (b² + c² - a²) / (2*b*c)
    # Não calculamos o valor, só usamos o sinal do numerador para classificar
    print(f"Triângulo {lados} e {angulos}.")
    print(f"Verificação: {x}² + {y}² = {soma_quadrados} | {maior}² = {quadrado_maior}")