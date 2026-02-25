while True:
    hora = input('Digite a hora: ')
    try:
        horaInt = int(hora)
        break
    except ValueError:
        print('voce nao digitou uma hora valida. tente novamente.')
if horaInt > 4 and horaInt <= 12:
    print('Bom dia!')
elif horaInt > 12 and horaInt <= 18:
    print('Boa tarde!')
else:
    print('Boa noite!')