n = str(input('Digite seu nome: ')).strip
print('Seu nome em maiúscula é {}'.format(n.upper()))
print('Seu nome em minúscula é {}'.format(n.lower()))
print('Seu nome tem ao todo {} letras'.format(len(nome)-nome.count(' ')))
print('Seu primeiro nome tem {} letras'.format(n.find(' ')))