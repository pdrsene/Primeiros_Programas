#aumento de estoque
txt=('Calculo Aumento de Estoque')
lgr=40

print('-'*lgr)
print(f'|{txt:^{lgr-2}}|')
print('-'*lgr)


nm= input('Entre com o nome do produto:')
n= int(input('Entre com o estoque atual:'))
p= int(input('Entre com a porcentagem à aumentar:'))

nve= n+(n*p/100)

input('Enter para exibir o resultado')

print(f'O produto {nm} com estoque atual de {n} aumentou {p}%, totalizando: {nve:.2f} ')

input('Enter para finalizar...')

