string = "(((5+5) + 5) - 4)"


print(string)
parentesis=0
stringformateada=""
a = input("¿Quieres volver atras?")
cantidad = 0
if a=="s":
    cantidad = int(input("Veces para atras"))
    for i in range(cantidad):
        parentesis+1
        stringformateada += string[len(string)-5:len(string)]
        string = string[1:len(string)-5]
    print(string)
    print(stringformateada)