#esta es la clase
class base_datos_libros:
    def __init__(self):
        self.base_datos_libros = []

    def guardar_libro(self, obj_libro):
        self.base_datos_libros.append(obj_libro)

    def agragar_libro (self, nueva_lista):
        self.base_datos_libros.extend(nueva_lista)

    def insertar_libro(self, insertar_libro):
        self.base_datos_libros.insert(insertar_libro)

    def remover_libro(self, obj_libro):
        self.base_datos_libros.remove(obj_libro)

    def eliminar_libro(self, obj_libro):
        self.base_datos_libros.pop(obj_libro)

    def devolver_libro(self, obj_libro):
        self.base_datos_libros.index(obj_libro)

    def contar_libros(self, obj_libro):
        self.base_datos_libros.count(obj_libro)

    def ordenar_libros(self, obj_libro):
        self.base_datos_libros.sort(obj_libro)

    def invertir_orden_libro(self, obj_libro):
        self.base_datos_libros.reverse(obj_libro)

    def mostrar_informacion(self):
        for i in range (len(self.base_datos_libros)):
            tematica = self.base_datos_libros[i].get_tematica()
            fecha=self.base_datos_libros[i].get_fecha()
            print(f"tematica libro: {tematica} fecha del libro {fecha}, ")