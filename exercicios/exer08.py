'''
8 - Peça para que o usuário 
digite um número, em seguida o 
converta para float, exibindo 
em tala tanto o número em si 
quanto seu tipo de dado.
'''

num = input('Digite um número inteiro: ')
print(f'O número digitado foi: {num}')

# conferte uma string (número)  em float.
num = float(num)
print(f'O número convertido em float é: {num:.2f}')