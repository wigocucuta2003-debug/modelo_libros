from api_datos_autores import api_lista_autores
from libros_modelo import libro_modelo
from autores import autor_modelo

obj_api = base_datos_libros()
abj_autor1 = autor_modelo("nelson","14/06/2000")
obj_autor2 = autor_modelo("pedro", "14/06/2000")
obj_autor3 = autor_modelo("maria", "14/06/2000")

obj_api.agregar_autores(abj_autor1)
obj_api.agregar_autores(obj_autor2)
obj_api.agregar_autores(obj_autor3)

obj_api.mostrar_informacion()
