##prog media aluno
txt=('Portal do professor')
lgr=40

print('-'*lgr)
print(f'|{txt:^{lgr-2}}|')
print('-'*lgr)


nm= input('Entre com o nome do aluno: ')
n1= float(input('Primeiro nota = '))
n2= float(input('Segunda nota = '))

md= (n1+2*n2)/3

input('Enter para gerar o relatório')

print('O aluno {} teve uma media de: {:.2f}' .format(nm, md))

input('Enter para finalizar')
