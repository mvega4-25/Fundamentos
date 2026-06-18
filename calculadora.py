def sumar(x, y):
    resultado = x + y
    if resultado > 100:
        print("el resultado de la suma es muy grande")
    return resultado

def restar(x, y):
    resultado = x - y
    if resultado < 0:
        print("el resultado de la resta es negativo")
    return resultado

def multiplicar(x, y):
    resultado = x * y
    if resultado > 100:
        print("el resultado de la multiplicacion es demasiado grande")
    return resultado

def dividir(x, y):
    if y == 0:
        print("no se puede dividir por 0")
    else:
        resultado = x / y
        return resultado

print("RESULTADOS")
print()
print("el resultado de la suma es =", sumar(3, 12))
print("_"*130)
print("el resultado de la resta es =", restar(4, 9))
print("_"*130)
print("el resultado de la multiplicacion es =", multiplicar(13, 9))
print("_"*130)
print("el resultado de la division es =", dividir(11, 5))