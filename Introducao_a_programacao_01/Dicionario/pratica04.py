produtos = {

}


for i in range(2):
    produto = []
    produto_nome = input("Digite o nome do produto: ")
    produto_qtd = int(input("Digite a quantidaded no estoque: "))
    produto_valor = float(input("Digite o valor unitario desse produto: "))
    produto.append(produto_qtd)
    produto.append(produto_valor)
    produtos[produto_nome] = produto

for i in produtos:
    total = produtos[i][0] * produtos[i][1]
    print(f'{i}: total= R${total}')