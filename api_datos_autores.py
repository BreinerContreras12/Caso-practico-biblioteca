class api_datos_autores:

    def __init__(self):

        self.api_lista_autores = []

    def guardar_autores(self, lista_autores):
        self.api_lista_autores.append(lista_autores)
        print(self.api_lista_autores)

    def extender_autores(self, nueva_lista):
        print(nueva_lista)
        self.api_lista_autores.extend(nueva_lista)
        print(self.api_lista_autores)

    def insertar_autor(self, lista_autores, pos):
        self.api_lista_autores.insert(pos, lista_autores)
        print(self.api_lista_autores)

    def eliminar_autor(self, lista_autores):
        self.api_lista_autores.remove(lista_autores)
        print(self.api_lista_autores)

    def eliminar_por_pos_autor(self, pos):
        self.api_lista_autores.pop(pos)
        print(self.api_lista_autores)

    def buscar_autor(self, nombre):
        for i, autor in enumerate(self.api_lista_autores):
            if autor[0] == nombre:
                return i
        return -1

    def contar_autores(self, nacionalidad):
        contador = 0
        for autor in self.api_lista_autores:
            if autor[3] == nacionalidad:
                contador += 1
        return contador

    def ordenar_autores(self):
        self.api_lista_autores.sort(key=lambda autor: autor[1])
        print(self.api_lista_autores)

    def invertir_autores(self):
        self.api_lista_autores.reverse()
    
    def mostrar_info_autores(self):
        print(self.api_lista_autores)