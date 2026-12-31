tabla = [["arroz", 12], ["frijol", 30], ["azucar", 8]]
cantidades = [12, 30, 8]
medida = (40, 25)
print(tabla[1][0])
print(tabla[2][1])
prueba = cantidades.copy()
prueba[0]=100
print(cantidades)
print(prueba)
for position , valor in enumerate(cantidades):
    print(position,valor)
print(medida[1])