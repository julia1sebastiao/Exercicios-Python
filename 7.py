# Ex 07 - Simulador de Aprovação de Crédito Bancário

#integrantes:
#Bráulio Gonçalves António
#Júlia Sebastião
#Victória Binga

salario = float(input("Salário líquido: "))
emprestimo = float(input("Valor do empréstimo pretendido: "))
prazo = int(input("Prazo em meses: "))



if salario <= 0 or emprestimo <= 0 or prazo <= 0:
    print("RECUSADO: Valores inválidos.")
else:
    # Juro simples 1,5% ao mês sobre o valor total
    juro_total = emprestimo * 0.015 * prazo
    total_pagar = emprestimo + juro_total
    prestacao = total_pagar / prazo
    percentagem = (prestacao / salario) * 100

    print(f"Prestação mensal: {prestacao:.3f} ({percentagem:.1f}% do salário)")

    if percentagem > 50:
        print("RECUSADO: Prestação ultrapassa 50% do salário.")
    elif 20 <= percentagem <= 40:
        if prazo <= 24:
            print("APROVADO: Apenas para prazos até 24 meses.")
        else:
            print("RECUSADO: Para 20%-30% do salário, o prazo máximo é 24 meses.")
    else:  # abaixo de 20%
        if prazo <= 60:
            print("APROVADO: Para qualquer prazo até 60 meses.")
        else:
            print("RECUSADO: Prazo máximo é 60 meses.")