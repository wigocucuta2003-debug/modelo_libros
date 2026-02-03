from libro_modelo import libro_modelo
from autor import autor

obj_autor = autor()
objecto_libro = libro_modelo("accion")
dato_cntidad = input("ingrese la cantidad de hojas: ")
objecto_libro.get_cantidad_hojas(dato_cntidad)
cantidad_hojas = objecto_libro.mostrar_cantidad_hojas()

objecto_libro.ver_inf_autor(obj_autor)   