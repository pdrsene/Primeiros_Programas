import locale
valor= float (input('Digite um valor:'))
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
valor= locale.currency(valor,grouping=True, symbol=True)

print(valor)

input('Enter para finalizar...')

#teste colocando blibioteca python