palavra_valida = 'correr'
letra_acertada = ''
tentativas = 0
while True:
    letra_digitada = input('digite uma letra:')
    tentativas += 1
    if tentativas > 20:
        print('você perdeu! muitas tentativas')
        break
    if len(letra_digitada) > 1:
        print('digite apenas uma letra!')
        continue

    if letra_digitada in palavra_valida:
        letra_acertada += letra_digitada
    palavra_formada = ''
    for letra_secreta in palavra_valida:
        if letra_secreta in letra_acertada:
            palavra_formada += letra_secreta
        else:
            palavra_formada +='*'
    print(palavra_formada)
    if palavra_formada == palavra_valida:
        print('Você acertou! parabens!')
        print(f'a palavra era {palavra_valida}')
        print(f'você teve {tentativas} tentativas')
    



