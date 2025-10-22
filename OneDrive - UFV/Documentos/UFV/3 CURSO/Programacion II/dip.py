'''
titulo: principio de inversión de dependencias
autor: alejandro.gonzalez
fecha: 22.10.2025
descripcion: sistema de notificaciones para enviar mensajes por Email, Push y SMS 
aplicando el principio DIP. Esto significa que el sistema de notificaciones (módulo de alto nivel) 
no debe depender de las implementaciones específicas (módulos de bajo nivel), 
sino de abstracciones (interfaces).
'''

# Interfaz abstracta para los métodos comunes (enviar mensaje)

from abc import ABC, abstractmethod

class Notificador(ABC):
    @abstractmethod
    def enviar(self, mensaje: str):
        pass

# Clases con la lógica específica de cada medio de notificación

class NotificadorEmail(Notificador):
    def enviar(self, mensaje: str):
        return f"Enviando Email: {mensaje}"

class NotificadorPush(Notificador):
    def enviar(self, mensaje: str):
        return f"Enviando notificación PUSH: {mensaje}"

class NotificadorSMS(Notificador):
    def enviar(self, mensaje: str):
        return f"Enviando SMS: {mensaje}"

# Clase de alto nivel: sistema de notificaciones que depende solo de la abstracción Notificador

class SistemaNotificaciones:
    def __init__(self, notificador: Notificador):
        self.notificador = notificador

    def notificar(self, mensaje: str):
        print(self.notificador.enviar(mensaje))

# Código para comprobar que el sistema cumple el DIP

# Se instancian notificaciones específicas
email = NotificadorEmail()
push = NotificadorPush()
sms = NotificadorSMS()

# Sistema de notificaciones con cada tipo
sistema_email = SistemaNotificaciones(email)
sistema_push = SistemaNotificaciones(push)
sistema_sms = SistemaNotificaciones(sms)

# Se usa el método notificar y el código no cambia, solo cambia la implementación
sistema_email.notificar("Hola por Email")
sistema_push.notificar("Hola por Push")
sistema_sms.notificar("Hola por SMS")
