nome = input('Dgite o seu nome: ')

if len(nome) < 5:
    print('Seu nome é curto.')
elif len(nome) >= 5 and len(nome) <=7:
    print('Seu nome é de tamanho normal.')
else:
    print('Seu nome é grande.')
    