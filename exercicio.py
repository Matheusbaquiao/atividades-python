numero = input('digite um numero inteiro: ')
numero_int = None

try:
    numero_int = int(numero)
    if numero_int % 2 == 0:
        print(f'{numero} é par')
    else:
        print(f'{numero} é ímpar')

except:
    print('esse não é um numero inteiro')