def is_palindrome(word):
    word=word.lower()
    return word == word[::-1]

def read_word():
    while True:
        word=input("Scrie un cuvant: ").strip()
        if word== "" :
            print("Introduceti un cuvant sau caractere valide ")
        elif not word.isalpha():
            print("Introduceti doar litere ")
        else:
            return word


while True:
    word=read_word()

    if is_palindrome(word):
        print("True")
    else:
        print("False")

    raspuns=input("Doresti sa verifici inca un cuvant? (da/nu): ").strip().lower()

    while raspuns not in ["da","nu"]:
        raspuns=input("Raspundeti doar cu da sau nu ").strip().lower()


    if raspuns == "nu":
        print("bye bye")
        break