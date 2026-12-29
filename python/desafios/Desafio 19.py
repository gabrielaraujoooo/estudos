from math import sin, cos, tan, radians

n = float(input('Digite um ângulo: '))
n1 = sin(radians(n))
n2 = cos(radians(n))
n3 = tan(radians(n))
print('O seno do ângulo é {:.3f}, o cosseno do ângulo é {:.3f} e a tangente do ângulo é {:.3f}'.format(n1, n2, n3))