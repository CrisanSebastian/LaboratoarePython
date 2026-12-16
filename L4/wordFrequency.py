def word_frequency(text):
    if not isinstance(text, str):
        return {}

    frequencies = {}
    word = []

    for char in text.casefold():
        if char.isalpha():
            word.append(char)
        elif word:
            current_word = "".join(word)
            frequencies[current_word] = frequencies.get(current_word, 0) + 1
            word = []

    if word:
        current_word = "".join(word)
        frequencies[current_word] = frequencies.get(current_word, 0) + 1

    return frequencies


def main():
    running = True

    while running:
        try:
            text = input("scrie propozitia: ")
        except (EOFError, KeyboardInterrupt):
            print("\nbye bye!")
            break

        frequencies = word_frequency(text)

        if not frequencies:
            print("Sunt 0 cuvinte. incearca iar cu alta propozitie")
            continue

        print(frequencies)

        while True:
            try:
                answer = input("rulezi din nou? (da/nu): ").strip().casefold()
            except (EOFError, KeyboardInterrupt):
                print("\nbye bye!")
                running = False
                break

            if answer in ("da", "d"):
                break
            elif answer in ("nu", "n"):
                print("bye bye!")
                running = False
                break
            else:
                print("raspunde doar cu da sau nu.")
