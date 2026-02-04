class api_datos_autores:

    def __init__(self):
        self.api_lista_autores = []

    def guardar_autores(self, lista_autores):
        self.api_lista_autores.append(lista_autores)
        print(self.api_lista_autores)

    def extender_libros(self, nueva_lista):
        self.base_datos_libro.extend(nueva_lista)

    def insertar_libros(self, obj_libro, pos):
        self.base_datos_libro.insert(pos, obj_libro)

    def eliminar_libro(self, obj_libro):
        self.base_datos_libro.remove(obj_libro)

    def eliminar_por_pos_libro(self, obj_libro, pos):
        self.base_datos_libro.pop(pos, obj_libro)

    def buscar_libro(self, nombre_obj):
        self.base_datos_libro.index(nombre_obj)

    def contar_libro(self, valor):
        self.base_datos_libro.count(valor)

    def ordenar_libros(self):
        self.base_datos_libro.sort()

    def invertir_libros(self):
        self.base_datos_libro.reverse()