salario = float(input('Qual é o seu salário? '))
if salario > 1250:
    print('Você recebeu um aumento seu novo salário é de {:.2f} reais'.format(salario * 1.10))
else:
    print('Você recebeu um aumento seu novo salário é de {:.2f} reais'.format(salario * 1.15))