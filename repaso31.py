pedidos = [4, 7, 2]
cajas=[]
for n in pedidos:
    mult=n*10
    cajas.append(mult)
print(cajas)
cajas.insert(2,99)
print(cajas)
cajas.remove(70)
print(cajas)
