from domain.PrestamoLibro import PrestamoLibro
from domain.RegistroAtencion import RegistroAtencion
from domain.UsoSalaEstudio import UsoSalaEstudio

PrestamoLibro(20, "ID001")

# reg1_recursos= [PrestamoLibro(),
#                 UsoSalaEstudio()]
reg1 = RegistroAtencion("REG-2026-A", "A001", "B001", "Panchito Perez", [])



print(reg1.codigo)
print(reg1.bibliotecario)
reg1.cargar_recurso(PrestamoLibro( "ID001" , 10))
print(reg1.recursos.__str__())
reg1.cargar_recurso(UsoSalaEstudio( "ID001" , 20, 0.50))
print(reg1.recursos.__str__())
reg1.cargar_recurso(PrestamoLibro( "ID001", 30 ))
print(reg1.recursos.__str__())
reg1.cargar_recurso(UsoSalaEstudio( "ID001" , 40, 0.25))
print(reg1.recursos.__str__())

print(UsoSalaEstudio("ID002", 18, 0.50 ).calcular_penalizacion())