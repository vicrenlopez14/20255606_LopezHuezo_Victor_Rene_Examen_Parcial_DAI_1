from domain.Recurso import Recurso

multa_por_dia=2.50

class PrestamoLibro(Recurso):
    def __init__(self, identificador, horas_atraso):
        super().__init__(identificador, horas_atraso)

    def calcular_penalizacion(self):
        return multa_por_dia * ((self._horas_atraso / 24).__floor__())