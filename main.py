from auth import cadastrar_usuario, fazer_login

while True:
    print("\n=== SISTEMA DE LOGIN ===")
    print("1 - Cadastrar")
    print("2 - Login")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_usuario()

    elif opcao == "2":
        fazer_login()

    elif opcao == "3":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")