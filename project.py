# Instanciamos el diccionario
armas = dict()

# Funcion para imprimir el menu de opciones de la aplicacion 
def menu():
        """ Imprime el menu principal"""
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
        print("x           Menu Armas            x")
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
        print("x    - 1. Añadir Arma             x")
        print("x    - 2. Buscar Arma             x")
        print("x    - 3. Modificar Arma          x")
        print("x    - 4. Eliminar Arma           x")
        print("x    - 5. Mostrar Todas las Armas x")
        print("x    - 6. Salir                   x")
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")

# Funcion para imprimir el menu de opciones de busqueda
def menu_busqueda():
        """ Imprime el menu de busqueda"""
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
        print("x          Menu Busqueda          x")
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
        print("x    - 1. Por nombre              x")
        print("x    - 2. Por tipos               x")
        print("x    - 3. Por escalado            x")
        print("x    - 4. Volver                  x")
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")

# Funcion para imprimir cada arma con un formato global
def print_arma(nombre, arma):
    """ Imprime cada arma con un formato """
    print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
    print("Nombre: "+ nombre)
    print("Tipo: "+ arma['Tipo'])
    print("Daño: "+ str(arma['Daño']))
    print("Escalado: "+ arma['Escalado'])
    print("Ubicacion: "+ arma['Ubicacion'])
    print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")

# Funcion para insertar armas en el diccionario de armas 
def insertar_arma(armas):
    """ Inserta armas en el diccionario

    Args:
        validar: variable que uso para los bucles de validacion
        armas: diccionario ya instanciado donde introducir armas
        nombre: nombre del arma y clave
        tipo: tipo de arma encuestion  
        daño: daño del arma que debe ser numero entero
        escalado: atributo con el escala el arma 
        ubicacion: ubicacion en la que se encuetra el arma
        nextAction: variable para volver al menu principal

    Returns:
        Un objeto arma dentro del diccionario con la clave y los atributos todos validados
    """
    validar = False

    while not validar:
        nombre = input("Insertar nombre de arma:")
        if not nombre:
            print("El nombre no puede estar vacio")
        elif nombre in armas:
            print("Ya existe un arma con ese nombre")
        else:
            validar = True
    validar = False

    while not validar:
        tipo = input("Insertar tipo de arma:")
        if not tipo:
            print("El tipo no puede estar vacio")
        else:
            validar = True
    validar = False

    while not validar:
        try:
            daño = int(input("Insertar daño:"))
            if daño <= 0:
                print("El daño no puede ser negativo, ni cero")
            else:
                validar = True
        except ValueError:
            print("El daño debe ser un numero entero")
    validar = False

    while not validar:     
        escalado = input("Insertar escalado:")
        if not escalado:
            print("El escalado no puede estar vacio")
        else:
            validar = True
    validar = False

    while not validar:
        ubicacion = input("Insertar ubicacion:")
        if not ubicacion:
            print("La ubicacion no puede estar vacia")
        else: 
            validar = True

  
    armas[nombre] = {"Tipo":tipo, "Daño":daño, "Escalado":escalado, "Ubicacion":ubicacion}
    print("Elemento introducido correctamente")
    
    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")
     
# Funcion para general de buscar armas
def busqueda_arma(armas):
    """Criterio de busqueda

    Args:
        armas: diccionario ya instanciado
        menu: llamada a la funcion que imprime el menu de busqueda
        validar: variable que uso para el bucle de validar la variable action
        action: variable para seleccionar la opcion del menu de busqueda

    Returns:
        llama a una segunda funcion para buscar en funcion de la opcion elegida
    """
    validar = False
    while not validar:
        menu_busqueda()
        try:
            action = int(input("Elige una opcion introduciendo su numero:"))
            if action < 1 and action > 4:
                input("Debes introducir un valor nuemrico incluido en el menu(press enter)")
            else:
                validar = True

        except ValueError:
            input("Debes introducir un valor numerico(press enter)")
     
    if action == 1:
        buscar_nombre(armas)
    elif action == 2:
        buscar_tipo(armas)
    elif action == 3:
        buscar_escalado(armas)
    elif action == 4:
        main()

