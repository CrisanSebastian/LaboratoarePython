def run_length_encoding(text):
    if not text:
        return ""

    rezultat = []
    contor = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            contor += 1
        else:
            rezultat.append(f"{text[i - 1]}{contor}")
            contor = 1

    rezultat.append(f"{text[-1]}{contor}")

    return "".join(rezultat)


def main():
    while True:
        text = input("introdu textul: ").strip()

        if not text:
            print("nu ai introdus niciun text. scrie din nou")
            continue

        print("text comprimat:", run_length_encoding(text))

        raspuns = input("doresti sa comprimi alt text? (da/nu): ").strip().lower()

        while raspuns not in ["da", "nu"]:
            raspuns = input("raspunde doar cu da sau nu: ").strip().lower()

        if raspuns == "nu":
            print("\nbye bye!")
            break