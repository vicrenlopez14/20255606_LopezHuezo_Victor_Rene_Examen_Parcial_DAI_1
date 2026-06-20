from domain.Bibliotecario import Bibliotecario

class RegistroAtencion:
    def __init__(self, codigo, carnet_alumno, codigo_bibliotecario, nombre_bibliotecario, recursos):
        self.__codigo:str =codigo
        self.__carnet_alumno:str = carnet_alumno
        self.__bibliotecario:Bibliotecario = Bibliotecario(codigo_usuario=codigo_bibliotecario, nombre_empleado=nombre_bibliotecario)
        self.__recursos:list = recursos


    @property
    def codigo(self):
        return self.__codigo

    @property
    def carnet_alumno(self):
        return self.__carnet_alumno

    @property
    def bibliotecario(self):
        return self.__bibliotecario

    @property
    def recursos(self):
        return self.__recursos.copy()

    def cargar_recurso(self, nuevo_recurso):
        if len(self.recursos) == 4:
            raise ValueError("Límite de recursos por atención alcanzado")

        return self.__recursos.append(nuevo_recurso)