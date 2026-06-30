from menu import *
from funciones import *
from prints import *
from inputs import *


notas = []
opcion = 0
datos_cargados = False

mostrar_menu()
while opcion != 7:
    opcion = ingresar_entero_rango(1, 7, "Ingrese su opcion: ", "Error: solo debe ingresar numeros del 1 al 7", "Error: ingrese un numero del 1 al 7")

    if opcion == 1:
        cant_alumnos = ingresar_entero("Ingrese la cantidad de alumnos: ", "Ingrese una cantidad valida (numeros)")
        cant_notas = ingresar_entero("Ingrese la cantidad de trimestres: ", "Ingrese una cantidad valida (numeros)")
        cargar_notas(notas, cant_alumnos, cant_notas)
        mostrar_notas(notas)
        datos_cargados = True

    elif opcion == 2:
        notas_csv = leer_csv_matriz("notas.csv")
        if len(notas_csv) > 0:
            notas.clear()
            for fila in notas_csv:
                notas.append(fila)
            mostrar_notas(notas)
            datos_cargados = True
        else:
            print("Error: no se pudo leer el archivo notas.csv")

    elif opcion == 3:
        if datos_cargados:
            mostrar_desaprobados(notas)
        else:
            print("Error: primero debe cargar las notas (opcion 1 o 2)")

    elif opcion == 4:
        if datos_cargados:
            mostrar_aplazados(notas)
        else:
            print("Error: primero debe cargar las notas (opcion 1 o 2)")

    elif opcion == 5:
        if datos_cargados:
            mostrar_porcentajes(notas)
        else:
            print("Error: primero debe cargar las notas (opcion 1 o 2)")

    elif opcion == 6:
        if datos_cargados:
            promediar_trimestres(notas)
        else:
            print("Error: primero debe cargar las notas (opcion 1 o 2)")

    elif opcion == 7:
        print("Saliendo...")

    if opcion != 7:
        mostrar_menu()
