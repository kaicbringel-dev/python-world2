print('='*30)
print('{:^30}'.format('BANCO CEV'))
print('='*30)
# temos R$50 , R$20 , R$10 , R$1
cinquenta = vinte = dez = um = resto = 0
while True:
    sacar = int(input('Que valor você quer sacar? R$'))
    if sacar >= 50:
        cinquenta = sacar // 50
        resto = sacar % 50
        print(f'Total de {cinquenta} cédulas de R$50')
        if resto >= 20:
            vinte = resto // 20
            resto = resto % 20
            print(f'Total de {vinte} cédulas de R$20')
            if resto >= 10:
                dez = resto // 10
                resto = resto % 10
                print(f'Total de {dez} cédulas de R$10')
                if resto <= 10:
                    um = resto // 1
                    resto = resto % 1
                    print(f'Total de {um} cédulas de R$1')
        elif resto >= 10:
                dez = resto // 10
                resto = resto % 10
                print(f'Total de {dez} cédulas de R$10')
                if resto <= 10:
                    um = resto // 1
                    resto = resto % 1
                    print(f'Total de {um} cédulas de R$1')
        elif resto < 9:
            um = resto // 1
            resto = resto % 1
            print(f'Total de {um} cédulas de R$1')
    elif sacar < 50:
        vinte = sacar // 20
        resto = sacar % 20
        print(f'Total de {vinte} cédulas de R$20')
        if resto >= 10:
            dez = resto // 10
            resto = resto % 10
            print(f'Total de {dez} cédulas de R$10')
            if resto < 10:
                um = resto // 1
                resto = resto % 1
                print(f'Total de {um} cédulas de R$1')
        elif resto < 10:
            um = resto // 1
            resto = resto % 1
            print(f'Total de {um} cédulas de R$1')
    elif sacar < 20:
        dez = sacar // 10
        resto = sacar % 10
        print(f'Total de {dez} cédulas de R$10')
        if resto < 10:
            um = resto // 1
            resto = resto % 1
            print(f'Total de {um} cédulas de R$1')
    elif sacar < 10:
        um = sacar // 1
        resto = sacar % 1
        print(f'Total de {um} cédulas de R$1') 
    break
print('='*30)
print('Volte sempre ao BANCO CEV! Tenha um bom dia!')


        
