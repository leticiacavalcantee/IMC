nome = input('Digite o seu nome: ')
peso = float(input('Qual seu peso em Kg? '))
altura = float(input('Qual a sua altura em metros? '))

imc = peso / (altura ** 2)

print(f'Olá, {nome}! O seu IMC é {imc:.2f}')

#2026