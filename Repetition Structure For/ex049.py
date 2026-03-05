tabuada = int(input('Digite um número para ver sua tabuada: '))
cont = 0

for c in range(0 , 10):
    cont += 1
    result = tabuada * cont
    print('{} x {} = {}'.format(tabuada, cont, result))
