a = 'A'
b = 'B'
c = 1.1
string = 'a={1} b={0} c={2}'
formato = string.format(a, b, c)

print(formato)

nome = 'Luiz'
idade = 23
formato = '{n} tem {i} anos'
print(formato.format(n=nome, i=idade))
print(10*20)