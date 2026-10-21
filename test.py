string = "(((5+5) + 5) - 4)"


print(string)
parentesis=""
stringformateada=""
a = input("¿Quieres volver atras?")
cantidad = 0
if a=="s":
    cantidad = int(input("Veces para atras"))
    for i in range(cantidad):
        parentesis += "("
        stringformateada += string[len(string)-5:len(string)]
        string = string[0:len(string)-5]
    print(stringformateada)
