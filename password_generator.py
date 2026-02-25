import random

print('Bem vindo ao se gerador de senhas.')

chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*,.<>/?~'

quantidade_senhas = input('Quantas senhas você quer gerar?')
quantidade_senhas = int(quantidade_senhas)
tamanho_senha = input('Qual o tamnho da senha?')
tamanho_senha = int(tamanho_senha)

for senha in range(quantidade_senhas):
    senhas = ''
    for c in range (tamanho_senha):
        senhas += random.choice(chars)
    print(senhas)

print(quantidade_senhas, tamanho_senha)