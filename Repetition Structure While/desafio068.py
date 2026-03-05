import random
print('=-'*15)
print('VAMOS JOGAR PAR OU ÍMPAR')
print('=-'*15)
cont = 0
while True:
    computador = random.randint(1, 10)
    jog = int(input('Diga um valor: '))
    pi = input('Par ou Ímpar? [P/I] ').strip().upper()
    resul = jog + computador
    if resul % 2 == 0:
        eo = 'P'
    else:
        eo = 'I'
    print('-'*30)
    print(f'Você jogou {jog} e o computador {computador}. Total de {resul} DEU {'PAR' if eo == 'P' else 'ÍMPAR'}')
    print('-'*30)
    if pi == eo:
        print('Você VENCEU!')
        print('Vamos jogar novamente...')
        cont += 1
    else:
        print('Você PERDEU!')
        break
print('=-'*15)
print(f'GAME OVER! Você venceu {cont} vezes.')