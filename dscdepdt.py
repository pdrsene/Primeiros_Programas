#desconto sobre um valor

txt=('Calculo Desconto Produto')
lgr=40

print('-'*lgr)
print(f'|{txt:^{lgr-2}}|')
print('-'*lgr)


nmc= input('Digite o nome da cliente:')
vlr= float(input('Valor= '))
pct= int(input('Desconto em %= '))

desc= (vlr*pct)/100

vlrf=vlr - desc

input('Enter para exibir o relatório')

print(f'O cliente(a): {nmc} ' \
    f'terá um desconto de {desc:.2f} ' \
    f'Valor final: R${vlrf:.2f}' )

input('Enter para finalizar...')
