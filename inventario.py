inventario = [["maiz", 40], ["sal", 6], ["aceite", 25], ["azucar", 9]]
total = 0
for n in inventario:
    if n[1] < 10:
        print(n[0], n[1])
for i in inventario:
    total+= i[1]
print("Total de cajas:",total)