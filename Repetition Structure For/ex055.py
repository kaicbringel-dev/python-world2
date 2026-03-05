mpeso = 0
mepeso = 1000
for c in range(1, 6):
    peso = float(input('Peso da {} pessoa: '.format(c)))
    if peso > mpeso:
        mpeso = peso
    elif peso < mepeso:
        mepeso = peso
print('O maior peso lido foi: {}kg'.format(mpeso))
print('O menor peso lido foi: {}kg'.format(mepeso)) 


#FORMA DO GUANABARA

maior = 0
menor = 0
for c in range(1, 6):
    peso = float(input('Peso da {} pessoa: '.format(c)))
    if c == 1:
        menor = c
        maior = c
    if peso > maior:
        maior = peso
    elif peso < menor:
        menor = peso
print('O maior peso lido foi: {}kg'.format(maior))
print('O menor peso lido foi: {}kg'.format(menor)) 
