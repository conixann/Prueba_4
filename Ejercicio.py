def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
    1. Agregar libro
    2. Buscar libro
    3. Eliminar libro
    4. Actualizar disponibilidad
    5. Mostrar libros
    6. Salir
    =====================================
""")

def leer_opc():
    while True:
        try:
            opc = int(input("Ingrese una opción de el 1 al 6: "))
            if opc < 1 or opc > 6:
                return -1,"Error, debe ingresar una opción válida entre 1 y 6"
            return opc, ""
        except:
            return -1, "Error, debe ingresar un número."
        
def validar_titulo(valor):
    if len(valor.strip())==0:
        return False, "El título no debe estar vacío"
    return True, ""

def validar_copias(valor):
    try:
        copias = int(valor)
        if copias < 0:
            return -1, "Error, el número debe ser mayor que 0"
        return True, ""
    except:
        return -1, "Error, debe ingresar un número"
    
def validar_prestamo(valor):
    try:
        prestamo = int(valor)
        if prestamo <= 0:
            return -1, "Error, el número debe ser igual o mayor que 0."
        return True, ""
    except:
        return -1, "Error, debe ingresar un número."
    
def agregar_libro(lista):
    while True:
        nombre = input("Ingrese nombre de el libro: ")
        validacion,mensaje = validar_titulo(nombre)
        if validacion:
            break
        print(mensaje)
    while True:
        copias = input("Ingrese cantidad de copias disponibles: ")
        validacion,mensaje = validar_copias(copias)
        if validacion != -1:
            break
        print(mensaje)
    while True:
        prestamo = input("Ingrese los días que se hara el prestamo: ")
        validacion,mensaje=validar_prestamo(prestamo)
        if validacion != -1:
            break
        print(mensaje)
    libro = {
        "nombre" : nombre,
        "copias" : copias,
        "prestamo" : prestamo,
        "disponible" : False,
    }
    lista.append(libro)
    print("Libro añadido correctamente. ")

def buscar_libros(valor,lista):
    for posicion,libro in enumerate(lista):
        if libro["nombre"] == valor:
            return posicion, ""
        return -1, "Error, libro no encontrado"
    
def mostrar_libro(lista,posicion):
    print("Nombre: ", lista[posicion]["nombre"])
    print("Copias: ", lista[posicion]["copias"])
    print("Prestamo: ", lista[posicion]["prestamo"])

def eliminar_libro(valor,lista):
    posicion,mensaje=buscar_libros(valor,lista)
    if posicion != -1:
        lista.pop(valor)
        print(f"El libro {valor} se ha eliminado.")
        return
    print(mensaje)

def actualizar_disponibilidad(lista):
    for libro in lista:
        if libro["copias"] >= 1:
            libro["disponible"] == True
        else:
            libro["disponible"] == False
    print("Datos actualizados. ")

libros = []

while True:
    mostrar_menu()
    opc = leer_opc()
    if opc == 1:
        agregar_libro(libros)
    elif opc == 2:
        if not libros:
            print("No hay libros registrados.")
            continue
        nombre = input("Ingrese nombre de el libro que desea buscar: ")
        posicion,mensaje=buscar_libros(nombre,libros)
        if posicion != -1:
            mostrar_libro(libros,posicion)
            break
        print(mensaje)
    elif opc == 3:
        if not libros:
            print("No hay libros registrados.")
            continue
        
    elif opc == 4: 
        if not libros:
            print("No hay libros registrados.")
            continue
        actualizar_disponibilidad(libros)
    elif opc == 5:
        if not libros:
            print("No hay libros registrados.")
            continue
    else:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break