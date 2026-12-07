"""Modelo del caso de turnos: clases, reglas y decorador.

Se importa desde main.py. Importarlo no crea turnos ni imprime mensajes.
"""


def registrar_consulta(funcion):
    def ejecutar(*args, **kwargs):
        print("Consultando agenda...")
        return funcion(*args, **kwargs)
    return ejecutar


class Solicitante:
    def __init__(self, codigo, nombre):
        self.codigo = codigo
        self.nombre = nombre

    @classmethod
    def objeto_desde_datos(cls, datos):
        return cls(datos["codigo"], datos["nombre"])

    @staticmethod
    def codigo_valido(codigo):
        return type(codigo) is int and codigo > 0


class Oficina:
    def __init__(self, nombre):
        self.nombre = nombre

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        # Ambos accesos de escritura utilizan la misma validación.
        self.nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not (isinstance(valor, str) and valor.strip()):
            raise ValueError("Nombre inválido")
        self.__nombre = valor.strip()


class Turno:
    def __init__(self, codigo, solicitante, fecha_hora):
        if not self.codigo_valido(codigo):
            raise ValueError("El código debe ser un entero positivo")
        self.codigo = codigo
        self.solicitante = solicitante
        self.fecha_hora = fecha_hora
        self.__estado = "pendiente"

    def instrucciones(self):
        return f"Turno {self.codigo} - {self.fecha_hora}"

    def duracion_maxima(self):
        return 60

    def validar_duracion(self, minutos):
        if type(minutos) is not int:
            raise ValueError("Minutos enteros")
        limite = self.duracion_maxima()
        if not 0 < minutos <= limite:
            raise ValueError("Duración inválida")

    def confirmar(self, minutos):
        if self.__estado != "pendiente":
            raise ValueError("No pendiente")
        self.validar_duracion(minutos)
        self.__estado = "confirmado"

    def estado_actual(self):
        return self.__estado

    @staticmethod
    def codigo_valido(codigo):
        # Solo usa el dato recibido: no necesita un objeto ni una clase.
        return type(codigo) is int and codigo > 0

    @classmethod
    def desde_datos(cls, datos):
        # cls es quien recibe la llamada: también puede ser una subclase.
        return cls(**datos)

    @registrar_consulta
    def mostrar(self, *avisos, **opciones):
        canal = opciones.get("canal", "consola")
        print(f"[{canal}] {self.instrucciones()}")
        for aviso in avisos:
            print(aviso)

    @property
    def estado(self):
        return self.__estado


class TurnoPresencial(Turno):
    def __init__(self, codigo, solicitante, fecha_hora, sede, oficina):
        super().__init__(codigo, solicitante, fecha_hora)
        self.sede = sede
        self.oficina = oficina

    def instrucciones(self):
        texto = super().instrucciones()
        sede = "Sede " + self.sede
        nro = self.oficina
        detalle = f"{sede}, oficina {nro}"
        return texto + " | " + detalle


class TurnoVirtual(Turno):
    def __init__(self, codigo, solicitante, fecha_hora, plataforma, enlace):
        super().__init__(codigo, solicitante, fecha_hora)
        self.plataforma = plataforma
        self.enlace = enlace

    def instrucciones(self):
        texto = super().instrucciones()
        detalle = f"{self.plataforma}: {self.enlace}"
        return texto + " | " + detalle

    def duracion_maxima(self):
        return 30
