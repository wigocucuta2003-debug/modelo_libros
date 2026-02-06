#Abstracción, Encapsulamiento, Herencia y Polimorfismo

class libro_modelo:
    def __init__(self, genero):
        self.fecha = " "
        self.cantidad_hojas = " "
        self.tematica = " "
        self.genero = genero 


# get
    def get_fecha(self):
        return self.fecha
    
    def get_cantidad_hojas(self):
        return self.cantidad_hojas
    
    def get_tematica(self):
        return self.tematica
    
    def get_genero(self):
        return self.genero
    
#set
    def set_fecha(self):
        return self.fecha
    
    def set_cantidad_hojas(self):
        return self.cantidad_hojas
    
    def set_tematica(self):
        return self.tematica
    
    def set_genero(self):
        return self.genero
    


# hacer responsabilidad de la clase

    def registrar_cantidad_hojas(self, ):
        mensaje = "se registraron  hojas en la base de datos"
        return mensaje

    def registrar_fecha(self, ):
        mensaje = "se registró la fecha en la base de datos"
        return mensaje
    def mostrar_cantidad_horas(self, ):
        mensaje = "el libro tiene la siguiente cantidad de hojas: "
        return mensaje

    def mostrar_tematica(self, ):
        mensaje = "la temática del libro es:"
        return mensaje  
    
    def mostrar_cantidad_hojas(self, ):
        mensaje = "el libro tiene la siguiente cantidad de hojas: "
        mensaje = mensaje 
        
        
    def registrar_tematica(self, ):
        #SQL
        mensaje = "se registró la temática en la base de datos"
        return mensaje
    
    def mostrar_tematica(self, ):
        #SQL
        mensaje = self.get_tematica()
        return mensaje


    def inf_autor(obj_autor):
        obj_autor.ver_info()
          
    


