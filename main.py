# Sistema de cadastro - demonstração de estruturas - SENAI

# Dicionário para armazenar os dados de forma organizada
cadastro_pessoas = {}

def mostrar_menu():
    print("\nO que você deseja fazer?")
    print("1. Cadastrar nova pessoa")
    print("2. Mostrar todos os cadastros")
    print("3. Sair do sistema")


def cadastrar_pessoa():
    # Pega o nome e idade do usuário pela função input
    print("\nNovo Cadastro")
    nome = input("Digite o nome da pessoa: ")

    try:
        idade = int(input(f"Digite a idade de {nome}: "))
    except ValueError:
        # Tratamento simples para garantir que a idade seja válida
        print("Idade inválida! O cadastro não foi realizado.")
        print("---------------------------------")
        return

    cadastro_pessoas[nome] = idade
    print(f"Pessoa '{nome}' cadastrada com sucesso.")


def mostrar_cadastros():
    # Mostra os cadastros
    print("\nRELATÓRIO DE CADASTROS")

    if not cadastro_pessoas:
        print("Ainda não há ninguém cadastrado.")
    else:
        # Laço for, percorre e analisa cada cadastro
        for nome, idade in cadastro_pessoas.items():

            # Análise condicional dentro do loop
            if idade >= 18:
                status = "Maior de Idade"
                print(f"-> {nome} ({idade} anos): {status}.")
            else:
                status = "Menor de Idade"
                print(f"-> {nome} ({idade} anos): {status}. (Requer responsável!)")


def executar_sistema():
    print("Sistema de Cadastro")

    # Laço while é basicamente o coração do programa, que o mantém ativo
    rodando = True
    while rodando:
        mostrar_menu()

        # O input recebe o dado como string
        try:
            escolha = int(input("Digite sua opção (1, 2 ou 3): "))
        except ValueError:
            print("Opção inválida! Por favor, digite um número (1, 2 ou 3).")
            print("---------------------------------")
            continue  # Volta para o início do loop

        # Estruturas if, elif, else: gerencia as opções
        if escolha == 1:
            cadastrar_pessoa()

        elif escolha == 2:
            mostrar_cadastros()

        elif escolha == 3:
            # Condição de saída
            print("Até logo! O programa foi encerrado.")
            rodando = False  # Deixa a condição do 'while' falsa, encerrando o loop

        else:
            print("Opção inválida! Escolha 1, 2 ou 3.")

        # Linha para dividir
        if rodando:
            print("---------------------------------")


# Ponto de entrada do programa
executar_sistema()