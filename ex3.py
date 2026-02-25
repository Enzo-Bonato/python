pvalor = input('Digite um valor:')
svalor = input('Digite outro valor:')

if pvalor > svalor: 
    print('O primeiro valor {}, é maior que o segundo valor {}.'.format(pvalor, svalor))
elif pvalor < svalor:
    print('O segundo valor {}, é maior que o primeiro valor {}.'.format(svalor, pvalor))
else:
    print('Os dois valores são iguais: {} = {}.'.format(pvalor, svalor))