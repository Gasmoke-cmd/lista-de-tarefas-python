tarefas = []

while True:
    print("\n=== Lista de Tarefas ===")
    print("1- Adicionar tarefa")
    print("2- Listar tarefas")
    print("3- Remover tarefa")
    print("4- Editar tarefa")
    print("5- Sair")

    opcao = input("Escolha uma opção: ")

    # opção 1
    if opcao == "1":
        tarefa = input("Digite a nova tarefa: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada!")

    # opção 2
    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas cadastradas:")
            for i, tarefa in enumerate(tarefas):
                print(i + 1, "-", tarefa)

    # opção 3
    elif opcao == "3":
        if len(tarefas) == 0:
            print("Nenhuma tarefa para remover.")
        else:
            numero = int(input("Digite o número da tarefa para remover: "))
            if 0 < numero <= len(tarefas):
                tarefas.pop(numero - 1)
                print("Tarefa removida!")
            else:
                print("Número inválido.")

    # opção 4
    elif opcao == "4":
        if len(tarefas) == 0:
            print("Nenhuma tarefa para editar.")
        else:
            numero = int(input("Digite o número da tarefa para editar: "))
            if 0 < numero <= len(tarefas):
                nova_tarefa = input("Digite a nova descrição da tarefa: ")
                tarefas[numero - 1] = nova_tarefa
                print("Tarefa editada!")
            else:
                print("Número inválido.")

    # opção 5
    elif opcao == "5":
        print("Saindo...")
        break

    else:
        print("Opção inválida. Tente novamente.")