menu = """

[1] Depositar
[2] Sacar
[3] Extrato
[0] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
CHEQUE_ESPECIAL = 200
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "1":
        valor = float (input("Informe o valor de depósito: "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"

        else:
            print ("Operação não realizada. Valor informado é inválido.")

    elif opcao == "2":
        valor = float (input("Informe o valor de saque: "))

        excedeu_cheque = saldo - valor < -CHEQUE_ESPECIAL

        excedeu_limite = valor > limite

        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_cheque:
            print ("Operação falhou.Valor inválido.")

        elif excedeu_limite:
            print ("Operação falhou. Valor do saque excede o limite.")
        
        elif excedeu_saques:
            print ("Operação falhou. Número de saques diários excedidos.")

        else:
            saldo_anterior = saldo
            saldo -= valor
            extrato += f"Saque: R$ {valor:.2f}\n"
            numero_saques +=1
            print ("Saque realizado com sucesso.")
            
            if saldo < 0:
                usado = abs(saldo)
                print(f"Você utilizou R$ {usado:.2f} do seu limite de cheque especial")

    elif opcao == "3":
        print ("\n***********EXTRATO**********")
        print ("Não foram realizadas movimentações." if not extrato else extrato)
        print (f"\n Saldo: R$ {saldo:.2f}")
        print ("****************************")

    elif opcao == "0":
        break

    else:
        print("Opção inválida, por favor selecione uma das opções acima!!!")
