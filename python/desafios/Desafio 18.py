from math import sqrt

CA = float(input('Digite o cateto adjacente do seu triangulo: '))
CO = float(input('Digite o cateto oposto do seu triangulo: '))
HP = sqrt(CA**2+CO**2)
print('A hipotenusa do trianguilo de cateto adjacente {}m e cateto oposto {}m é {}m'.format(CA, CO, HP))