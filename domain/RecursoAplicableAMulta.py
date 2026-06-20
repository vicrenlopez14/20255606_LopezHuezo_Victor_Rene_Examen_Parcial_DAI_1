from abc import abstractmethod


class RecursoAplicableAMulta:
    @abstractmethod
    def calcular_penalizacion(self):
        return NotImplementedError()