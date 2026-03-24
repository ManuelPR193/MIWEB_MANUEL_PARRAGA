# Calcular la serie Fibonacci
def fibonacci(n):
    a, b = 0, 1
    serie = []
    for _ in range(n):
        serie.append(a)
        a, b = b, a + b
    return serie

n_elementos = int(input("¿Cuántos números de la serie Fibonacci deseas ver? "))
print(f"Serie: {fibonacci(n_elementos)}")