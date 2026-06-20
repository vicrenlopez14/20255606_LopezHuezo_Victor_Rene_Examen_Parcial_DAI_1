from domain.Recurso import Recurso


class UsoSalaEstudio(Recurso):
    def __init__(self, multa, identificador, horas_atraso, factor_penalizacion):
        super().__init__(multa, identificador, horas_atraso)
        self._factor_penalizacion: float = factor_penalizacion

    def calcular_penalizacion(self):
        return self._factor_penalizacion * self._horas_atraso