

def f_continente(continente,listado_paises):
    print (f"<-----paises en {continente}----->")
    for pais in listado_paises:
        if continente == pais["continente"]:
            print (f"+ {pais["nombre"]}")


    return "<--------------------------------->"

def f_poblacion(p_menor,p_mayor,listado_paises):
    print ("-----paises con poblacion de...---")
    print (f"-----{p_menor} hasta {p_mayor}-----")
    for pais in listado_paises:
        if p_menor <= pais["poblacion"] and p_mayor >=  pais["poblacion"]:
            print(f"+ {pais["nombre"]} :{pais["poblacion"]} de habitantes")
    print ("<--------------------------------->")
    return ""

def f_superficie(superficie_menor,superficie_mayor,listado_paises):
    print ("-----paises con superficie entre-----")
    print (f"-----{superficie_menor} hasta {superficie_mayor}-----")
    for pais in listado_paises:
        if superficie_menor <= pais["superficie"] and superficie_mayor >=  pais["superficie"]:
            print(f"+ {pais["nombre"]} :{pais["superficie"]}km²")
    print ("<--------------------------------->")
    return ""



