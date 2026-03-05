soma = 0
velho = 0
maior = 0
contmu = 0
for c in range (1, 5):
    print('----- {} PESSOA -----'.format(c))
    nome = input('NOME: ')
    idade = int(input('IDADE: '))
    sexo = input('SEXO [M/F]: ')
    soma += idade
    if sexo == 'M' or sexo == 'm':
        if maior < idade:
            maior = idade
            mnome = nome
    if idade < 20 and sexo == 'F' or sexo == 'f':
        contmu += 1
media = soma / c
print('A média de idade do grupo é de {} anos'.format(media))
print('O homem mais velho tem {} anos e se chama {}'.format(maior, mnome))
print('Ao todo são {} mulheres com menos de 20 anos'.format(contmu))