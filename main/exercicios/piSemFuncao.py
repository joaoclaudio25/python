#Modulo
from math import pi

#Leitura das dimensões
print('Paralelepipido (em cm)')
c = float(input('Digite o comprimento: '))
l = float(input('Digite a largura: '))
h = float(input('Digite a altura: '))
print('Cilindro (em cm)')
d = float(input('Digite o diâmetro: '))

#Cálculo dos volumes
volP = c * l * h
volC = h * pi * ((d / 2) ** 2)
vDiferenca = volP - volC

#Impressão do resultado
print(f'Volume desejado: {vDiferenca:.2f}')
