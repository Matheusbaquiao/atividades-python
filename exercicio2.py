nome = input('digite seu nome: ')
nome_user = len(nome)

if nome_user <= 4:
    print('seu nome é pequeno!')
elif nome_user >=5 and nome_user <= 6:
    print('seu nome é normal!')
else:
    print('seu nome é grande!')