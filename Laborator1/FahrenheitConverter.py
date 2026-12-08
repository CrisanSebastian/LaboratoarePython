celsius=input("Scrieti gradele celsius penru conversie: ")

while not(celsius.isnumeric()):
    celsius=input("Scrieti gradele celsius penru conversie: ")

fahrenheit=int(celsius)*9/5+32
print(fahrenheit)