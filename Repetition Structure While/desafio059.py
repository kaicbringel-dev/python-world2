from time import sleep
maior = 0
v1 = int(input('Primeiro valor: '))
v2 = int(input('Segundo valor: '))
resp = int(input('   [ 1 ] Somar \n   [ 2 ] Multiplicar \n   [ 3 ] Maior \n   [ 4 ] Novos números \n   [ 5 ] Sair do programa\n>>>>> Qual é a sua opção? '))
while resp != 5:
    if resp == 1:
        print('O resultado de {} + {} é {}'.format(v1, v2, (v1+v2)))
        sleep(2)
    elif resp == 2:
        print('O resultado de {} x {} é {}'.format(v1, v2, (v1*v2)))
        sleep(2)
    elif resp == 3:
        if v1 > v2:
            maior = v1
        else:
            maior = v2
        print('Entre {} e {} o maior valor é: {}'.format(v1, v2, maior))
        sleep(2)
    elif resp == 4:
        print('Informe os números novamente:')
        v1 = int(input('Primeiro valor: '))
        v2 = int(input('Segundo valor: '))
        sleep(1)
    else:
        print('Opção Inválida. Tente novamente')
        sleep(2)
    print('=-==-==-==-==-==-==-==-==-==-=s')
    resp = int(input('   [ 1 ] Somar \n   [ 2 ] Multiplicar \n   [ 3 ] Maior \n   [ 4 ] Novos números \n   [ 5 ] Sair do programa\n>>>>> Qual é a sua opção? '))
print('Fim do programa! Volte sempre!')