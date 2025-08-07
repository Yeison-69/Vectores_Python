# Vector8.py - Notas de 30 estudiantes
import random

def main():
    notas = [random.randint(0, 50) / 10 for _ in range(30)]
    mayor = max(notas)
    menor = min(notas)
    perdidos = sum(1 for n in notas if n < 3)
    promedio = sum(notas) / len(notas)
    
    print("Notas:", notas)
    print(f"Nota más alta: {mayor}")
    print(f"Nota más baja: {menor}")
    print(f"Estudiantes perdidos (<3): {perdidos}")
    print(f"Promedio del grupo: {promedio}")

if __name__ == "__main__":
    main()
