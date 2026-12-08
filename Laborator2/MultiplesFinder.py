x=input("Te rog sa dai primul numar")
y=input("Te rog sa introduci limita")

while(x.isnumeric()):
    x=input("Te rog sa dai primul numar")
while(y.isnumeric()):
    y=input("Te rog sa introduci limita")
for i in range(y):
    print(i*x)