armas = list()
def menu():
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

def menu_busqueda():
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
        print("x          Menu Busqueda          x")
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
        print("x    - 1. Por nombre              x")
        print("x    - 2. Por tipos               x")
        print("x    - 3. Por escalado            x")
        print("x    - 4. Volver                  x")
        print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")

def print_arma(arma):
    print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
    print("Nombre: "+arma['Nombre'])
    print("Tipo: "+arma['Tipo'])
    print("Daño: "+str(arma['Daño']))
    print("Escalado: "+arma['Escalado'])
    print("Ubicacion: "+arma['Ubicacion'])
    print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")

# Funcion para insertar armas en la lista de armas 
def insertar_arma(armas):
    # El programa le pide al usuario que introduzca todos los atributos para generar el elemento arma
    nombre = input("Insertar nombre de arma:")
    tipo = input("Insertar tipo de arma:")
    daño = int(input("Insertar daño:"))
    escalado = input("Insertar escalado:")
    ubicacion = input("Insertar ubicacion:")
    # Crea el objeto arma
    arma = {"Nombre":nombre, "Tipo":tipo, "Daño":daño, "Escalado":escalado, "Ubicacion":ubicacion}
    armas.append(arma)
    print("Elemento introducido correctamente")
    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")
     

def busqueda_arma(armas):
    action = ""
    while not isinstance(action, int):
        menu_busqueda()
        action = input("Elige una opcion introduciendo su numero:")
        try:
            action = int(action)
        except ValueError:
            input("Debes introducir un valor numerico(press enter)")
        else:
            if action > 0 and action < 5:
                if action == 1:
                    buscar_nombre(armas)
                if action == 2:
                    buscar_tipo(armas)
                if action == 3:
                    buscar_escalado(armas)
                if action == 4:
                    main()
            else:
                action = ""
                input("Debes introducir un valor nuemrico incluido en el menu(press enter)")


def buscar_nombre(armas):
    nombre = input("¿Introduce el nombre del arma que desees?")
    for arma in armas:
        if arma["Nombre"] == nombre:
            print_arma(arma)
    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")


def buscar_tipo(armas):
    tipo = input("¿Introduce el tipo de arma que desees?")
    for arma in armas:
        if arma["Tipo"] == tipo:
            print_arma(arma)
    nextAction = input("¿Desea realizar otra operacion?(Y/N)")
    if nextAction == "Y":
        main()
    else:
        print("Cerrando la aplicacion")


def buscar_escalado(armas):
    escalado = input("¿Introduce el escalado del arma que desees?")
    for arma in armas:
        if arma["Escalado"] == escalado:
            print_arma(arma)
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
            nuevo_tipo = input("Insertar nuevo tipo de arma:")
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
