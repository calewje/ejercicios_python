""" Funciones en python """

#definicion de funcion
def test():
    print("Imprecion desde funcion")
   
#invocacion de funcion
test() 

#Funcion con argumentos
def test2(nombre = "desconocido", carrera="sin carrera"):
    print(f"Hola, {nombre} tu carrera es: {carrera}")
    
test2(carrera="sistemas")       # se puede mandar un argumento especifico a la funcion
    
# Funcion que retorna un valor 
def test3(valor1,valor2):
    return int(valor1) + int(valor2)            # int()  --> parcear si llegan a pasar un dato tipo str   se Parcea con cualquier tipo de dato
print(f"El resultado es: {test3(24,"10")}")     # si no se hace el parceo al enviar distintos datos genera un error en codigo

#Captura datos por terminal o teclado
numero = int(input("Ingresa un numero: "))      # input() --> Todo lo que recibe va hacer del tipo 'str'    para cambiar el tipo de dato utiliza un parceo 
print(F"Tu numero es: {numero}")

        