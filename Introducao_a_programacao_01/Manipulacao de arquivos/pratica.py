def exibir_descricao():
    with open("produtos.csv", "r", encoding="utf-8") as arquivo:
        categorias = []
        next(arquivo)
        for linha in arquivo:
            segunda_coluna = linha.split(",")[1]
            if segunda_coluna not in categorias:
                categorias.append(segunda_coluna)
        print(categorias)


def maior_valor():
    with open("produtos.csv", "r", encoding="utf-8") as arquivo:
        valores = []
        next(arquivo)
        for linha in arquivo:
            lista = linha.strip().split(",")
            valor = float(lista[2])
            valores.append(valor)
        print(max(valores))


def media_preco():
    with open("produtos.csv", "r", encoding="utf-8") as arquivo:
        valores = []
        next(arquivo)
        for linha in arquivo:
            lista = linha.strip().split(",")
            valor = float(lista[2])
            valores.append(valor)
        media = sum(valores) / len(valores)
        print(f'{media:.2f}')


def maior_noventa():
    with open("produtos.csv", "r", encoding="utf-8") as arquivo:
        next(arquivo)
        for linha in arquivo:
            lista = linha.strip().split(",")
            valor = float(lista[2])
            if valor >= 90:
                print(linha)


def adicionar_linha():
    with open("produtos.csv", "a", encoding="utf-8") as arquivo:
        item = input('Digite o novo produto: ')
        arquivo.write('\n')
        arquivo.write(item)


exibir_descricao()
maior_valor()
media_preco()
maior_noventa()
adicionar_linha()
