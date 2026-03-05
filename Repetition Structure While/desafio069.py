contI = contH = contM = 0
while True:
    print('-'*20)
    print('   CADASTRE UMA PESSOA   ')
    print('-'*20)
    idade = int(input('Idade: '))
    sexo = input('Sexo: [M/F] ').strip().upper()
    print('-'*20)
    resp = input('Quer continuar? [S/N] ' ).strip().upper()
    if idade > 18:
        contI += 1
    if sexo == 'M':
        contH += 1
    if sexo == 'F' and idade < 20:
        contM +=1
    if resp == 'N':
        break
print(f'Total de pessoas com mais de 18 anos: {contI}')
print(f'Ao todo temos {contH} homens cadastrados')
print(f'E temos {contM} mulheres com menos de 20 anos')