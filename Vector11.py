# Vector11.py - Invertir un vector usando otro
def main():
    s = list(map(int, input("Ingrese elementos separados por espacio: ").split()))
    si = s[::-1]
    
    print("Vector invertido:", si)

if __name__ == "__main__":
    main()
