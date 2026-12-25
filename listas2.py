compras = [4, 7]
compras.append(9)
compras.append(12)
print(compras)

mezcla= [1]
mezcla.append("luz")
mezcla.append(4*5)
precio = 35
mezcla.append(precio)
def triple(n):
    return n*3
mezcla.append(triple(6))
print(mezcla)

calorias = []
for n in range(1,5):
    calorias.append(n*100)
print(calorias)