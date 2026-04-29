nome = input("Nome: ")
cargo = int(input("Digite um número que referencie o cargo:\n1-Gerente\n2-Analista\n3-Assistente\n4-Estagiário\n: "))
salario_base = float(input("Digite o salário base: "))
horaExtra = int(input("Digite o total de horas extras trabalhadas: "))
falta = int(input("Total de faltas no mês: "))
recebeuBonus = input("Recebeu bônus por desempenho: S/N").upper()
bonus = 0


def calculo_horas_extras(salario_base, horaExtra):
    calculoExtra = horaExtra * (salario_base * 0.015)
    return calculoExtra


def calcular_desconto_falta(salarioBase, falta):
    calculoFalta = falta * (salarioBase * 0.02)
    return calculoFalta


def calcular_bonus(cargo, recebeuBonus, bonus):
    if recebeuBonus == "S":
        match cargo:
            case 1:
                bonus = 1000.00
            case 2:
                bonus = 500.00
            case 3:
                bonus = 300.00
            case 4:
                bonus = 100.00
            case _:
                print("A opção escolhida é inválida")
    elif recebeuBonus == "N":
        print("Não Recebeu bônus")
    return bonus


valorExtras = calculo_horas_extras(salario_base, horaExtra)
valorFaltas = calcular_desconto_falta(salario_base, falta)
bonusCargo = calcular_bonus(cargo, recebeuBonus, bonus)
acrescimos = bonusCargo + valorExtras
desconto = valorFaltas
salarioFinal = salario_base + bonusCargo + valorExtras - valorFaltas
print(f'Salário Bruto: {salario_base:.2f}')
print(f'Total de acréscimos: {acrescimos:.2f}')
print(f'Total de descontos: {desconto:.2f}')
print(f'Salário Final: {salarioFinal:.2f}')

