def unique_pair_sum(numbers, target):
    if not isinstance(numbers, list):
        raise TypeError("numbers trebuie sa fie o lista.")

    if type(target) is not int:
        raise TypeError("\ntarget trebuie sa fie un numar intreg.")

    if any(type(number) is not int for number in numbers):
        raise TypeError("\nlista trebuie sa contina doar numere intregi.")

    seen = set()
    pairs = set()

    for number in numbers:
        complement = target - number

        if complement in seen:
            pairs.add((min(number, complement), max(number, complement)))

        seen.add(number)

    return pairs


def read_integer_list():
    while True:
        raw = input("introdu lista de numere, separate prin virgule: ").strip()

        if not raw:
            print("lista este goala. mai incearca o data.")
            continue

        if raw == "[]":
            return []

        if raw.startswith("[") and raw.endswith("]"):
            raw = raw[1:-1].strip()

        if not raw:
            return []

        parts = raw.split(",")

        try:
            return [int(part.strip()) for part in parts]
        except ValueError:
            print("input invalid. doar numere intregi separate prin virgula")


def read_target():
    while True:
        raw = input("scrie suma de atins: ").strip()

        if not raw:
            print("suma invalida, scrie din nou.")
            continue

        try:
            return int(raw)
        except ValueError:
            print("pune un numar sau cifra, scrie din nou.")


def ask_to_run_again():
    while True:
        answer = input("vrei sa testezi din nou? (da/nu): ").strip().casefold()

        if answer in ("da", "d"):
            return True
        if answer in ("nu", "n"):
            return False

        print("raspunde doar cu da sau nu.")


def main():
    while True:
        numbers = read_integer_list()
        target = read_target()

        pairs = unique_pair_sum(numbers, target)

        if pairs:
            print("perechi gasite:", pairs)
        else:
            print("nu exista perechi cu suma respectiva.")

        if not ask_to_run_again():
            print("bye bye")
            break


try:
    main()
except (EOFError, KeyboardInterrupt):
    print("bye bye")