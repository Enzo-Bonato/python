import random

def guess(x):
    random_number = random.randint(1,x)
    guess = 0
    while guess != random_number:
        guess = int(input('Adivinhe o numero: '))
        if guess > random_number:
            print('O numero é menor.')
        elif guess < random_number:
            print('O numero é maior.')
    print(f'Parabens, voce acertou o numero {random_number}.')

def computer_guess(x):
    low = 1
    high = x
    feedback = ''
    while feedback != 'c':
        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low #pode ser high
        feedback = input(f'Se {guess} é maior (H), menor (L) e se for correto (C)').lower()
        if feedback == 'h':
            high = guess - 1
        elif feedback =='l':
            low = guess + 1
    print('O computador adivinhou o seu numero corretamente')


computer_guess(1000)