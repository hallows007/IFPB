produtos = {
    "mouse": 80,
    "teclado": 150,
    "monitor": 1200,
    "headset": 250
}

pesquisa = input("Digite o nome do produto que você deseja consultar: ")
if pesquisa not in produtos:
    print('Produto não encontrado!')
else:
    print(f'{pesquisa}: {produtos.get(pesquisa)}')