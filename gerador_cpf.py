import random
nove_digitos = ''
for i in range(9):
    nove_digitos += str(random.randint(0, 9))

i_regressivo = 10
soma_num1 = 0

for numeros in nove_digitos:
    soma_num1 += int(numeros) * i_regressivo 
    i_regressivo -= 1
resto_div_1 =(soma_num1 * 10) % 11 
resultado_1 = 0 if resto_div_1 >= 10 else resto_div_1
    
dez_digitos = nove_digitos + str(resultado_1)
soma_num2 = 0
i_regressivo2 = 11
for numeros2 in dez_digitos:
    soma_num2 += int(numeros2) * i_regressivo2
    i_regressivo2 -= 1
resto_div_2 = (soma_num2 * 10) % 11
resultado_2 = resto_div_2 if resto_div_2 <= 9 else 0

cpf_gerado = f'{nove_digitos[:3]}.{nove_digitos[3:6]}.{nove_digitos[6:9]}-{resultado_1}{resultado_2}'
print(cpf_gerado)