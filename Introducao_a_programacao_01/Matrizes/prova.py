import random

matriz = [[random.randint(0, 1) for _ in range(6)] for _ in range(6)]

for linha in matriz:
    print(linha)

linha = int(input("DIgite uma linha: "))
coluna = int(input("DIgite uma coluna: "))

mesma_coluna = 0
mesma_linha = 0
adjacente = 0
for i in matriz:
    if i[coluna - 1] == 1:
        mesma_coluna += 1

for i in matriz[linha - 1]:
    if i == 1:
        mesma_linha += 1
'''
for i in range(6):
    for j in range(6):
        if linha - 2 >= i >= linha and coluna - 2 <= j <= coluna:
            adjacente += 1
'''

print(mesma_linha)

print(mesma_coluna)

print(adjacente)
