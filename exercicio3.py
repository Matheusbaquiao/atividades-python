nome = 'lucas gabriel'

novo_nome = ''
indice = 0
letra = None
while indice < len(nome):
    letra = nome[indice]
    novo_nome += f'*{letra}'
    indice += 1

print(f'{novo_nome}*')
