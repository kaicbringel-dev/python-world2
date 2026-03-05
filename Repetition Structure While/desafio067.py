
while True:
    print('-'*25)
    tab = int(input('Quer ver a tabuada de qual valor? '))
    print('-'*25)
    if tab < 0:
        break
    for c in range(1, 11):
        resul = tab * c
        print(f'{tab} x {c} = {resul}')
print('PROGRAMA TABUADA ENCERRADO. Volte Sempre!')