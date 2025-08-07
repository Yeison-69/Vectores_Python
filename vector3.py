# 10 primeros múltiplos de 3 y suma
def main():
    multiplos = [3 * i for i in range(1, 11)]
    print("Vector:", multiplos)
    print("Suma:", sum(multiplos))

if __name__ == "__main__":
    main()
