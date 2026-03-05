n = int(input('Digite um número: '))
cont = 0 
for c in range(1, n+1):
    if (n % c == 0):
        print('\033[33m',c,'\033[m' , end='')
        cont += 1
    else:
        print('\33[31m',c,'\33[m', end  ='')
print('\nO número {} foi divisível {} vezes'.format(n, cont))
if cont > 2:
    print('E por isso ele NÃO É PRIMO!')
else:
    print('E por isso ele É PRIMO!') 
