cas = float(input('Digite o valor da casa: '))
sal = float(input('Digite o seu salário: '))
ano = int(input('Digite a quantidade de anos: '))
prest = cas / (ano*12)
print('Para pagar uma casa de R${:.2f} em {} anos a prestação será de {:.2f} '.format(cas, ano, prest))
if prest <= 0.30*sal:
    print('Empréstimo APROVADO!')
else:
    print('Empréstimo NEGADO!')