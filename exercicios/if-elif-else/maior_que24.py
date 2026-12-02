'''
24 - Crie duas variáveis com dois valores numéricos inteiros 
digitados pelo usuário, caso o valor do primeiro número for 
maior que o do segundo, exiba em tela uma mensagem de 
acordo, caso contrário, exiba em tela uma mensagem dizendo 
que o primeiro valor digitado é menor que o segundo: 
'''
num1 = int(input('Digite o primeiro número: '))
num2 = int(input('Digite o segundo número: '))

# se num1 maior que num2
if num1 > num2:
    # exiba isso
    print(f'num1 = {num1} é o maior.')
else: # se não
    # exibe esse
    print(f'num2 = {num2} é o maior.')