from entidades.ingrediente import Ingrediente
from entidades.procedimiento import Procedimiento
from entidades.receta import Receta


ingrediente1 = Ingrediente("carne molida","200 gr",100)
ingrediente2 = Ingrediente("tomate","1 pieza",22)
ingrediente3 = Ingrediente("queso","10 gramos",70)

ingredientes = [ingrediente1, ingrediente2, ingrediente3]

proc1= Procedimiento(1,"preparar la carne a 180 grados")
proc2=Procedimiento(2,"preparar pan en una vaporera")

procedimientos=[proc1,proc2]




object1 = Receta("Hamburguesa",1,ingredientes,procedimientos)

precio_total = object1.calcular_precio_total()

print(f"el precio total de la reseta es {precio_total}")

print("")