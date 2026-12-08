grade=input("Introduceti nota testului: ")

while not grade.isnumeric():
    grade=input('Te rog sa introduci o cifra sau un numar: ')

grade=int(grade)

if grade < 0 or grade > 100:
    print("Nota invalida")
    grade=input("Introduceti nota testului(0-100): ")
elif grade >= 90:
    print('Nota A')
elif grade >= 80:
    print('Nota B')
elif grade >= 70:
    print('Nota C')
elif grade >= 60:
    print('Nota D')
else:
    print('Nota F')