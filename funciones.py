from inputs import *
import os
from datetime import date

#1: cargar notas
    #A.carga secuencial de 7 alumnos debe representarse mediante una matriz
def cargar_notas(notas:list, cantidad_alumnos:int, cantidad_notas:int) -> bool:
    retorno = False
    if type(notas) == list and type(cantidad_alumnos) == int and type(cantidad_notas) == int:
        retorno = True
        for fil in range(cantidad_alumnos):
            fila = [

            ]
            notas.append(fila)
            for col in range(cantidad_notas):
                numero = ingresar_entero_rango(1, 10, f"Ingrese la nota del alumno {fil+1} en el trimestre {col+1}: ", "Error: debe ingresar un numero del 1 al 10", "Error: solo puede ingresar numeros.")
                fila.append(numero)

    return retorno



#Obtener la cantidad de columnas de notas
def obtener_cantidad_columnas(notas:list):
    cantidad_columnas_notas = 0
    if len(notas)>0:
        cantidad_columnas_notas = len(notas[0]) 

    return cantidad_columnas_notas


#Mostrar trimestre con mejor promedio
def promediar_trimestres(notas: list):
    mejor_promedio = -1
    mejores_trimestres = []
    cant_trimestres = obtener_cantidad_columnas(notas)
    cant_alumnos = len(notas)
    for col in range(cant_trimestres):
        suma = 0
        for fil in range(cant_alumnos):
            suma += notas[fil][col]
        promedio = suma / cant_alumnos
        if promedio > mejor_promedio:
            mejor_promedio = promedio
            mejores_trimestres = [col + 1]    
        elif promedio == mejor_promedio:
            mejores_trimestres.append(col + 1)  
    if len(mejores_trimestres) == 1:
        print(f"El trimestre con mejor promedio es el {mejores_trimestres[0]} con {mejor_promedio:.2f}.")
    else:
        print(f"Empate! Los trimestres con mejor promedio son {mejores_trimestres} con {mejor_promedio:.2f}.")


#Mostrar porcentajes de aprobados y desaprobados
def mostrar_porcentajes(notas:list):
    aprobados = 0
    desaprobados = 0
    total = len(notas)
    for fil in range(total):
        desaprobo = False
        for col in range(obtener_cantidad_columnas(notas)):
            if notas [fil][col] <7:
                desaprobo = True
        if desaprobo:
            desaprobados += 1
        else:
            aprobados += 1
              
    porcentaje_aprobados = aprobados / total
    porcentaje_desaprobados = desaprobados / total
    print(f"El porcentaje de aprobados es {porcentaje_aprobados:.2%}")
    print(f"El porcentaje de desaprobados es {porcentaje_desaprobados:.2%}")


#Mostrar los alumnos desaprobados e informar si no los hay
def mostrar_desaprobados(notas:list):
    desaprobados = False
    i = 0
    print("Los alumnos desaprobados son:")
    for fila in notas:
        for nota in fila:
            if nota < 7 and nota > 4:
                print(f"Alumno {i+1}: notas = {fila}")
                desaprobados = True
                break
        i += 1
    if not desaprobados:
        print("No hay alumnos desaprobados")

    return desaprobados


#Mostrar aplazos
def mostrar_aplazados(notas:list):
    aplazados = False
    i = 0
    print(f"Los alumnos aplazados son: ")
    for fila in notas:
        for nota in fila:
            if nota <= 4:
                print(f"Alumno {i+1}: notas = {fila}")                
                aplazados = True
                break
        i += 1
    if not aplazados:
        print("No hay alumnos aplazados")

    return aplazados



#Reemplazar caracteres
def reemplazar_caracteres(cadena_original:str, caracter_viejo:str, caracter_nuevo:str) -> str:
    if type(cadena_original) == str and type(caracter_viejo) == str and type(caracter_nuevo) == str:
        cadena_nueva = ""
        for i in range(len(cadena_original)):
            if cadena_original[i] == caracter_viejo:
                cadena_nueva += caracter_nuevo
            else:
                cadena_nueva += cadena_original[i]
        return cadena_nueva
    else:
        return ""


#Convertir dato a entero
def convertir_a_int(fila) -> None:
    for i in range(len(fila)):
        if fila[i].isnumeric():
            fila[i] = int(fila[i])


#Split
def separar_cadena(cadena:str, separador:str) -> list:
    lista_separada = []
    if type(cadena) == str and type(separador) == str:
        palabra_actual = ""

        for i in range(len(cadena)):
            if cadena[i] == separador:
                lista_separada.append(palabra_actual)
                palabra_actual = "" #Tengo que resetear la palabra actual para que no se sigan acumulando las palabras anteriores
            else:
                palabra_actual += cadena[i]

        if palabra_actual != "":
            lista_separada.append(palabra_actual)

    return lista_separada


#Leer archivo csv a matriz
def leer_csv_matriz(nombre_archivo:str) -> list:
    matriz = []
    if os.path.exists(nombre_archivo):
        with open(nombre_archivo, "r", encoding = "utf-8") as archivo:
            archivo.readline()
            for linea in archivo:
                linea = reemplazar_caracteres(linea, "\n", "")
                fila_valores = separar_cadena(linea, ",")

                convertir_a_int(fila_valores)
                matriz.append(fila_valores)

    return matriz


#Guardar la matriz notas en un CSV 1) generar el nombre con la fecha de hoy 
def generar_nombre_archivo() -> str:
    hoy = date.today()
    nombre = hoy.strftime("%d-%m-%Y") + ".csv"
    return nombre


#Guardar el archivo CSV
def guardar_csv_matriz(matriz:list) -> bool:
    retorno = False
    if type(matriz) == list and len(matriz) > 0:
        retorno = True
        nombre_archivo = generar_nombre_archivo()
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            for i in range(len(matriz)):
                linea = ""
                for col in range(len(matriz[i])):
                    linea += str(matriz[i][col])
                    if col != len(matriz[i]) - 1:
                        linea += ","
                if i != len(matriz) - 1:
                    archivo.write(linea + "\n")
                else:
                    archivo.write(linea)

    return retorno
