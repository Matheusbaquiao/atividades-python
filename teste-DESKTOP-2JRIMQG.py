while True:

    numero1 = input('digite o primeiro valor: ')
    numero2 = input('digite o segundo valor: ')
    operador = input('digite o operador: ')
    numeros_validos = None
    num1 = 0
    num2 = 0
    try:
        num1 = float(numero1)
        num2 = float(numero2)
        numeros_validos = True
    except:
        numeros_validos = None
        print('um ou ambos numeros são invalidos!')
        continue

    operador_valido = '+-*/'

    if operador not in operador_valido:
        print('operador invalido!')
    
    if len(operador) > 1:
        print('digite apenas 1 operador!')

    if operador == '+':
        print(f'{numero1} + {numero2} =',num1+num2)
    elif operador == '-':
        print(f'{numero1} - {numero2} =',num1-num2)
    elif operador == '*':
        print(f'{numero1} * {numero2} =',num1*num2)
    elif operador == '/':
        print(f'{numero1} / {numero2} =',num1/num2)
    else:
        print('nunca deveria ter chegado aqui!')

    sair = input('você desaja sair? ').lower().startswith('s')
    
    if sair is True:
        print('você saiu')
        break
print('sua conta terminou')