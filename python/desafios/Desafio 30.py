v = float(input('Qual a velocidade o carro estava? '))
if v > 80:
    R = (v - 80) * 7
    print('Você foi multado por excesso de velocidade em {:.2f} reais'.format(R))
else:
    print('Pode seguir viagem normalmente')
print('Tenha uma boa viagem!')