# Funcion para buscar por nombre del arma
def buscar_nombre(armas):
    """ Busca una arma por su nombre

    Args:
        armas: diccionario de armas
        nombre: variable por la que buscar en el diccionario
        print_arma: funcion para imprimir los datos del arma con un formato
        nextAction: variable para volver al menu principal

    Returns:
        busca un arma segun el nombre introducido y la devuelve por la funcion print_arma
    """
    nombre = input("¿Introduce el nombre del arma que desees?")

    if nombre in armas:
        print_arma(nombre, armas[nombre])
    else:
        print("Arma no encontrada")
    
    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")

# Funcion para buscar por tipo del arma
def buscar_tipo(armas):
    """ Busca una arma por su tipo

    Args:
        armas: diccionario de armas
        tipo: variable por la que buscar en el diccionario
        print_arma: funcion para imprimir los datos del arma con un formato
        nextAction: variable para volver al menu principal

    Returns:
        busca un arma segun el tipo introducido y la devuelve por la funcion print_arma
    """
    coincidencia = False

    tipo = input("¿Introduce el tipo de arma que desees?")
    for nombre, arma in armas.items():
        if arma["Tipo"].lower() == tipo.lower():
            print_arma(nombre, arma)
            coincidencia = True
    if not coincidencia:
        print("No se ha encontrado ningun arma de ese tipo")

    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")

# Funcion para buscar por escalado del arma
def buscar_escalado(armas):
    """ Busca una arma por su escalado

    Args:
        armas: diccionario de armas
        escalado: variable por la que buscar en el diccionario
        print_arma: funcion para imprimir los datos del arma con un formato
        nextAction: variable para volver al menu principal

    Returns:
        busca un arma segun el escalado introducido y la devuelve por la funcion print_arma
    """
    coincidencia = False

    escalado = input("¿Introduce el escalado del arma que desees?")
    for nombre, arma in armas.items():
        if arma["Escalado"].lower() == escalado.lower():
            print_arma(nombre, arma)
            coincidencia = True
    if not coincidencia:
        print("No se ha encontrado ningun arma con ese escalado")

    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")
 


def modificar_arma(armas, nombre):
    for arma in armas:
        if arma["Nombre"] == nombre:
            print_arma(arma)
            print("Introduce los nuevos valores, si no quieres modificar un valor dejalo en blanco y un creo en el daño")
            nuevo_tipo = input("Insertar nuevo tipo de a1rma:")
            if not nuevo_tipo == "":
                arma["Tipo"] = nuevo_tipo
            nuevo_daño = int(input("Insertar nuevo daño:"))
            if not nuevo_daño == 0:
                arma["Daño"] = nuevo_daño   
            nuevo_escalado = input("Insertar nuevo escalado:")
            if not nuevo_escalado == "":
                arma["Escalado"] = nuevo_escalado  
            nueva_ubicacion = input("Insertar nueva ubicacion:")
            if not nueva_ubicacion == "":
                arma["Ubicacion"] = nueva_ubicacion
            resultado = input("Elemento modificado correctamente, deseas ver el resultado?(Y/N)")
            if resultado == "Y":
                print_arma(arma)

    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")


def eliminar_arma(armas, nombre):
    for arma in armas:
        if arma["Nombre"] == nombre:
            print_arma(arma)
            confirmacion = input("Estas seguro de que quieres eliminar este elemento?(Y/N)")
            if confirmacion == "Y":
                armas.remove(arma)
                print("Elemento eliminado correctamente")
            else:
                print("Operacion cancelada")
    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")


def monstrar_armas(armas):
    if len(armas) == 0:
        print("No hay armas en la lista")
    else:
        print("Mostrando todas las armas: "+str(len(armas)))
        for arma in armas:
            print_arma(arma)
    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")

def main():
    action = ""
    while not isinstance(action, int):
        menu()
        action = input("Elige una opcion introduciendo su numero:")
        try:
            action = int(action)
        except ValueError:
            input("Debes introducir un valor numerico(press enter)")
        else:
            if action > 0 and action < 7:
                if action == 1:
                    insertar_arma(armas)
                if action == 2:
                    busqueda_arma(armas)
                if action == 3:
                    nombre = input("¿Introduce el nombre del arma a modificar?")
                    modificar_arma(armas, nombre)
                if action == 4:
                    nombre = input("¿Introduce el nombre del arma a eliminar?")
                    eliminar_arma(armas, nombre)
                if action == 5:
                    monstrar_armas(armas)
                if action == 6:
                    print("Cerrando la aplicacion")
            else:
                action = ""
                input("Debes introducir un valor nuemrico incluido en el menu(press enter)")
    
main()
