def reverse_words():
    while True:
        message = input("scrieti textul: ").strip()

        if not message:
            print("introduceti un text valid.")
            continue

        reversed_message = ' '.join(message.split()[::-1])
        print("text inversat:", reversed_message)
        break


def main():
    while True:
        reverse_words()

        raspuns = input("inversati alt text? (da/nu): ").strip().lower()

        while raspuns not in ["da", "nu"]:
            raspuns = input("alegeti doar da sau nu: ").strip().lower()

        if raspuns == "nu":
            print("\nBye bye!")
            break