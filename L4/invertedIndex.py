def get_words(text):
    words = []
    word = []
    text = text.casefold()

    for i, char in enumerate(text):
        if char.isalpha():
            word.append(char)
        elif (
            char == "-"
            and word
            and i + 1 < len(text)
            and text[i + 1].isalpha()
        ):

            word.append(char)
        elif word:
            words.append("".join(word))
            word = []

    if word:
        words.append("".join(word))

    return words


def inverted_index(documents):
    if not isinstance(documents, list):
        raise TypeError("trebuie sa scrii o lista de siruri.")

    index = {}

    for document_number, document in enumerate(documents):
        if not isinstance(document, str):
            raise TypeError("toate trebuie sa fie un sir de caractere.")

        for word in get_words(document):
            if word not in index:
                index[word] = set()

            index[word].add(document_number)

    return index


def read_documents():
    documents = []

    print("introdu cate un document pe fiecare rand.")
    print("scrie <END> când ai terminat.")

    while True:
        document = input(f"Documentul {len(documents)}: ").strip()

        if not document:
            print("documentul este gol. Introdu text sau scrie END pentru a termina.")
            continue

        if document.casefold() == "end":
            return documents

        documents.append(document)


def ask_to_run_again():
    while True:
        answer = input("vrei sa testezi din nou? (da/nu): ").strip().casefold()

        if answer in ("da", "d"):
            return True
        if answer in ("nu", "n"):
            return False

        print("raspunde cu «da» sau «nu».")


def main():
    while True:
        documents = read_documents()
        result = inverted_index(documents)

        if result:
            print("index inversat:", result)
        else:
            print("indexul este gol")

        if not ask_to_run_again():
            print("bye bye")
            break


try:
    main()
except (EOFError, KeyboardInterrupt):
    print("\nbye bye")