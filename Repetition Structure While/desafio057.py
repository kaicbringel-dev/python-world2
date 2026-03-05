sexo = input('Informe seu sexo: [M/F] ').upper()
while sexo not in 'MmFf':
    sexo = input('Dados inválidos. Por favor, informe seu sexo: ')
print('Sexo {} registrado com sucesso!'.format(sexo))