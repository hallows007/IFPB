produtos = {

}

for i in range(3):
    produto = []
    nome = input("Digite o nome do produto: ")
    descricao = input("Digite a descrição do produto: ")
    preco = float(input("Digite o preço do produto: "))
    produto.append(descricao)
    produto.append(preco)
    produtos[nome] = produto

precos = []

for i in produtos:
    precos.append(produtos[i][1])

for i in precos:
    media = sum(precos) / len(precos)
    if i >= media:
        print(i)
