# Imprima os números de 1 a 10
'''contador = 10
i = 1
while i <= contador:
    num = i
    i += 1
    print(num)'''

# Peça uma senha ao usuário até ele digitar a senha correta (ex: 'python123').
'''while True:
    senha_correta = ('python')
    senha = input('digite sua senha: ')
    if senha == senha_correta:
        print('senha correta')
        break
    else:
        print('sua senha está errada!')
        continue
print('bem vindo')'''

# Peça uma palavra ao usuário e conte quantas vogais ela tem.
'''palavra = input('digite uma palavra: ')

i = 0
vogais = 'aeiou'
num_vogais = 0

while i < len(palavra):
    letra = palavra[i]
    if letra in vogais:
        num_vogais += 1
    i += 1

print(f'a palavra {palavra} tem {num_vogais} vogáis')'''

# Peça um número e mostre sua tabuada de 1 a 10.
numero = int(input('digite um numero: '))
i = 1
while i <= 10:
    resultado = numero * i
    print(f'o resultado de {numero} x {i} = {resultado}')
    i += 1

    






