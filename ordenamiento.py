def ord_nombre(listado_paises):
    temp = list(dic["nombre"] for dic in listado_paises)
    temp = sorted(temp)
    for pais in temp:
        for i in listado_paises:
            if pais in i["nombre"]:
                print (i["nombre"])
                print ("")


def ord_superficie(listado_paises):
    temp = list(dic["superficie"] for dic in listado_paises)
    temp = sorted(temp)
    for pais in temp:
        for i in listado_paises:
            if pais == i["superficie"]:
                print (f"{i["nombre"]} tiene: {i["superficie"]}KM²")
                print ("")


def ord_poblacion(listado_paises):
    temp = list(dic["poblacion"] for dic in listado_paises)
    temp = sorted(temp)
    for pais in temp:
        for i in listado_paises:
            if pais == i["poblacion"]:
                print (f"{i["nombre"]} tiene: {i["poblacion"]} habitantes")
                print ("")
