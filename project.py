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
     

def buscar_arma(armas, nombre):
    for arma in armas:
        if arma["Nombre"] == nombre:
                print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
                print("Nombre: "+arma['Nombre'])
                print("Tipo: "+arma['Tipo'])
                print("Daño: "+str(arma['Daño']))
                print("Escalado: "+arma['Escalado'])
                print("Ubicacion: "+arma['Ubicacion'])
                print("x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x=x")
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
                    nombre = input("¿Introduce el nombre del arma que desees?")
                    buscar_arma(armas, nombre)
                if action == 2:
                    nombre = input("¿Introduce el nombre del arma a modificar?")
                    modificar_arma(armas, nombre)
            else:
                action = ""
                input("Debes introducir un valor nuemrico incluido en el menu(press enter)")
  

main()
