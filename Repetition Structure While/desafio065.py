cont = 'S'
contador = maior = menor = soma = 0
while cont == 'S':
    n = int(input('Digite um número: '))
    cont = input('Quer continuar? [S/N] ').upper()
    contador += 1
    soma += n 
    if contador == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
media = soma/contador
print('Você digitou {} números e a média foi {}\nO maior valor foi {} e o menor foi {}'.format(contador, media, maior, menor))
    