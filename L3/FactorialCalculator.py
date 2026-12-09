
def factorial(n):
    if n < 0:
        print("Numarul trebuie sa fie pozitiv definit")

    rezultat = 1

    while n > 1:
        rezultat = rezultat * n
        n = n - 1

    return rezultat


def citeste_numar():
    while True:
        valoare = input("Introduceti un numar intreg pozitiv: ").strip()

        if valoare == "":
            print("Eroare: Nu ati introdus nicio valoare!")
            continue

        try:
            numar = int(valoare)

            if numar < 0:
                print("Introduceti un numar pozitiv")
            else:
                return numar
        finally:
            print("")



while True:
    numar = citeste_numar()

    print("Factorialul lui", numar, "este:", factorial(numar))

    raspuns = input("Doriti sa calculati alt factorial? (da/nu): ").strip().lower()

    while raspuns not in ["da", "nu"]:
        raspuns = input("Introduceti doar da sau nu: ").strip().lower()

    if raspuns == "nu":
        print("Programul s-a incheiat.")
        break
