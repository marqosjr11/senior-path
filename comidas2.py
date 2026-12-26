comidas=[]
total=0
for n in range(1,5):
    dato=int(input("Calorias: "))
    comidas.append(dato)
    total+=dato
mayores=sorted(comidas,reverse=True)
print(mayores)
print(mayores[:2])
print(total)
if total > 2000:
    print("Arriba de la meta")
else:
    print("Dentro de la meta")
