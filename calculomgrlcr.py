#margem de lucro de um produto

txt=('Calculo Margem de Lucro')
lgr=40

print('-'*lgr)
print(f'|{txt:^{lgr-2}}|')
print('-'*lgr)

pdt= input('Produto: ')
c= float(input(f'Valor de compra do {pdt}: '))
v= float(input(f'Valor de revenda do {pdt}: '))

mgr= v - c
lcr=(mgr/c)*100

input('Enter para exibir o resultado')

print(f'O {pdt} tem uma margem de lucro total de:{lcr:.2f}%')

input('Enter para finalizar...')


