import time
import sys

from jsonzinho import carregar_tarefas, salvar_tarefas

def loading():
    total = 30

    for i in range(total + 1):
        porcentagem = int((i / total) * 100)

        barra = "█" * i + "░" * (total - i)

        sys.stdout.write(
            f"\r\033[1mIniciando o Task.Ly...\033[0m[{barra}] {porcentagem}% "
        )

        sys.stdout.flush()

        time.sleep(0.1)

    print("\n\033[1mSistema pronto. Bem vindo!\033[0m\n")


tarefas = carregar_tarefas()

def op1(tarefas):

    if not tarefas:
        print("\n\033[1;37;41mSem Tarefas\033[0m")
    else:
        for tarefa in tarefas:
            print(tarefa)


def op2 (tarefas):

    dt = str(input("Digite a data (DD/MM/AAAA): "))
    trf = str(input("Digite sua tarefa: "))

    tarefas.append({
        "Data": dt,
        "Tarefa": trf,
        "Concluída": False
    })

    salvar_tarefas(tarefas)
    print("\n\033[1;37;42m Tarefa Adicionada com SUCESSO! \033[0m")


def escolher_tarefa(tarefas):
    for i, tarefa in enumerate(tarefas):
        print(f'{i + 1} - {tarefa}')
    escolha = int(input("Digite o número correspondente à tarefa desejada: ")) - 1
    return escolha

def menu():
    while True:
        print("1 - \033[1m Ver minhas tarefas        \033[0m")
        print("2 - \033[1m Adicionar uma nova tarefa \033[0m")
        print("3 - \033[1m Concluir uma tarefa       \033[0m")
        print("4 - \033[1m Deletar tarefa            \033[0m")
        print("5 - \033[1m Sair                      \033[0m")

        user_choice = int(input("\nSelecione a opção desejada: "))

        if user_choice == 1:
            op1(tarefas)

        elif user_choice == 2:
            op2(tarefas)

        elif user_choice == 3:
            if not tarefas:
                print("\nVocê não tem tarefas adicionadas na agenda\n")
            else:
                indice = escolher_tarefa(tarefas)
                tarefas[indice]['Concluída'] = True
                salvar_tarefas(tarefas)

        elif user_choice == 4:
            if not tarefas:
                print("\nVocê não tem tarefas adicionadas na agenda\n")
            else:
                indice = escolher_tarefa(tarefas)
                tarefas.pop(indice)
                salvar_tarefas(tarefas)
                print("\n\033[1m Removido \033[0m\n")

        if user_choice == 5:
            palavra = "\033[1mPrograma Encerrado com sucesso, até mais\033[0m"
            for letra in palavra:
                print(letra, end="", flush=True)
                time.sleep(0.1)
            break



loading()
menu()

        
