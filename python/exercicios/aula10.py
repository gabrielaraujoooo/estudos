n = float(input('Digite um número:'))
n1 = float(input('Outro número: '))
n2 = str(input('Digite A para + e B para -: ')).strip().upper()
if n2 == 'A':
    print(n + n1)
else:
    print(n - n1)
print('Boa prova!')