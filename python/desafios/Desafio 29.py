import random

n = random.randint(0, 5)
print('Pensei em um número!')
j = int(input('Tente descobrir entre 0 a 5 qual número o computador pensou: '))
if n == j:
    print('Você venceu!')
else:
    print('Você perdeu, mais sorte na próxima vez!')