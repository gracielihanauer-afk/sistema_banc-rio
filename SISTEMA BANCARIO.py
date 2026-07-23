def menu():
    while True:
        print("=== SISTEMA BANCARIO ===")
        print("1. Criar conta")
        print("2. Consultar saldo")
        print("3. Depositar dinheiro")
        print("4. Retirar dinheiro")
        print("5. Sair")

        opcao = input("Seleccione uma opção: ")

        if opcao == "1":
            criar_conta()
        elif opcao == "2":
            consultar_saldo()
        elif opcao == "3":
            depositar_dinheiro()
        elif opcao == "4":
            retirar_dinheiro()
        elif opcao == "5":
            print("Obrigado por usar o sistema bancário.")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")
