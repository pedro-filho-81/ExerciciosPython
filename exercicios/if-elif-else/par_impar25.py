'''
25 - Peça para que o usuário digite um número, em seguida 
exiba em tela uma mensagem dizendo se tal número é PAR ou se 
é ÍMPAR:
'''
num1 =  int(input('Digite um número'))

# verifica se é par
if num1 % 2 == 0:
    print(f'num1 = {num1} é par.')
else:
    print(f'num1 = {num1} é ímpar.')