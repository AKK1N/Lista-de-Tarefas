def exibir_menu():
    print("\n--- MENU DE TAREFAS ---")
    print("1. Adicionar Tarefa")
    print("2. Listar Tarefas")
    print("3. Remover Tarefa")
    print("4. Sair")

def main():
    tarefas = []
    
    while True:
        exibir_menu()
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            tarefa = input("Digite a nova tarefa: ")
            tarefas.append(tarefa)
            print("Tarefa adicionada com sucesso!")
        
        elif escolha == '2':
            print("\nSua Lista de Tarefas:")
            if not tarefas:
                print("A lista está vazia.")
            for i, tarefa in enumerate(tarefas, 1):
                print(f"{i}. {tarefa}")
        
        elif escolha == '3':
            if tarefas:
                try:
                    indice = int(input("Digite o número da tarefa para remover: ")) - 1
                    removida = tarefas.pop(indice)
                    print(f"Tarefa '{removida}' removida!")
                except (ValueError, IndexError):
                    print("Número inválido.")
            else:
                print("Nada para remover.")

        elif escolha == '4':
            print("Encerrando o programa. Até logo!")
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    main()