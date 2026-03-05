import random
lista = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sorteado = random.choice(lista)
print('Sou seu computador... ')
print('Acabei de pensar em um número entre 0 e 10.')
print('Será que você consegue adivinhar qual foi? ')
resp = int(input('Qual é o seu palpite? '))
count = 1
while resp != sorteado:
    if resp < sorteado:
        print('Mais... Tente mais uma vez.')
    else:
        print('Menos... Tente mais uma vez.')
    resp = int(input('Qual é o seu palpite? '))
    count += 1
if count == 1:
    print('UAU! Acertou de primeira. Parabéns! ')
else:
    print('Acertou com {} tentivas. Parabéns! '.format(count))