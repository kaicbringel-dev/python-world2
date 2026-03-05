cont = 0
maior = 0
midade = 0
meidade = 0
for c in range(1, 8):
    cont += 1
    ano = int(input('Em que ano a {} pessoa nasceu? '.format(cont)))
    if ano > maior:
        maior == ano
    if ano <= 2008 :
        midade += 1
    else:
        meidade += 1
print('Ao todo tivemos {} pessoas maiores de idade'.format(midade))
print('E também tivemos {} pessoas menores de idade'.format(meidade))