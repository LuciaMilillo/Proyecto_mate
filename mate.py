#AGREGO UNA LINEA

print("Bienvenido a la ronda de mate")

mate = "mate"


def agregar_azucar():
    global mate
    azucar = "azucar"
    print("agregando azucar")
    mate = mate + " dulce "


def agregar_agua():
    global mate
    agua = "agua"
    print("agregando agua")
    mate = mate + " cebado "


def cebar_mate():
    global mate
    cebada = True
    while cebada == True:
        respuesta = input("¿Cebar mate?")

        if respuesta.lower() == "si":
            rta2 = input("dulce o amargo?").lower()

            if rta2 == "dulce":
                agregar_azucar()
                agregar_agua()

                print(mate)
                mate = "mate"
            else:
                agregar_agua()
                print(mate)
                mate = "mate"
        else:
            cebada = False


cebar_mate()
