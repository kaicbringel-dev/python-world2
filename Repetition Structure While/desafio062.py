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
print('PAUSA')
mais = int(input('Quantos termos você quer mostrar a mais? '))
while mais != 0:
    novo = mais+(contador-1)
    while contador <= novo:
        print('{} -> '.format(termo), end='')
        termo += r
        contador += 1
    print('PAUSA')
    mais = int(input('Quantos termos você quer mostrar a mais? '))
print('Progressão finalizada com {} termos mostrados.'.format(contador-1))
