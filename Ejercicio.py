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
                return -1
            return opc
        except:
            return -1
        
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
        nombre = input("Ingrese nombre de el libro: ").title().strip()
        validacion,mensaje = validar_titulo(nombre)
        if validacion:
            break
        print(mensaje)
    while True:
        copias = input("Ingrese cantidad de copias disponibles: ").title().strip()
        validacion,mensaje = validar_copias(copias)
        if validacion != -1:
            break
        print(mensaje)
    while True:
        prestamo = input("Ingrese los días que se hara el prestamo: ").title().strip()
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

def eliminar_libro(nombre,libros):
    posicion,mensaje=buscar_libros(nombre,libros)
    if posicion != -1:
        libros.pop(posicion)
        print(f"El libro {nombre} se ha eliminado.")
        return
    print(mensaje)

def actualizar_disponibilidad(libros):
    for libro in libros:
        if libro["copias"] == int >= 1:
            libro["disponible"] == True
        else:
            libro["disponible"] == False
    print("Datos actualizados. ")

def mostrar_libros(lista):
    actualizar_disponibilidad(libros)
    print("=== LISTA DE LIBROS ===")
    for libro in lista:
        print("Nombre: ", libro["nombre"])
        print("Copias", libro["copias"])
        print("Prestamo: ", libro["prestamo"])
        if libro["disponible"] == True:
            print("Estado: Disponible")
        print("Estado: Sin copias")
        print("*"*30)

libros = []

while True:
    mostrar_menu()
    opc = leer_opc()
    if opc == -1:
        print("Error: debe ingresar una opción númerica entre 1 y 6")
        continue
    if opc == 1:
        agregar_libro(libros)
    elif opc == 2:
        if not libros:
            print("No hay libros registrados.")
            continue
        nombre = input("Ingrese nombre de el libro que desea buscar: ").title().strip()
        posicion,mensaje=buscar_libros(nombre,libros)
        if posicion != -1:
            mostrar_libro(libros,posicion)
            continue
        print(mensaje)
    elif opc == 3:
        if not libros:
            print("No hay libros registrados.")
            continue
        nombre = input("Ingrese nombre de el libro que desea eliminar: ").title().strip()
        eliminar_libro(nombre,libros)
        continue
    elif opc == 4: 
        if not libros:
            print("No hay libros registrados.")
            continue
        actualizar_disponibilidad(libros)
        continue
    elif opc == 5:
        if not libros:
            print("No hay libros registrados.")
            continue
        mostrar_libros(libros)
        continue
    else:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break