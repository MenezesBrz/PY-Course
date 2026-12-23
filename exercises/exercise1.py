name = str(input("What's your name? "))
age = int(input('How old are you? '))

if age < 18:
    print('Acess denied')
else:
    print('Welcome %s' % (name))    