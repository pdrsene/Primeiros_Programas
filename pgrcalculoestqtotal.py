#valor do estoque de um produto
txt=('Calculo Estoque Total')
lgr=40

print('='*lgr)
print(f'|{txt:^{lgr-2}}|')
print('='*lgr)

pdt= input('Nome do Produto:')
qtd= int(input(f'Quantidade do {pdt}:'))
vlr= float(input(f'Valor do {pdt}:'))

est= qtd*vlr

input('Enter para exibir o resultado')

print (f'O valor total do {pdt} é {est:.2f}')

input('Enter para finalizar')