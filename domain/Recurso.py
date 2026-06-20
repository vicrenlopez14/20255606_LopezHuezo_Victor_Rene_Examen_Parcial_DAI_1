from abc import ABC

from domain.RecursoAplicableAMulta import RecursoAplicableAMulta


class Recurso(RecursoAplicableAMulta):
    def __init__(self, identificador, horas_atraso):
        super().__init__()
        self._identificador:str =identificador
        self._horas_atraso:int = horas_atraso

    def __str__(self):
        return f"Prestamo de libro -- Identificador: {self._identificador} | Horas atraso: {self._horas_atraso}"
