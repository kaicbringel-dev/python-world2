print('===========LOJAS GUANABARA===========')
preco = float(input('Preço das compras: R$'))
pagamento = int(input('FORMAS DE PAGAMENTO \n[ 1 ] à vista dinheiro/cheque\n[ 2 ] à vista cartão\n[ 3 ] 2x no cartão\n[ 4 ] 3x ou mais no cartão\nQual é a opção? '))
if pagamento == 1:
    total = preco - (preco * 10 / 100)
elif pagamento == 2:
    total = preco - (preco * 5 / 100)
elif pagamento == 3:
    total = preco
    parcela = total / 2
    print('Sua compra será parcelada em 2x de {:.2f}'.format(parcela))
elif pagamento == 4:
    total = preco + (preco * 0.20)
    totparc = int(input('Quantas parcelas? '))
    parcela = total / totparc
    print('Sua compra será parcelada em {}x de R${:2.f} COM JUROS'.format(totparc, parcela))
print('Sua compra de R${:.2f} vai custar {:.2f} no final.'.format(preco, total))