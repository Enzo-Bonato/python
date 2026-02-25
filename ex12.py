import os

listaDeCompra = []

while True:
    print('Selecione uma opção: ')
    print('[i]nserir [a]pagar [l]istar')

    acao = input('> ').strip().lower()
    print(type(acao), repr(acao))

    if acao == 'i':
        os.system('cls')
        item = input('Valor: ')
        listaDeCompra.append(item)

    elif acao == 'a':
        os.system('cls')
        rItem = input('Valor: ')
        listaDeCompra.remove(rItem)
    elif acao == 'l':
        os.system('cls')
        print(listaDeCompra)
    else: 
        os.system('cls')        
        print('Escolha entre as opções disponiveis')
