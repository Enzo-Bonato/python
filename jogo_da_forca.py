import random
from palavras import palavras
import string

def palavra_valida(palavras):
    word = random.choice(palavras)
    while '-' in word or ' ' in word:
        word = random.choice(palavras)

    return word.upper()

def forca():
    word = palavra_valida(palavras)
    letra_palavra = set(word)
    alfabeto = set(string.ascii_uppercase)
    letras_usadas = set()

    vidas= 15

    while len(letra_palavra) > 0 and vidas > 0:
        print(f'Você tem {vidas} vidas e já usou essas letras: ',' '.join(letras_usadas))

        #qual palavra é
        lista_palavra = [letra if letra in letras_usadas else '-' for letra in word]
        print('Palavra atual: ', ' '.join(lista_palavra))
        #user input
        letra_usuario = input('Digite uma letra: ').upper()
        if letra_usuario in alfabeto - letras_usadas:
            letras_usadas.add(letra_usuario)
            if letra_usuario in letra_palavra:
                letra_palavra.remove(letra_usuario)
            else:
                vidas = vidas -1
                print('Letra não está na palavra.')
        elif letra_usuario in letras_usadas:
            print('Você já usou essa letra, tente outra.')

        else:
            print('Erro digite um caractere valido')
    if vidas == 0:
        print('Você perdeu.')
    else:
        print(f'Você acertou a palavra {word}')

forca()
