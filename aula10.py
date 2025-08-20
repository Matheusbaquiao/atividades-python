contador = 0

while contador < 100:
    contador += 1
    if contador > 10 and contador < 40:
        print('nada aqui')
        continue 
    
    print (contador)
    if contador == 60:
        break
    