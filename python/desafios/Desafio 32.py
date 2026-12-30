km = float(input('Quantos Km terá a sua viagem? '))
if km > 200:
    print('A sua viagem custará {:.2f} reais'.format(km * 0.45))
else:
    print('A sua viagem custará {:.2f} reais'.format(km * 0.50))