# Declaracion de variables
texto:str = "cadena de texto" #varible tipo cadena --> str
                # : indica que tipo de variable es
entero:int = 10
flotante:float = 1.5
booleano:bool = True # empieza con mayuscula True o False

# Impresion en pantalla
print("Hola mundo")

# Impresion de variables
print(texto, entero, flotante, booleano)

#impresion con escape de variable
print(f"Este es el varlor de una variable: {flotante}") # la f permite escapar variables dentro del texto 
print("Este es un texto ",texto) # la concatenacion +  -->   solo funciona con los tipos str     
                                    # al concatenar con , acepta cualquier tipo de variable
# Funciones adiccionales de print
print("Menu de usuario".center(25,"-")) # centra el texto en 25 espacios y rellena con -   solo permite carracteres
print("texto de prueba", end="..")
print(" continua en la misma linea", end="\n\n") # el end permite definir que caracter se pone al final de la impresion

# Impresion de tipo de dato
print(type(texto))
print(type(entero))
print(type(flotante))
print(type(booleano))

# Impresion de la direccion de memoria
print(id(texto)) # id  -> muestra la direccion de memoria de la variable 
print(id(entero))
print(id(flotante))
print(id(booleano))

# Estructura de control 
if entero > 0 :
    if entero < 100:
        print("Esta denro del rango")
    else:
        print("Esta fuera del rango")
else:
    print("Es menor")
    
""" if 0 < entero < 100:
      print("Esta denro del rango")
else:
    print("Esta fuera del rango") """

if 0 < entero < 100:
    print("Esta denro del rango")
elif entero < 0 :
    print("Es negativo")
else: 
    print("Es menor")
    
# Ciclo de repeticion 

for i in range(5,31,5): # range(inicio,fin,salto)
    print(i, end=",")
    
for letra in texto:
    print(letra, end="-")
    
#ciclo re repeticion while
contador=0
while True:
    print("Bucle infinito")
    #contador = contador + 1
    contador +=1
    if contador >=5:
        break

# Estructuras de datos
""" Listas """
#   Creacion de listas
lista_frutas:list = []
lista_alterna:list = list()
#impresion de listas vacias
print(lista_frutas, lista_alterna)
#impresonde tipo de lista
print(type(lista_frutas), type(lista_alterna))

#funciones de listas 
lista_frutas.append("Manzana")      # agrega un elemento al final de la lista
lista_frutas.append("Mango")
lista_frutas.append("mandarina")
print(len(lista_frutas))            # len()  --> funcion que devuelve la cantidad de elementos en una estructura de datos  
#requiere una posicion y un valor
lista_frutas.insert(1,"Pera")       # insert(posicion, valor)  --> inserta un elemento en la posicion indicada, si el espacio esta ocupado desplaza los elementos a la derecha

print(lista_frutas.pop())           # pop() --> elimina el ultimo elemento de la lista

lista_frutas.remove("Manzana")      # remove(valor)  --> elimina la primera ocurrencia del valor indicado

#limpiar una lista 
#ista_frutas.clear()                # clear()  --> elimina todos los elementos de la lista

#del lista_frutas                    # del  --> elimina la lista por completo

print(lista_frutas)

for i in lista_frutas:
    print(i, end="," )
print("----")
# recorre la lista por for
for i in range(len(lista_frutas)):
    print(lista_frutas[i])
print(lista_frutas[0])               # acceso a un elemento de la lista por su indice

#cambiar valor de una posicion
lista_frutas[1]= "Naranja"
print(lista_frutas)

lista_frutas.append("Mango")
lista_frutas.append("Manzana")
lista_frutas.append("Mandarina")
print(lista_frutas[1:3])            #slicing  --> permite obtener un subgrupo de elementos de la lista  [inicio:fin]  el fin no se incluye
print(lista_frutas[-2:])            # slicing con paso negativo  [inicio:fin:paso]  permite invertir el orden de la lista
                                    # el -1 empieza a cpntar al rebes 

""" Tuplas """
#se declaran de una manera diferente a las listas
# No son mutables   -> No se podra modificar los elemintos internos 
tupla_nombre = ("diego","juan","ana","pedro")
tupla_alterna = tuple()

#imprimir tipo de dato
print(type(tupla_nombre)) 

print(tupla_nombre[2])

# Impresion total por iteracion
for nombre in tupla_nombre:
    print(nombre)

# elimina la tupla por completo
#del tupla_nombre  

lista_nombres = []
for i in tupla_nombre:
    lista_nombres.append(i)
print(tupla_nombre)
lista_nombres.append("jorge")
lista_nombres.append("karla")
print(lista_nombres)
#parceamos la lista a una tubla

tupla_nombre = tuple(lista_nombres)
print(tupla_nombre)


""" Coleccion set """
#coleccion vacia
coleccion = {'tierra','marte','jupiter','saturno', 'pluton'}  
coleccion_alterna = set()

# impresion de tipo de dato
print(type(coleccion))          
print(type(coleccion_alterna))

# add()  --> agrega un elemento a la coleccion
coleccion.add('mercurio')          

# update()  --> agrega varios elementos a la coleccion
#coleccion.update('jupiter','Jupiter')  

print(coleccion)

# remove()  --> elimina un elemento de la coleccion
# si no existe el elemento genera un error
coleccion.remove('pluton')        

# discard()  --> elimina un elemento de la coleccion
# si no existe el elemento no genera error
coleccion.discard('venus')        

#limpiar todo el contenido de la coleccion
coleccion.clear()

print(coleccion)




""" Diccionarios """

diccionario = {'nombre':'Diego', 'edad':'30', 'carrera':'Ingenieria'}
diccionario_alterno = dict()

# Impresion del tipo de dato de un diccionaro
print(type(diccionario))
print(type(diccionario_alterno))

print(diccionario['carrera'])
print(diccionario.get('nombre'))

#editar una key del diccionario
diccionario["nombre"] = "Juan"

#añadir nuevos elementos
diccionario['semestre'] = '8to'

# devuelve las claves del diccionario
print(diccionario.keys() )     

print(diccionario.values() )

print(diccionario.items() )

for key,valor in diccionario.items():
    print(f"la key es: {key}, el valor es {valor}")

print(diccionario)






