# Vector6.py - Contar pares, impares, positivos y negativos en 50 elementos
import random

def main():
    vector = [random.randint(-50, 50) for _ in range(50)]
    pares = sum(1 for x in vector if x % 2 == 0)
    impares = len(vector) - pares
    positivos = sum(1 for x in vector if x > 0)
    negativos = sum(1 for x in vector if x < 0)
    
    print("Vector:", vector)
    print(f"Pares: {pares}, Impares: {impares}, Positivos: {positivos}, Negativos: {negativos}")

if __name__ == "__main__":
    main()
