from domain.PrestamoLibro import PrestamoLibro
from domain.RegistroAtencion import RegistroAtencion

PrestamoLibro(20, "ID001")

# reg1_recursos= [PrestamoLibro(),
#                 UsoSalaEstudio()]
reg1 = RegistroAtencion("REG-2026-A", "A001", "B001", "Panchito Perez", [])



print(reg1.codigo)
print(reg1.bibliotecario)
reg1.cargar_recurso(PrestamoLibro(20, "ID001" ))
print(reg1.recursos.__str__())
reg1.cargar_recurso(PrestamoLibro(20, "ID001" ))
print(reg1.recursos.__str__())
reg1.cargar_recurso(PrestamoLibro(20, "ID001" ))
print(reg1.recursos.__str__())
reg1.cargar_recurso(PrestamoLibro(20, "ID001" ))
print(reg1.recursos.__str__())
reg1.cargar_recurso(PrestamoLibro(20, "ID001" ))
print(reg1.recursos.__str__())
reg1.cargar_recurso(PrestamoLibro(20, "ID001" ))
print(reg1.recursos.__str__())
