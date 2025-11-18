def doble_factorial(n):
    if n < 0:
        raise ValueError("Error: el número no puede ser negativo.")
    elif n == 0 or n == 1:
        return 1
    else:
        resultado = 1
        for i in range(n, 0, -2):
            resultado *= i
        return resultado

try:
    numero = int(input("Introduce un número: "))
    print(f"El doble factorial de {numero} es: {doble_factorial(numero)}")
except ValueError as e:
    print(e)
