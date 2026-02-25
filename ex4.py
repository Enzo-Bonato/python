nome = input('Digite seu nome: ' )
idade = input('Qual é a sua idade?')

if nome == '' or idade == '':
    print('Voce deixou campos vazios')
else:
    print('Seu nome é {}'.format(nome))
    print('Seu nome invertido é {}'.format(nome[::-1]))
    if ' ' in nome:
        print('Seu nome tem espaços')
    else:
        print('Seu nome não tem espaços')
    print('Seu nome tem {} letras'.format(len(nome.replace(' ', ''))))
    print('A primeira letra do seu nome é {}'.format(nome[0]))
    print('A ultima letra do seu nome é {}'.format(nome[-1]))
