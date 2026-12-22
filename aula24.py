#Strings iteráveis

nome = 'Otávio'
print(nome[2])
print('á' in nome)
print('z' in nome)

nome = input('Digite seu nome: ')
encontrar = input('Digite o  quer deseja encontrar: ')

if encontrar in nome:
    print(f'{encontrar} está em {nome}')
else:
    print(f'{encontrar} não está em {nome}')    