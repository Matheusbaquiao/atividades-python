lista = ['matheus', 'victoria', 'jose', 'lucas']

# variavel = enumerate(lista, start=1)
# for lista in variavel:

#     print(lista)


# for item in enumerate(lista):
#     indice, nome = item
#     print(indice, nome)

for indice, nome in enumerate(lista):
    print(indice, nome)

for item in enumerate(lista, start=30):
    print(item)
    for nome in item:
        print(nome)