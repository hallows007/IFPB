frequencia = {

}

palavras = []

while True:
    palavra = input("Digite uma palavra: ")
    if palavra == "fim":
        break
    palavras.append(palavra)
    if palavra not in frequencia:
        frequencia[palavra] = 1
    else:
        frequencia[palavra] += 1



print(frequencia)