x=input("Introdu suma initiala: ")
y=input("Introdu DAE: ")
z=input("Introdu perioada totala a creditului in ani: ")

dobanda=int(x)*int(y)*int(z)/100
print("Dobanda totala este: ",dobanda)
print("Suma totala de achitat: ", dobanda+int(x))

