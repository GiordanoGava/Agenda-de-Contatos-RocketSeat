def adicionar_contato(nome, telefone, email):
    # Adiciona um novo contato
    novocontato = {"Nome": nome, "Telefone": telefone, "Email": email, "Favorito": False}
    contatos.append(novocontato)
    return

def listar_contatos(contatos):
    # Lista todos os contatos salvos
    print("Essa é a sua lista de contatos: \n")
    for i, contato in enumerate(contatos, start=1):
        print(f"Contato {i}")
        print(f"Nome: {contato['Nome']}")
        print(f"Telefone: {contato['Telefone']}")
        print(f"Email: {contato['Email']}")
        print()

def editar_contatos(contatos, indice):
    if 0 <= indice < len(contatos):
        while True:
            print("\nO que deseja editar?")
            print("1 - Nome")
            print("2 - Telefone")
            print("3 - Email")
            print("0 - Voltar ao menu principal")

            escolha = int(input("Escolha: "))  # input DENTRO do loop

            if escolha == 0:
                break
            elif escolha == 1:
                novo_nome = input("Novo nome: ")
                contatos[indice]["Nome"] = novo_nome
                print("Nome atualizado!")
            elif escolha == 2:
                novo_telefone = input("Novo telefone: ")
                contatos[indice]["Telefone"] = novo_telefone
                print("Telefone atualizado!")
            elif escolha == 3:
                novo_email = input("Novo email: ")
                contatos[indice]["Email"] = novo_email
                print("Email atualizado!")
            else:
                print("Opção inválida!")
    else:
        print("Índice inválido!")

def favoritar_contato(contatos, indice):
    if 0 <= indice < len(contatos):
        # Já adiciona direto ao entrar na função
        if not contatos[indice]["Favorito"]:
            contatos[indice]["Favorito"] = True
            contatos_favoritos.append(contatos[indice])
            print("Contato favoritado!")
        else:
            print("Contato já está nos favoritos!")

        while True:
            listar_contatos_favoritos(contatos_favoritos)  # mostra lista atualizada
            print("1 - Remover favorito")
            print("0 - Voltar ao menu principal")

            escolha = int(input("Escolha: "))

            if escolha == 0:
                break
            elif escolha == 1:
                remover_favorito = int(input("Digite o número do contato a remover: ")) - 1
                if 0 <= remover_favorito < len(contatos_favoritos):
                    contatos_favoritos[remover_favorito]["Favorito"] = False
                    contatos_favoritos.pop(remover_favorito)
                    print("Contato removido dos favoritos!")
                else:
                    print("Índice inválido!")
            else:
                print("Opção inválida!")
    else:
        print("Índice inválido!")

def listar_contatos_favoritos(contatos_favoritos):
    # Lista todos os contatos favoritos
    print("Essa é a sua lista de contatos favoritos : \n")
    for i, contatos_favoritos in enumerate(contatos_favoritos, start=1):
        print(f"Contato {i}")
        print(f"Nome: {contatos_favoritos['Nome']}")
        print(f"Telefone: {contatos_favoritos['Telefone']}")
        print(f"Email: {contatos_favoritos['Email']}")
        print()

def deletar_contato(contatos, indice):
    if 0 <= indice < len(contatos):
        while True:
            listar_contatos(contatos)
            print("Qual contato você deseja deletar?")
            print("0 - Voltar ao menu principal")

            escolha = int(input("Escolha: "))

            if escolha == 0:
                break
            elif escolha == indice + 1:
                contatos.pop(indice)
                print("Contato deletado!")
                break
    else:
        print("Índice inválido!")


# Lista de contatos
contatos = []

# Lista de contatos favoritos
contatos_favoritos = []

while True:
    print("=======================================\n")
    print("1. Salvar novo contato")
    print("2. Listar contatos")
    print("3. Editar contato")
    print("4. Favoritar contato")
    print("5. Listar contatos favoritos")
    print("6. Deletar contato")
    print("7. Sair da agenda de contatos\n")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do contato: ")
        telefone = input("Digite o telefone do contato: ")
        email = input("Digite o email do contato: ")

        adicionar_contato(nome, telefone, email)
    elif opcao == "2":
        listar_contatos(contatos)
    elif opcao == "3":
        listar_contatos(contatos)
        indice = int(input("Digite o número do contato a ser editado: ")) - 1
        editar_contatos(contatos, indice)
    elif opcao == "4":
        listar_contatos(contatos)
        telefone = int(input("Digite o número do contato a ser favoritado: ")) - 1
        favoritar_contato(contatos, telefone)
    elif opcao == "5":
        listar_contatos_favoritos(contatos_favoritos)
    elif opcao == "6":
        listar_contatos(contatos)
        indice = int(input("Digite o número do contato a ser deletado: ")) - 1
        deletar_contato(contatos, indice)
    elif opcao == "7":
        print("Saindo da agenda de contatos...")
    else:
        print("Opção inválida!")