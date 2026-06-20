from domain.Recurso import Recurso

lista_de_espera_factor: int

class UsoSalaEstudio(Recurso):
    def __init__(self, identificador, horas_atraso):
        super().__init__(identificador, horas_atraso)
        self._factor_penalizacion: float = lista_de_espera_factor

    def calcular_penalizacion(self):
        return self._factor_penalizacion * self._horas_atraso