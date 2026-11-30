nome = input("Digite seu nome: ")
matricula = input("Digite a matricula: ")
email = input("Digite o email: ")
idade = int(input("Digite a idade: "))
notas = float(input("Digite a nota: "))

pessoa = {
    "nome": nome,
    "matricula": matricula,
    "email": email,
    "idade": idade,
    "notas": notas,

}

for i in pessoa:
    print(f'{i}: {pessoa.get(i)}')
