peso = float(input('Qual é o peso? (Kg) '))
alt = float(input('Qual é a sua altura? (m) '))
imc = peso / (alt**2)
print('O IMC dessa pessoa é de {:.1f}'.format(imc))
if imc < 18.5:
    print('Você está ABAIXO DO PESO normal')
elif imc >= 18.5 and imc < 25:
    print('Você está no PESO IDEAL')
elif imc >= 25 and imc < 30:
    print('Você está com SOBREPESO')
elif imc >= 30 and imc < 40:
    print('Você está com OBESIDADE')
elif imc > 40:
    print('Você está com OBESIDADERA MÓRBIDA')