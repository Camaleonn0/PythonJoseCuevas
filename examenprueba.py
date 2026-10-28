nota = input("Pon una nota")
string = False
try:
    nota = int(nota);
except ValueError:
    string = True
finally:
    print(isinstance(nota, int))
    if isinstance(nota, int):
        if nota>=0&nota<=10:
            print("bien")
        else:
            print("Mal")
    # if type(nota)=="int" 