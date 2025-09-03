##prog conversao dolar
txt=('Conversor de dolar')
lgr=40

print('-'*lgr)
print(f'|{txt:^{lgr-2}}|')
print('-'*lgr)


vlr= float(input('VALOR A SER CONVERTIDO: '))
dlr= float(input('DOLAR HOJE:'))

vlrf= vlr/dlr

input('Enter para converter o valor')

print (f'O valor final será: {vlrf:.2f}')

input('Enter para finalizar')