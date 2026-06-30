from funciones import obtener_cantidad_columnas

#Mostrar la matriz notas
def mostrar_notas(notas:list):
    retorno = False
    if type(notas) == list:
        for fil in range(len(notas)):
            for col in range(obtener_cantidad_columnas(notas)):
                print(notas[fil][col], end = " ")
            print("")
    else:
        print("ERROR")
        retorno = True

    return retorno



