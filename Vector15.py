# Vector15.py - Operaciones con vector de 125 elementos
import random

def main():
    vector = [random.randint(1, 200) for _ in range(125)]
    promedio = sum(vector) / len(vector)
    x = int(input("Valor a buscar: "))
    posicion = vector.index(x) if x in vector else -1
    impares = [vector[i] for i in range(1, len(vector), 2)]
    multiplos3_pos = sum(1 for v in vector if v % 3 == 0 and v > 0)
    
    print(f"Promedio del vector: {promedio}")
    print(f"Posición de {x}: {posicion}")
    print("Elementos en posiciones impares:", impares)
    print(f"Múltiplos de 3 y positivos: {multiplos3_pos}")

if __name__ == "__main__":
    main()
