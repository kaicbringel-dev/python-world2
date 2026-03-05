
# - Importando biblioteca
'''from math import factorial
n = int(input('Digite um número para\ncalcular seu Fatorial: '))
f = factorial(n)
print('Calculando {}! = {}'.format(n, f))
'''

# - Utilizando sem importar biblioteca
n = int(input('Digite um número para\ncalcular seu Fatorial: '))
c = n
f = 1
print('Calculando {}! = '.format(n), end='')
while c > 0:
    print('{}'.format(c), end='')
    print(' x ' if c > 1 else ' = ', end='')
    f = f * c
    c -= 1
print('{}'.format(f))
