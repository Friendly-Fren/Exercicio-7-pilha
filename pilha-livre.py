def menu_navegacao():
    historico = []

    while True:
        print("\n🌐 Menu do Histórico de Navegação")
        print("1 - Visitar nova página")
        print("2 - Voltar à página anterior")
        print("3 - Ver página atual")
        print("4 - Mostrar histórico completo")
        print("5 - Encerrar navegação")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            pagina = input("Digite o endereço ou nome da página: ")
            historico.append(pagina)
            print(f"✅ Página visitada: {pagina}")

        elif opcao == "2":
            if historico:
                pagina_removida = historico.pop()
                print(f"↩️ Voltando... Página removida do topo: {pagina_removida}")
            else:
                print("⚠️ Nenhuma página para voltar. Histórico vazio.")

        elif opcao == "3":
            if historico:
                print(f"🔍 Página atual: {historico[-1]}")
            else:
                print("⚠️ Nenhuma página visitada ainda.")

        elif opcao == "4":
            if historico:
                print("\n📜 Histórico de navegação (da primeira à última):")
                for i, pagina in enumerate(historico, start=1):
                    print(f"{i}. {pagina}")
            else:
                print("⚠️ Histórico vazio.")

        elif opcao == "5":
            print("\n🧾 Navegação encerrada. Até a próxima!")
            break

        else:
            print("❌ Opção inválida. Tente novamente.")

menu_navegacao()