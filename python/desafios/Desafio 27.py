n = str(input('Digite uma frase: '))
print('Quantas vezes aparece a letra a? {}'.format(n.lower().count('a')))
print('O primeiro A aparece na posição? {}'.format(n.lower().find('a')+1))
print('O último A aparece na posição? {}'.format(n.lower().rfind('a')+1))