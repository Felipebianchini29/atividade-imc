exercicio=[]
while True:
    nome = input('Informe seu nome:')
    peso = float(input('Informe seu peso:'))
    idade = int(input('Informe sua idade:'))
    altura = float(input("nforme sua altura em metros:"))



    imc = peso / (altura * altura)

    print('%.2f' %imc)

    if imc < 16:
        print('Baixo peso Grau I')
    elif imc < 16.99:
        print('Baixo peso Grau II')
    elif imc < 18.49:
        print('Baixo peso Grau III')
    elif imc < 24.99:
        print('Peso adequado')
    elif imc < 29.99:
        print('Sobrepeso')
    elif imc < 34.99:
        print('Obesidade grau I')
    elif imc < 39.99:
        print('Obesidade grau II')
    else:
        print('Obesidade grau III')
    exercicio.append([nome,peso,idade,altura,imc])
    continuar=(input("deseja continuar s ou n:")).lower
    if continuar!="s":
        break
for i in range (len(exercicio)):
    print(f"Nome: {nome} | Peso: {peso}kg | Idade: {idade} | Altura: {altura:.2f}m | IMC: {imc:.2f}")
    
