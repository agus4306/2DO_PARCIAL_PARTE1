from funciones import *
from inputs import *
from prints import *
from archivos import *

def mostrar_menu():
    print("Bienvenido al menu del sistema de gestion de notas de matematicas, elija una opcion: ")
    print("Opcion 1: Cargar notas manualmente")
    print("Opcion 2: Cargar notas desde archivo CSV")
    print("Opcion 3: Mostrar alumnos desaprobados")
    print("Opcion 4: Mostrar alumnos aplazados")
    print("Opcion 5: Mostrar porcentaje de aprobados y desaprobados")
    print("Opcion 6: Mostrar trimestre con mejor promedio")
    print("Opcion 7: Salir")

def elegir_opcion():
    mostrar_menu()
    seleccion = ingresar_entero_rango(1, 7, "Ingrese su opcion: ", "Error: solo debe ingresar numeros", "Error: ingrese un numero del 1 al 7")
    return seleccion


