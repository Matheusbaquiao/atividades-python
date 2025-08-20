nome = input('digite seu nome: ')

encontar = input('oque deseja encontar: ')

if encontar in nome:
    print(f'{encontar} está em {nome}')
else:
    print(f'{encontar} não está em {nome}')