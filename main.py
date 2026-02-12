from entidades.ingrediente import Ingrediente
from entidades.procedimiento import Procedimiento
from entidades.receta import Receta


ingrediente1 = Ingrediente("carne molida","200 gr")
ingrediente2 = Ingrediente("tomate","1 pieza")
ingrediente3 = Ingrediente("queso","10 gramos")

ingredientes = [ingrediente1, ingrediente2, ingrediente3]

proc1= Procedimiento(1,"preparar la carne a 180 grados")
proc2=Procedimiento(2,"preparar pan en una vaporera")

procedimientos=[proc1,proc2]




object1 = Receta("Hamburguesa",1,ingredientes,procedimientos)

print("")