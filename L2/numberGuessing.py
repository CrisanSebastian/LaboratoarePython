import random

numar=input('Ghiceste numarul: ')
numar=int(numar)
while not numar.isnumeric():
    numar=input('Ghiceste numarul: ')
aleator=random.randint(1,20)
incercari=5
while not numar==aleator & incercari>0:
    if (numar<aleator):
        print("Prea mic")
        incercari=incercari-1
    if(numar>aleator):
        print("Prea mare")
        incercari=incercari-1
print('Ai ghicit')