nome = 'Enzo'
indice = 0
novoNome = ''

while indice < len(nome):
    letra = nome[indice]
    novoNome += f'*{letra}'
    indice += 1

print(novoNome)
