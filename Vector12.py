# Vector12.py - Días de verano en el año
import random

def main():
    estaciones = [random.choice(["V", "I", "O", "P"]) for _ in range(365)]
    dias_verano = estaciones.count("V")
    
    print(f"Días de verano: {dias_verano}")

if __name__ == "__main__":
    main()
