# Vector9.py - Multiplicar elemento por elemento dos vectores
def main():
    n = int(input("Cantidad de elementos: "))
    v1 = [int(input(f"V1[{i+1}]: ")) for i in range(n)]
    v2 = [int(input(f"V2[{i+1}]: ")) for i in range(n)]
    resultado = [v1[i] * v2[i] for i in range(n)]
    
    print("Vector resultado:", resultado)

if __name__ == "__main__":
    main()
