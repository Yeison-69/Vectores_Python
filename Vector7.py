# Vector7.py - Sumar elementos mayores al primero y menores al elemento 25
import random

def main():
    vector = [random.randint(1, 100) for _ in range(40)]
    primer = vector[0]
    elem25 = vector[24]
    suma = sum(v for v in vector if primer < v < elem25)
    
    print("Vector:", vector)
    print(f"Primer elemento: {primer}, Elemento 25: {elem25}")
    print("Suma de elementos que cumplen condición:", suma)

if __name__ == "__main__":
    main()
