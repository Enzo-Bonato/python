#407.667.870-28

cpf = '04398186212'
noveDigitos = cpf [:9]
contadorRegressivo1 = 10

resultadoDigito1 = 0
for digito in noveDigitos:
    resultadoDigito1 += int(digito) * contadorRegressivo1
    contadorRegressivo1 -= 1


pDigito = (resultadoDigito1 * 10) % 11
pDigito = pDigito if pDigito <= 9 else 0
print(pDigito)

dezDigitos = cpf[:10]
contadorRegressivo2 = 11
resultadoDigito2 = 0

for digito in dezDigitos:
    resultadoDigito2 += int(digito) * contadorRegressivo2
    contadorRegressivo2 -= 1

sDigito = (resultadoDigito2 * 10) % 11
sDigito = sDigito if sDigito <= 9 else 0
print(sDigito)