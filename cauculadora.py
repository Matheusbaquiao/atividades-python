
while True:
    numero1 = input('digite o primeiro número: ')
    operador = input('digite o operador(+-*/):')
    numero2 = input('digite o segundo número:')
    numeros_validos = None
    try:
        numero1_float = float(numero1)
        numero2_float = float(numero2)
        numeros_validos = True

        if operador == '+':
            soma = numero1_float + numero2_float
            print(f'a soma entre {numero1_float} e {numero2_float} é {soma}')
        elif operador == '-':
            subtracao = numero1_float - numero2_float
            print(f'a subtração entre {numero1_float} e {numero2_float} é {subtracao}')
        elif operador == '*':
            multiplicacao = numero1_float * numero2_float
            print(f'a multiplicação entre {numero1_float} e {numero2_float} é {multiplicacao}')
        else:
            divisao = numero1_float / numero2_float
            print(f'a divisão entre {numero1_float} e {numero2_float} é {divisao}')
    except:
        numeros_validos = None

    if numeros_validos is None:
        print('os números digitados são invalidos!')
        continue
        
    operadores_validos = '+-*/'

    if operador not in operadores_validos:
        print('operador invalido!')
        
    if len(operador) > 1:
        print('digite apenas 1 operador')

    sair = input('quer sair? [s]sim: ').lower().startswith('s')
    
    if sair is True:
        break
print('você terminou a conta!!!')