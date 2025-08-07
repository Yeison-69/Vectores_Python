# Vector10.py - Códigos de estudiantes que perdieron ambas materias
def main():
    c_perd_C = list(map(int, input("Códigos que perdieron C (separados por espacio): ").split()))
    c_perd_J = list(map(int, input("Códigos que perdieron Java (separados por espacio): ").split()))
    ambas = [c for c in c_perd_C if c in c_perd_J]
    
    print("Estudiantes que perdieron ambas materias:", ambas)

if __name__ == "__main__":
    main()
