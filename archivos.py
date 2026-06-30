from funciones import *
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