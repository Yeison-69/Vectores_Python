# Contar 10, suma posiciones pares e invertir vector
def main():
    n = int(input("Ingrese cantidad de elementos: "))
    vector = [int(input(f"Elemento {i+1}: ")) for i in range(n)]
    repeticiones = vector.count(10)
    suma_pares = sum(vector[i] for i in range(0, len(vector), 2))
    invertido = vector[::-1]
    print(f"El 10 se repite {repeticiones} veces")
    print(f"Suma posiciones pares: {suma_pares}")
    print("Vector invertido:", invertido)

if __name__ == "__main__":
    main()
8