print('-'*20)
print('{:^20}'.format('SUPER BARATÃO'))
print('-'*20)
soma = m1000 = cheap = contador = 0
barato = ''
while True:
    produto = input('Nome do produto: ').strip()
    preco = float(input('Preço: R$'))
    contador += 1
    resp = input('Quer continuar? [S/N] ').upper().strip()
    soma += preco
    if contador == 1:
        cheap = preco
        barato = produto
    if preco < cheap:
        cheap = preco
        barato = produto
    if preco > 1000:
        m1000 += 1
    if resp == 'N':
        break
print('-'*10,'FIM DO PROGRAMA','-'*10)
print(f'O total da compra foi R${soma}')
print(f'Temos {m1000} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi {barato} que custa R${cheap}')