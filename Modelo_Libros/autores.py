class autor_modelo:
    def __init__(self, nombre, fecha):
        self.nombre = nombre
        self.fecha = fecha

#get
    def get_nombre(self):
        return self.nombre
    
    def get_fecha (self):
        return self.fecha
    

#set
    def set_nombre(self):
        return self.nombre
    
    def set_fecha (self):
        return self.fecha
    


# hacer responsabilidad de la clase 

    def registrar_datos(self):
        #SQL
        mensaje = "se registran los datos"
        return mensaje
    
    def buscar_autor(self, dato_buscar):
        mensaje = "autor existe en la base de datos" + dato_buscar
        return mensaje
    
    def borrar_autor (self,):
        mensaje = "el autor esta inactivo "
        return mensaje
    
    def ver_inf(self):
        print(f"nombre{self.nombre} - fecha")

#estos son los metodos

    def guardar_autor(self, obj_autor):
        self.base_datos_autor.append(obj_autor)

    def agragar_autor(self, nueva_lista):
        self.base_datos_autor.extend(nueva_lista)

    def insertar_(self, insertar_autor):
        self.base_datos_autor.insert(insertar_autor)

    def remover_autor(self, obj_autor):
        self.base_datos_autor.remove(obj_autor)

    def eliminar_autor(self, obj_autor):
        self.base_datos_autor.pop(obj_autor)

    def devolver_autor(self, obj_autor):
        self.base_datos_autor.index(obj_autor)

    def contar_autor(self, obj_autor):
        self.base_datos_autor.count(obj_autor)

    def ordenar_autor(self, obj_autor):
        self.base_datos_autor.sort(obj_autor)

    def invertir_orden_autor(self, obj_autor):
        self.base_datos_autor.reverse(obj_autor)

    def mostrar_informacion(self):
        for i in range (len(self.base_datos_libros)):
            tematica = self.base_datos_libros[i].get_tematica()
            fecha=self.base_datos_libros[i].get_fecha()
            print(f"tematica libro: {tematica} fecha del libro {fecha}, ")


