class api_lista_autores:
    def __init__(self):
        self.api_listas_autores = []

    def agregar_autores(self, nuevo_autor):
        datos_nuevos = [nuevo_autor.get_nombre(), nuevo_autor.get_fecha()]
        self.api_listas_autores.append(datos_nuevos)

    def mostrar_lista_autore(self):
        print(self.api_listas_autores)

        for i in range(len(self.api_listas_autores)):
            print("inprime por pociciones")
            print(self.api_listas_autores[i])

            for j in range(len(self.api_listas_autores)):
                print("imprime por pociciones de las hijas")
                print(self.api_listas_autores[i][j])

        