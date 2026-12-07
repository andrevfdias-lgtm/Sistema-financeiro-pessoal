print("=====BEM VINDO=====\n")

nome = input("Digite o seu nome: ")

print(f"Olá {nome}!")

print("=====MENU DE FINANÇAS=====\n")

print("1 - Adicionar receita")
print("2 - Adicionar despesa")
print("3 - Consultar saldo")
print("4 - Sair")

opcao = input("Escolha uma opção (1-4): ")


if opcao == "1":
    print("=====ADICIONAR RECEITA=====\n")

    salario = float(input("Digite o seu salario/lucro empresa: "))
    freelance = float(input("Digite o dinheiro recebido em freelance: "))
    investimentos =  float(input("Digite o dinheiro recebido em investimentos: "))
    vendas =  float(input("Digite o dinheiro recebido em vendas de produtos: "))
    presentes = float(input("Digite o dinheiro recebido em presente: "))
    outros = float(input("Digite outras receitas: "))

    total_receitas = salario + freelance + investimentos + vendas + presentes + outros

    print(f"O valor total de receitas foi: {total_receitas} ")

