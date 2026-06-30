#Verificar string
def verificar_cadena_entera(cadena:str) -> bool:
    if len(cadena) > 0 and cadena != "-":
        bandera_entero = True
        for i in range(len(cadena)):
            caracter = cadena[i]
            ascii_caracter = ord(caracter)
            if (ascii_caracter > 57 or ascii_caracter < 48) and (i != 0 or caracter != "-"):
                bandera_entero = False
                break
    else:
        bandera_entero = False

    return bandera_entero


#Verificar int
def ingresar_entero(mensaje:str, mensaje_error:str) -> int:
    numero_entero = input(mensaje)
    while not verificar_cadena_entera(numero_entero):
        print(mensaje_error)
        numero_entero = input(mensaje)
    numero_entero = int(numero_entero)
    
    return numero_entero


#Ingresar entero entre x e y
def ingresar_entero_rango(minimo:int, maximo:int, mensaje:str, mensaje_error:str, mensaje_error_string:str) -> int:
    numero_entero = ingresar_entero(mensaje, mensaje_error_string)
    while numero_entero > maximo or numero_entero < minimo:
        print(mensaje_error)
        numero_entero = ingresar_entero(mensaje, mensaje_error_string)

    return numero_entero







