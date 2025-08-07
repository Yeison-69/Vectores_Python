# Vector13.py - Intercambiar elementos si N es par
def main():
    while True:
        n = int(input("Cantidad de elementos (par): "))
        if n % 2 == 0:
            break
        print("Debe ser un número par.")
    
    vector = [int(input(f"Elemento {i+1}: ")) for i in range(n)]
    
    for i in range(0, n, 2):
        vector[i], vector[i+1] = vector[i+1], vector[i]
    
    print("Vector final:", vector)

if __name__ == "__main__":
    main()
