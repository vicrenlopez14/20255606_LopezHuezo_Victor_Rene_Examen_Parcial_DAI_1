class Bibliotecario:
    def __init__(self, codigo_usuario, nombre_empleado):
        self.__codigo_usuario=codigo_usuario
        self.__nombre_empleado=nombre_empleado

    @property
    def codigo(self):
        return self.__codigo_usuario

    @property
    def nombre(self):
        return self.__nombre_empleado

    def __str__(self):
        return f"Codigo bibliotecario: {self.__codigo_usuario} | Nombre bibliotecario: {self.__nombre_empleado}"
