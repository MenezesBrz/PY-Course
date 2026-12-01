primeiro_valor = int(input('Digite um valor: '))
segundo_valor = int(input('Digite outro valor: '))

if primeiro_valor > segundo_valor:
    print(f'{primeiro_valor} é maior do que {segundo_valor}')
elif segundo_valor > primeiro_valor:
    print(f'{segundo_valor} é maior do que {primeiro_valor}')
elif primeiro_valor == segundo_valor:
    print(f'{primeiro_valor} é igual a {segundo_valor}')
else:
    print('Digite um valor válido')
