class autor:
    def __init__(self):
        self.nombre = " "
        self.edad = " "
        self.nacionalidad = " "

#get
    def get_nombre(self):
        return self.nombre
    
    def get_edad (self):
        return self.edad
    
    def get_nacionalidad(self):
        return self.get_nacionalidad

#set
    def set_nombre(self):
        return self.nombre
    
    def set_edad (self):
        return self.edad
    
    def set_nacionalidad(self):
        return self.get_nacionalidad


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
