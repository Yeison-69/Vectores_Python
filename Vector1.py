# Leer 5 números y mostrar el vector
def main():
    numeros = [int(input(f"Ingrese el número {i+1}: ")) for i in range(5)]
    print("Vector:", numeros)

if __name__ == "__main__":
    main()
