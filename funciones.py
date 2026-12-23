def despedir():
    print("adios")
despedir()
despedir()

def mostrar_fruta(fruta):
    print("fruta",fruta)
mostrar_fruta("manzana")
mostrar_fruta("pera")

def cuadrado(n):
    return n*n
resultado=cuadrado(5)
print(resultado)

def multiplicar(a,b):
    return a*b
producto= multiplicar(6,7)
print(producto)

def area(base,altura):
    resultado= base*altura
    return resultado
rectangulo = area(4,5)
print(rectangulo)

def pedir(bebida = "agua"):
    print("pido",bebida)
pedir("cafe")
pedir()

def perimetro(base,altura):
    return 2 * (base+altura)
valor = perimetro(3,4)
print(valor)