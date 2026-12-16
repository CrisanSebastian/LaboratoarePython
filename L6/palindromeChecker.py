def is_palindrome(text):
    curat = text.lower().replace(" ", "")
    return curat == curat[::-1]

def read_text():
    while True:
        text = input("Scrie un cuvant sau o propozitie: ").strip()
        if text == "":
            print("scrieti un text valid.")
        elif not text.replace(" ", "").isalpha():
            print("introduceti doar litere si spatii.")
        else:
            return text

def main():
    while True:
        text = read_text()
        print(is_palindrome(text))

        raspuns = input("vrei sa verifici inca un text? (da/nu): ").strip().lower()
        while raspuns not in ["da", "nu"]:
            raspuns = input("raspundeti doar cu da sau nu: ").strip().lower()

        if raspuns == "nu":
            print("\nbye bye")
            break
