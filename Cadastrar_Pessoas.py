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


def listar_pessoas(pessoas):
    print("\n--- Lista de Pessoas ---")
    if not pessoas:
        print("Nenhuma pessoa cadastrada.")
        return
    for pessoa in pessoas:
        print(f"ID: {pessoa['id']} | Nome: {pessoa['nome']} | Idade: {pessoa['idade']} | Email: {pessoa['email']}")


def buscar_pessoa(pessoas):
    print("\n--- Buscar Pessoa ---")
    termo = input("Digite o nome ou ID: ").strip()
    if not termo:
        print("Termo de busca vazio.")
        return

    resultados = []
    if termo.isdigit():
        id_busca = int(termo)
        resultados = [p for p in pessoas if p["id"] == id_busca]
    else:
        resultados = [p for p in pessoas if termo.lower() in p["nome"].lower()]

    if resultados:
        for pessoa in resultados:
            print(f"ID: {pessoa['id']} | Nome: {pessoa['nome']} | Idade: {pessoa['idade']} | Email: {pessoa['email']}")
    else:
        print("Pessoa não encontrada.")


def encontrar_pessoa_por_id(pessoas, id_pesquisa):
    for pessoa in pessoas:
        if pessoa["id"] == id_pesquisa:
            return pessoa
    return None


def atualizar_pessoa(pessoas):
    print("\n--- Atualizar Pessoa ---")
    id_pessoa = ler_inteiro("Digite o ID da pessoa: ", minimo=1)
    pessoa = encontrar_pessoa_por_id(pessoas, id_pessoa)
    if pessoa is None:
        print("Pessoa não encontrada.")
        return

    print(f"Atualizando dados de {pessoa['nome']} (ID {pessoa['id']})")
    novo_nome = input("Novo nome (deixe vazio para manter): ").strip()
    if novo_nome:
        pessoa["nome"] = novo_nome
    novo_email = input("Novo email (deixe vazio para manter): ").strip()
    if novo_email:
        pessoa["email"] = novo_email
    idade_input = input("Nova idade (deixe vazio para manter): ").strip()
    if idade_input:
        if idade_input.isdigit():
            pessoa["idade"] = int(idade_input)
        else:
            print("Idade inválida. Mantendo o valor anterior.")

    print("Dados atualizados com sucesso.")


def remover_pessoa(pessoas):
    print("\n--- Remover Pessoa ---")
    id_pessoa = ler_inteiro("Digite o ID da pessoa a remover: ", minimo=1)
    pessoa = encontrar_pessoa_por_id(pessoas, id_pessoa)
    if pessoa is None:
        print("Pessoa não encontrada.")
        return

    pessoas.remove(pessoa)
    print(f"Pessoa com ID {id_pessoa} removida com sucesso.")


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
