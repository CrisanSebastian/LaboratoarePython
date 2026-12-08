x=input("Introdu aici un numar: ")
while not x.isnumeric():
    x=input("Introdu aici un numar: ")
for i in range(int(x)):
    if(i%2==1):
        print(i)