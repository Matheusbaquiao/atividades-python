frase = 'aaaaaaoooo'

qtd_apareceu_mais = 0
letra_apareceu_mais = ''
i = 0

while i < len(frase):
    letra = frase[i]
    if letra == ' ':
        i += 1
        continue
    
    mais_apareceu = frase.count(letra)
    
    if qtd_apareceu_mais < mais_apareceu:
        qtd_apareceu_mais = mais_apareceu
        letra_apareceu_mais = letra

    i += 1

print(f'a letra que mais apareceu foi "{letra_apareceu_mais}" e apareceu {qtd_apareceu_mais}')