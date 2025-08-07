# Vector 20 elementos, mayor, posición y promedio
import random

def main():
    vector = random.sample(range(1, 200), 20)
    mayor = max(vector)
    pos = vector.index(mayor)
    promedio = sum(vector) / len(vector)
    print("Vector:", vector)
    print(f"Mayor: {mayor} en posición {pos}")
    print("Promedio:", promedio)

if __name__ == "__main__":
    main()
