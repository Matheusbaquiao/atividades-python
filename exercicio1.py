hora = input('qual é a hora? ')
horario = None
hora_valida = None
try:
    hora_valida = int(hora)
    if hora_valida >= 0 and hora_valida <= 24:
        horario = int(hora)
        if horario >= 0 and horario <= 11:
            print('tenha um bom dia!')
        elif horario >= 12 and horario <= 17:
            print('tenha uma boa tarde!')
        else:
            print('tenha uma boa noite!')
    else:
        print('digite uma hora valida!!!')
        
    
except:
    print('digite uma hora valida!!!')