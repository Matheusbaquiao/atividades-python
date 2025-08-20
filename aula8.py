velocidade = 63
local_carro = 101

RADAR = 60
LOCAL_RADAR = 100
RANGE = 1
carro_passou_velociade = velocidade > RADAR
carro_multado = local_carro >= (LOCAL_RADAR + RANGE) and local_carro <= (LOCAL_RADAR - RANGE)

if carro_passou_velociade:
    print('carro passou da velocidade permitida')

if carro_multado and carro_passou_velociade:
    print('carro multado')

