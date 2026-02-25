def calculadora():
    print('Calculadora python')
    print('Escolha oque fazer.')
    print('1.Adição')
    print('2.Subtração')
    print('3.Multiplação')
    print('4.Divisão')
    print('5.Sair')

    while True:
        escolha = input('Digite sua escolha: ')

        if escolha in ('1', '2', '3', '4'):
            try:
                num1 =  input(print('Digite o primeiro numero'))
                num2 = input(print('Digite o segundo numero'))
                fnum1 = int(num1)
                fnum2 = int(num2)
                if escolha == '1':
                    adicao = fnum1 + fnum2
                    print(f'A adição dos numeros {num1} e {num2} é igual a {adicao}.')
                elif escolha == '2':
                    subtracao = fnum1 - fnum2
                    print(f'A subtração dos numeros {num1} e {num2} é igual a {subtracao}.')
                elif escolha == '3':
                    mult = fnum1 * fnum2
                    print(f'A multiplicação dos numeros {num1} e {num2} é igual a {mult}.')
                elif escolha == '4':
                    if num2 != 0:
                        divisao = fnum1 / fnum2
                        print(f'A divisão dos numeros {num1} e {num2} é igual a {divisao}.')
                    else:
                        print('Divisão por zero não é permitida.')
                else:
                    print('Saindo da calculadora')
                    break
            except ValueError:
                print('Por favor digite o numero referente a sua escolha.')    
calculadora()