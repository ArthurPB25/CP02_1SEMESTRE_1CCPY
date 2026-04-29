codigoEstado = int(input('Digite o código do estado de origem da carga do caminhão: '))
pesoCarga = int(input('Digite o peso da carga do caminhão: '))
codigoCarga = int(input('Digite o código da carga: '))

def converterCargaKilos (peso):
    return peso * 1000

pesoCargaKilos = converterCargaKilos(pesoCarga)

if codigoCarga >= 10 and codigoCarga <= 20:
    precoCarga = pesoCargaKilos * 100
elif codigoCarga >= 21 and codigoCarga <= 30:
    precoCarga = pesoCargaKilos * 250
elif codigoCarga >= 31 and codigoCarga <= 40:
    precoCarga = pesoCargaKilos * 340

def calcularImposto (codigo):
    match codigo:
        case 1:
            precoComImposto = precoCarga * 1.35
            return precoComImposto
        case 2:
            precoComImposto = precoCarga * 1.25
            return precoComImposto
        case 3:
            precoComImposto = precoCarga * 1.15
            return precoComImposto
        case 4:
            precoComImposto = precoCarga * 1.05
            return precoComImposto
        case 5:
            precoComImposto = precoCarga * 1
            return precoComImposto
        case _:
            print('Código inválido!')

valorTotal = calcularImposto(codigoEstado)

print(f'O valor total transportado pelo caminhão é: R${float(valorTotal)}')