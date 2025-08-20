import os
minha_lista = []
while True:
    os.system('cls')
    print('selecione uma opção')
    opcao = input('[I]nserir [A]pagar [L]listar: ').lower()
    letra_validas = 'ial'
    if opcao not in letra_validas:
        print('opção invalida!')
        continue
    if opcao == 'i':
        adicionar = input('inserir item: ')
        minha_lista.append(adicionar)
        input('Pressione Enter para continuar...')
        continue

    if opcao == 'a':
        apagar = input('qual item deseja apagar:')
        if apagar in minha_lista:
            minha_lista.remove(apagar) 
        else:
            print('não exite esse item na lista!')
        input('Pressione Enter para continuar...')
        continue
    if opcao == 'l':
        if len(minha_lista) == 0:
            print('não há nada para listar')
        for lista, item in enumerate(minha_lista, start=1):
            print(lista, item)
        input('Pressione Enter para continuar...')
        continue
