condicao = True
passou_no_if = None

if condicao:
    passou_no_if = True
    print('condição verdadeira')

else:
    print('condição é falsa')

if passou_no_if is None:
    print('não pssou no if')
if passou_no_if is not None:
    print('passou no if')