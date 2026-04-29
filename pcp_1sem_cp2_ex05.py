#1
nomeCliente = input('Digite seu nome: ')
idadeCliente = int(input('Digite sua idade: '))
rendaMensal = float(input('Digite sua renda mensal: '))
valorEmprestimo = float(input('Digite o valor desejado para empréstimo: '))
numeroParcelas = int(input('Digite o número de parcelas (3 a 24): '))

print('\n')

#2
def pode_aprovar(idade, renda, valor):
    if idade >= 18 and valor <= renda * 20:
        return True

aprovado = pode_aprovar(idadeCliente, rendaMensal, valorEmprestimo)

#3
def definir_taxa(parcelas):
    if parcelas <= 6:
        taxaJuros = 5 / 100
        return taxaJuros
    elif parcelas >= 7 and parcelas <= 12:
        taxaJuros = 8 / 100
        return taxaJuros
    elif parcelas >= 13 and parcelas <= 24:
        taxaJuros = 10 / 100
        return taxaJuros

taxaJuros = definir_taxa(numeroParcelas)

#4
def calcular_parcela(valor, taxa, parcelas):
    calculoParcelaCima = taxa * ((1 + taxa) ** parcelas)
    calculoParcelaBaixo = ((1 + taxa) ** parcelas) - 1
    valorParcela = valor * (calculoParcelaCima / calculoParcelaBaixo)
    return valorParcela

valorParcela = calcular_parcela(valorEmprestimo, taxaJuros, numeroParcelas)

#6
def calcular_total(parcela, parcelas):
    valorTotal = parcela * parcelas
    return valorTotal

valorTotal = calcular_total(valorParcela, numeroParcelas)

def calcular_juros(total, valor):
    valorJuros = total - valor
    return valorJuros

valorJuros = calcular_juros(valorTotal, valorEmprestimo)

#5
if aprovado == False:
    print('O empréstimo foi negado!\n')
else:
    print(f'Nome do cliente: {nomeCliente}')
    print(f'Valor financiado: R$ {valorEmprestimo:.2f}')
    print(f'Taxa de juros aplicada: {int(taxaJuros * 100)}% ao mês')
    print(f'Valor da parcela: R$ {valorParcela:.2f}')
    print(f'Valor total pago: R$ {valorTotal:.2f}')
    print(f'Total de juros pagos: R$ {valorJuros:.2f}')