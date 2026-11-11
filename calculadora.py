def menu():
	print("¿Que tipo de calculo desea hacer?")
	print("1 - Suma")
	print("2 - Resta")
	print("3 - Multiplicación")
	print("4 - División")
	num = input()
	numbien = int(num) if num else 0
	return numbien

def suma(a, b):
	return a + b

def resta(a, b):
	return a - b

def multi(a, b):
	return a * b

def div(a, b):
	return a / b

def comprobar(nummenu):
	if nummenu==1:
		calcu = suma(numero1, numero2)
	elif nummenu==2:
		calcu = resta(numero1, numero2)
	elif nummenu==3:
		calcu = multi(numero1, numero2)
	else:
		calcu = div(numero1, numero2)
	return calcu

def comprobarop(a):
	if a ==1:
		s = '+'
	elif a==2:
		s='-'
	elif a==3:
		s='*'
	else:
		s='/'
	return s
	

resultado = ''
continuar = True
inicialized = False
comandos = []
comandosInt = []

while continuar:
	nummenu = menu()
	operador = comprobarop(nummenu)
	if nummenu!=None:
		if not inicialized:
			numero1 = input("Introduce el primer numero")
			numero2 = input("Introduce el segundo numero")
			resultado += '('+numero1+operador+numero2+')'
			valido = False
			while(valido!=True):
				try:
					numero1 = int(numero1)
					numero2 = int(numero2)
				except ValueError:
					print("No has introducido un número entero(Error de conversión):")
					numero1 = input("Introduce el primer numero")
					numero2 = input("Introduce el segundo numero")
				else:
					valido = True
					calc = comprobar(nummenu)
								
					print(resultado + ' =', calc)
					comandos.append(resultado)
					comandosInt.append(calc)
					repeat = input("¿Quiere continuar calculando?(s/n)")
					if repeat=="n":
						continuar = False
						inicialized = True
			
		else:
			numero1 = input("Introduce un numero")

			valido = False
			while valido!=True:
				try:
					numero1 = int(numero1)
				except ValueError:
					print("No puedes poner vacío")
					numero1 = input("Introduce un numero")
				else:
					valido = True
					numero1 = str(numero1); #Aqui esta el error
					resultado = '(' +resultado+ ' '+operador+ ' '+ numero1 + ')'
					print(resultado)
					# Primero obtener el resultado numerico
					numero1 = int(numero1)
					numero2 = calc
					calc = comprobar(nummenu)
					#
					comandos.append(resultado)
					comandosInt.append(calc)
					repeat = input("¿Quiere continuar calculando?(s/n)")
					if repeat=="n":
						continuar = False
						print(resultado + ' = ', calc)
					
	else:
		print("No puedes introducir vacío")