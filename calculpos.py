def sumar(a, b):
    return a + b

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

# Pruebas
print(f"Suma de 5 + 3: {sumar(5, 3)}")
print(f"Factorial de 5: {factorial(5)}")