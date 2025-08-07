# Vector14.py - Operaciones con vector de 144 elementos
import random

def main():
    vector = random.sample(range(1, 300), 144)
    
    mayor = max(vector)
    pos_mayor = vector.index(mayor)
    suma_pos_pares = sum(vector[i] for i in range(0, len(vector), 2))
    entre_80_120 = sum(1 for v in vector if 80 < v < 120)
    multiplos_7 = sum(1 for v in vector if v % 7 == 0)
    inverso = vector[::-1]
    
    print(f"Mayor: {mayor} en posición {pos_mayor}")
    print(f"Suma posiciones pares: {suma_pos_pares}")
    print(f"Elementos entre 80 y 120: {entre_80_120}")
    print(f"Múltiplos de 7: {multiplos_7}")
    print("Vector en orden inverso:", inverso)

if __name__ == "__main__":
    main()
