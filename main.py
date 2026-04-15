import csv

print(" ORÇAMENTO DE ALUGUEL ")

tipo = input("Tipo (apartamento/casa/estudio): ").lower()
valor = 0

if tipo == "apartamento":
    valor = 700

    quartos = int(input("Quantos quartos? "))
    if quartos == 2:
        valor += 200

    if input("Garagem? (s/n): ") == "s":
        valor += 300

    if input("Tem crianças? (s/n): ") == "n":
        valor *= 0.95

elif tipo == "casa":
    valor = 900

    quartos = int(input("Quantos quartos? "))
    if quartos == 2:
        valor += 250

    if input("Garagem? (s/n): ") == "s":
        valor += 300

elif tipo == "estudio":
    valor = 1200

    vagas = int(input("Quantas vagas? "))
    if vagas >= 2:
        valor += 250
        if vagas > 2:
            valor += (vagas - 2) * 60

else:
    print("opcao inválida!")
    exit()

contrato = 2000
parcela = contrato / 5

print(f"Valor aluguel: R${valor:.2f}")
print(f"Contrato: 5x de R${parcela:.2f}")

with open("parcelas.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Mes", "Valor"])

    for i in range(1, 13):
        writer.writerow([i, valor])

