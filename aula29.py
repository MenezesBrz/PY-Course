# Introdução ao try/except
# try -> tentar executar o código
# except -> caso dê erro, executar o código dentro do except

numero_str = input(
    'Vou dobrar o número que você digitar: '
    )
print(numero_str.isdigit())

numero_float = float(numero_str)  # Convertendo a string para float
print(f'O dobro de {numero_str} é {numero_float * 2:.2f}')

try:
    print('STR:', numero_str)
    numero_float = float(numero_str)  # Convertendo a string para float
    print('FLOAT:', numero_float)
    print(f'O dobro de {numero_str} é {numero_float * 2:.2f}')
except:
    print('Isso não é um número')