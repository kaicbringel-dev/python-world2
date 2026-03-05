from datetime import date
ano = int(input('Ano de Nascimento: '))
atual = date.today().year
idade = atual - ano
print('Quem nasceu em {} tem {} anos em 2026'.format(ano, idade))
if idade > 18:
    print('Você já deveria ter se alistado a {} anos.'.format(idade-18))
    print('Seu alistamento foi em {}'.format(atual + (18 - idade)))
elif idade < 18:
    print('Ainda faltam {} anos para o alistamento.'.format(18-idade))
    print('Seu alistamento será em {}'.format(atual + (idade - 18)))
elif idade == 18:
    print('Você tem que se alistar IMEDIATAMENTE')