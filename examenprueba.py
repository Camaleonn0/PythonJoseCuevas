nota = input("Pon una nota")
notas = []
while nota!="fin":
    try:
        nota = Decimal(nota);
    except ValueError:
        print("Tienes que introducir un numero")
    else:
        if nota>=0 & nota<=10:
            notas.append(nota)
        else:
            print("Rango no válido")
    finally:
        nota = input("Introduce una nota: ")

        




# string = False
# try:
#     nota = int(nota);
# except ValueError:
#     string = True
# finally:
#     print(isinstance(nota, int))
#     if isinstance(nota, int):
#         if nota>=0&nota<=10:
#             print("bien")
#         else:
#             print("Mal")
    # if type(nota)=="int"