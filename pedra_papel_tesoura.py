import random

def play():
    user = input('Escolha pedra (R), papel(P) ou tesoura(S)').lower()
    computer = random.choice(['r', 'p', 's'])

    if user == computer:
        return 'Empatou'
    
    if ganhou(user, computer):
        return 'Ganhou!'
    
    return 'Perdeu!'

def ganhou(player, opponent):
    if (player == 'r' and opponent == 's') or (player == 's' and opponent == 'p') or (player == 'p' and opponent == 'r'):
        return True

print(play())    
