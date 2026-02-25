frase = 'O python é uma linguagem de programação multiparadigma. Python foi criado por guido van rossum'

i = 0
apareceuMaisVezes = 0
LApareceuMaisVezes = ''
while i <len(frase):
    letraAtual = frase[i]
    quantasVezes = frase.count(letraAtual)

    if apareceuMaisVezes < quantasVezes:
        apareceuMaisVezes = quantasVezes
        LApareceuMaisVezes = letraAtual
        
    i += 1