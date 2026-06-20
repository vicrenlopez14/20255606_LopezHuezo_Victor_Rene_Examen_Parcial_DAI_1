from dataclasses import dataclass

from domain.Bibliotecario import Bibliotecario
from domain.UsoSalaEstudio import lista_de_espera_factor


@dataclass(frozen=True)
class EstadoRegistro:
    estado:str = "Activa"

ESTADO_CUENTA_ACTIVA = EstadoRegistro(estado="Cuenta_Activa")
ESTADO_CUENTA_SUSPENDIDA =  EstadoRegistro("Cuenta_Suspendida")

class RegistroAtencion:
    def __init__(self, codigo, carnet_alumno, codigo_bibliotecario, nombre_bibliotecario, recursos):
        self.__codigo:str =codigo
        self.__carnet_alumno:str = carnet_alumno
        self.__bibliotecario:Bibliotecario = Bibliotecario(codigo_usuario=codigo_bibliotecario, nombre_empleado=nombre_bibliotecario)
        self.__recursos:list = recursos
        self.__estado: EstadoRegistro = ESTADO_CUENTA_ACTIVA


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

    @property
    def estado(self):
        return self.__estado

    def cargar_recurso(self, nuevo_recurso):
        if len(self.recursos) == 4 and self.estado is not ESTADO_CUENTA_SUSPENDIDA:
            raise ValueError("Límite de recursos por atención alcanzado")

        return self.__recursos.append(nuevo_recurso)

    def revision_saldos(self):
        suma_saldos = 0

        for recurso in self.recursos:
            suma_saldos = suma_saldos + recurso.calcular_penalizacion()

        promedio_saldos = suma_saldos / len(self.recursos)

        if promedio_saldos > 15 or (self.__bibliotecario.codigo.startswith("AUX") and lista_de_espera_factor > 10):
            self.__estado = ESTADO_CUENTA_SUSPENDIDA
            print("Se suspende la cuenta por abuso de recursos del campus.")
            return suma_saldos

        return suma_saldos
