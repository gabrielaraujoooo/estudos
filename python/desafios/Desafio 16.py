D = int(input('Quantos dias alugados? '))
K = float(input('Quantos Km rodados?'))
R = (D*60)+(K*0.15)
print('O total a pagar é de \033[7;37;40mR${}\033[m'.format(R))