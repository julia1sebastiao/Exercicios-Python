
salario=float(input("digite o salario liquido:"))
emprestimo=float(input("digite o valor do emprestimo: "))
prazo= int(input("digite o prazo em meses: "))
historico=input("tem historico de incumprimento? (S/N): "). upper()

if salario<=0 or emprestimo<=0 or prazo<=0:
    print("dados invalidos")
elif historico !="S" and historico !="N":
    print("opcao de historico invalida")
elif prazo>60:
    print('credito recusado! prazo superior a 60 meses.') 
    # verificação de historico
elif historico=="S":
    print("credito recusado por historico de incuptrimento.")
else:
    juros=emprestimo*0.015*prazo
    total=emprestimo + juros
    prestacao= total/ prazo
    percentagem=(prestacao/ salario)*100
    print("\n--- analise do credito ---")
    print("prestacao mensal:", percentagem, "%")
    #verificar aprovacoa
    if percentagem>30:
        print("credito recusado! prestacao superior a 30%.")
    elif percentagem>=20:
        if prazo <=24:
            print("credito aprovado!")
        else:
            print("credito recusado! przo deve ser ate 24 meses")
    else:
        print("credito aprovado!")                
