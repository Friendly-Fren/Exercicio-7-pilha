def menu_sanduiche():
    pilha = []

    while True:
        print("\n🍔 Menu do Sanduíche 🍞")
        print("1 - Adicionar ingrediente")
        print("2 - Remover ingrediente (do topo)")
        print("3 - Ver último ingrediente adicionado")
        print("4 - Mostrar sanduíche")
        print("5 - Finalizar pedido")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            ingrediente = input("Digite o nome do ingrediente: ")
            pilha.append(ingrediente)
            print(f"✅ {ingrediente} adicionado ao sanduíche.")

        elif opcao == "2":
            if pilha:
                removido = pilha.pop()
                print(f"❌ Ingrediente removido: {removido}")
            else:
                print("⚠️ O sanduíche está vazio. Nenhum ingrediente para remover.")

        elif opcao == "3":
            if pilha:
                print(f"🔍 Último ingrediente adicionado: {pilha[-1]}")
            else:
                print("⚠️ O sanduíche está vazio.")

        elif opcao == "4":
            if pilha:
                print("\n🥪 Sanduíche montado (do pão de baixo ao topo):")
                print("Pão de baixo")
                for ingrediente in pilha:
                    print(f" - {ingrediente}")
                print("Pão de cima")
            else:
                print("⚠️ Nenhum ingrediente no sanduíche ainda.")

        elif opcao == "5":
            print("\n🧾 Pedido finalizado! Bom apetite!")
            break

        else:
            print("❌ Opção inválida. Tente novamente.")

menu_sanduiche()