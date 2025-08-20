nome = input('digite seu nome: ')
idade = input('digite sua idade: ')

if nome and idade:
    print(f'seu nome é {nome}')
    print(f'sua idade é {idade}')
    print(f'seu nome invertido é {nome[::-1]}')
    if ' ' in nome:
        print(f'{nome} contem espaços')
    else:
        print(f'{nome} não contem epaços')
    print(f'seu nome contem {len(nome)} caracteres')
    print(f'a primeira letra do seu nome é {nome[0]}')
    print(f'a ultima letra do seu nome é {nome[-1]}')
else:
    print(f'Desculpe, você deixou campos vazios')
