ano = int(input('Em que ano você está? '))
if ano % 4 == 0 and (ano % 100 != 0 or ano % 400 == 0):
    print('Você está em um ano bissexto!')
else:
    print('Você não está em um ano bissexto!')