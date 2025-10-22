'''
titulo: principio de segregación de interfaces
autor: alejandro.gonzalez
fecha: 22.10.2025
descripcion: sistema con diferentes tipos de impresoras, aplicando el ISP. 
El objetivo es que cada clase implemente solo las interfaces que necesita, 
evitando métodos inútiles o vacíos.
'''

from abc import ABC, abstractmethod

# Interfaces separadas según funciones
# Interfaz para impresión
class Impresion(ABC):
    @abstractmethod
    def imprimir(self):
        pass

# Interfaz para escaneo
class Escaneo(ABC):
    @abstractmethod
    def escanear(self):
        pass

# Interfaz para fax
class Fax(ABC):
    @abstractmethod
    def enviar_fax(self):
        pass

# Clases concretas implementando solo las interfaces que necesitan
# Impresora que solo imprime en blanco y negro
class ImpresoraBN(Impresion):
    def imprimir(self):
        return "Imprimiendo en blanco y negro"


# Impresora que solo imprime a color
class ImpresoraColor(Impresion):
    def imprimir(self):
        return "Imprimiendo en color"


# Impresora multifunción: imprime, escanea y manda fax
class ImpresoraMultifuncion(Impresion, Escaneo, Fax):
    def imprimir(self):
        return "Imprimiendo documento"

    def escanear(self):
        return "Escaneando documento"

    def enviar_fax(self):
        return "Enviando fax"

# Código para comprobar que el principio se cumple
def usar_impresora(impresora: Impresion):
    print(impresora.imprimir())

# Creamos instancias
imp_bn = ImpresoraBN()
imp_color = ImpresoraColor()
imp_multi = ImpresoraMultifuncion()

# Usamos la función solo con la interfaz Impresion
usar_impresora(imp_bn)
usar_impresora(imp_color)
usar_impresora(imp_multi)

# Para acceder a funciones únicas de multifunción:
print(imp_multi.escanear())
print(imp_multi.enviar_fax())

