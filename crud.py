import csv
import os

def creacion_csv(encabezado):
    if not os.path.exists("paises.csv"):
        with open ("paises.csv","a",encoding="UTF-8",newline="")as archivo:
            escritor = csv.DictWriter(archivo,fieldnames=["nombre","poblacion","superficie","continente"])
            escritor.writeheader()

def añadir_csv(dic):
    if os.path.exists("paises.csv"):
        with open("paises.csv","a")as archivo:
            escritor = csv.DictWriter(archivo,fieldnames=["nombre","poblacion","superfie","continente"])
            escritor.writerow({"nombre":dic["nombre"],"poblacion":dic["poblacion"],"superficie":dic["superficie"],"continente":dic["continente"]})
            
def actualizar_csv(lista_libros):
    lista = []
    if os.path.exists("paises.csv"):
        with open("paises.csv","w")as archivo:
            escritor = csv.DictWriter(archivo,fieldnames=["nombre","poblacion","superfie","continente"])
            escritor.writeheader()
            for i in lista_libros:
                    escritor.writerow({"nombre":i["nombre"],"poblacion":i["poblacion"],"superficie":i["superficie"],"continente":i["continente"]})
        
def cargar_datos():
    if os.path.exists("paises.csv"):
        lista = []
        with open("paises.csv","r")as archivo:
            escritor = csv.DictReader(archivo,fieldnames=["nombre","poblacion","superfie","continente"])
            for i in escritor:
                lista.append({"nombre":i["nombre"],"poblacion":i["poblacion"],"superficie":i["superficie"],"continente":i["continente"]})
    else:
        return[]


