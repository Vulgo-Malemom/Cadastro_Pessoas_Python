def exibir_menu():
    print("\n=== Gestão de Pessoas ===")
    print("1. Cadastrar pessoa")
    print("2. Listar pessoas")
    print("3. Buscar pessoa")
    print("4. Atualizar pessoa")
    print("5. Remover pessoa")
    print("6. Encerrar sistema")


def ler_inteiro(prompt, minimo=None, maximo=None):
    while True:
        valor = input(prompt).strip()
        if not valor.isdigit():
            print("Entrada inválida. Digite um número inteiro.")
            continue
        valor = int(valor)
        if minimo is not None and valor < minimo:
            print(f"Digite um valor maior ou igual a {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"Digite um valor menor ou igual a {maximo}.")
            continue
        return valor


def cadastrar_pessoa(pessoas, proximo_id):
    print("\n--- Cadastro de Pessoa ---")
    nome = input("Nome: ").strip()
    if not nome:
        print("Nome não pode ficar vazio.")
        return None
    idade = ler_inteiro("Idade: ", minimo=0)
    email = input("Email: ").strip()

    pessoa = {
        "id": proximo_id,
        "nome": nome,
        "idade": idade,
        "email": email,
    }
    pessoas.append(pessoa)
    print(f"Pessoa cadastrada com ID {proximo_id}.")
    return proximo_id + 1

def main():
    pessoas = []
    proximo_id = 1

    while True:
        exibir_menu()
        opcao = ler_inteiro("Escolha uma opção: ", minimo=1, maximo=6)

        if opcao == 1:
            proximo_id = cadastrar_pessoa(pessoas, proximo_id) or proximo_id
        elif opcao == 2:
            listar_pessoas(pessoas)
        elif opcao == 3:
            buscar_pessoa(pessoas)
        elif opcao == 4:
            atualizar_pessoa(pessoas)
        elif opcao == 5:
            remover_pessoa(pessoas)
        elif opcao == 6:
            print("Encerrando o sistema. Até logo!")
            break


if __name__ == "__main__":
    main()
