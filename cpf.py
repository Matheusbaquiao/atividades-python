import re
import sys
cpf = input('digite seu cpf: ')
cpf = re.sub(r'[^0-9]','',cpf)
entrada_sequencial = cpf == cpf[0] * len(cpf)
if entrada_sequencial:
    print('cpf inválido!')
    sys.exit() 

cpf_9 = cpf[:9]  
i_regressivo = 10
soma_num1 = 0
for numeros in cpf_9:
    soma_num1 += int(numeros) * i_regressivo 
    i_regressivo -= 1

resto_div_1 =(soma_num1 * 10) % 11 
resultado_1 = 0 if resto_div_1 >= 10 else resto_div_1
    
cpf_10 = cpf[:9]
soma_num2 = 0
i_regressivo2 = 11
for numeros2 in cpf_10:
    soma_num2 += int(numeros2) * i_regressivo2
    i_regressivo2 -= 1
soma_num2 += resultado_1 * i_regressivo2
resto_div_2 = (soma_num2 * 10) % 11
resultado_2 = resto_div_2 if resto_div_2 <= 9 else 0
print(f'{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{resultado_1}{resultado_2}')
if cpf[-2:] != f'{resultado_1}{resultado_2}':
    print(f'cpf {cpf} é inválido')
else:
    print(f'cpf {cpf} é válido')


    
