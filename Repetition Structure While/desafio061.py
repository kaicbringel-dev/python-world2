print('Gerador de PA')
print('-='*10)
p = int(input('Primeiro termo: '))
r = int(input('Razão da PA: '))
termo = p
contador = 1
while contador <= 10:
    print('{} -> '.format(termo), end='')
    termo += r
    contador += 1
print('FIM') 