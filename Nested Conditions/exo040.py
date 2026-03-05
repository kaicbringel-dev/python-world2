n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
m = (n1+n2)/2
print('Tirando {:.1f} e {:.1f}, a média do aluno é {:.1f}'.format(n1, n2, m))
if m >= 7:
    print('O aluno está APROVADO')
elif m < 7 and m >= 4:
    print('O aluno está em RECUPERAÇÂO')
elif m < 4:
    print('O aluno está REPROVADO')