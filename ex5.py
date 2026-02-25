while True:
    inputNum = input('Digite um numero inteiro: ')
    try:
        numInt = int(inputNum)
        break
    except ValueError:
        print('Voce nao digitou um numero inteiro. Tente novamente.')
if numInt % 2 == 0:
    print(f'O numero {numInt} e par.')
else:
    print(f'O numero {numInt} e impar.')
    