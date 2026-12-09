
def distance(x1, y1, x2, y2):
    distanta = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return distanta


def citeste_coordonata(nume):
    while True:
        valoare = input("Scrie coordonata " + nume + ": ").strip()

        if valoare == "":
            print("Nu ati introdus nicio valoare!")
            continue

        try:
            numar = float(valoare.replace(",", "."))

            if numar == float("inf") or numar == float("-inf"):
                print("scrieti un numar valid!")
            else:
                return numar

        except ValueError:
            print("introduceti un numar valid")


while True:
    x1 = citeste_coordonata("x1")
    y1 = citeste_coordonata("y1")
    x2 = citeste_coordonata("x2")
    y2 = citeste_coordonata("y2")

    rezultat = distance(x1, y1, x2, y2)

    print("Distanta dintre cele doua puncte este:", rezultat)

    raspuns = input("Doriti sa calculati alta distanta? (da/nu): ").strip().lower()

    while raspuns not in ["da", "nu"]:
        raspuns = input("Introduceti doar da sau nu: ").strip().lower()

    if raspuns == "nu":
        print("Programul s-a incheiat.")
        break
