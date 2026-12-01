saldo = 0.0
receita = 0.0
despesa = 0.0
movimentacoes = []

while True:
    print("================================")
    print("          FINANPY")
    print("    Controle Financeiro")
    print("================================")
    print("1. Registrar receita")
    print("2. Registrar despesa")
    print("3. Consultar saldo")
    print("4. Listar movimentações")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = float(input("Digite o valor da receita:"))
        if valor <= 0:
            print("Valor inválido. A receita não pode ser negativa.")
            continue
        receita += valor
        saldo += valor
        movimentacoes.append(f"Receita: +{valor}")
    elif opcao == "2":
        valor = float(input("Digite o valor da despesa:"))
        if valor < 0:
            print("Valor inválido. A despesa não pode ser negativa.")
            continue
        despesa += valor
        saldo -= valor
        movimentacoes.append(f"Despesa: -{valor}")
    elif opcao == "3":
        print(f"Saldo atual: {saldo:.2f}")
    elif opcao == "4":
        print("Movimentações:")
        for movimentacao in movimentacoes:
            print(movimentacao)
        else:
            print("Nenhuma movimentação registrada.")
    elif opcao == "5":
        print("Saindo do programa...")
        break
    else:
        print("Opção inválida. Tente novamente.")