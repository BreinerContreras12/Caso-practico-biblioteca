""" Importaciones de las clases de los otros archivos """

from Libro_modelo import Libro_modelo
from autor_modelo import autor_modelo
from base_datos_libro_modelo import base_datos_libro_modelo
from api_datos_autores import api_datos_autores

""" METODOS DE LA BASE DE DATOS PARA LA CLASE base_datos_libro_modelo (LISTA DE OBJETOS) """
""" Creacion de la instancia del objeto de la clase base_datos_libro_modelo """

obj_bd_libro = base_datos_libro_modelo()

""" Creamos 4 objetos de tipo libro """
obj_libro1 = Libro_modelo("3 de febrero","650","ficcion")
obj_libro2 = Libro_modelo("6 de febrero","125","drama")
obj_libro3 = Libro_modelo("9 de febrero","289","romance")
obj_libro4 = Libro_modelo("12 de febrero","453","ficcion")

""" Uso del metodo append (guardar) para objetos de tipo libro """
obj_bd_libro.guardar_libro(obj_libro1)
obj_bd_libro.guardar_libro(obj_libro2)
obj_bd_libro.guardar_libro(obj_libro3)
obj_bd_libro.guardar_libro(obj_libro4)

""" Uso del metodo extend (extender) para objetos de tipo libro """
obj_libro5 = Libro_modelo("15 de febrero","859","drama")
obj_libro6 = Libro_modelo("18 de febrero","714","ficcion")
nueva_lista = [obj_libro5,obj_libro6]
obj_bd_libro.extender_libros(nueva_lista)

""" Uso del metodo insert (insertar) para objetos de tipo libro """
obj_libro7 = Libro_modelo("21 de febrero","412","terror")
obj_bd_libro.insertar_libros(obj_libro7,0)

""" Uso del metodo remove (eliminar) para objetos de tipo libro """
obj_bd_libro.eliminar_libro(obj_libro7)

""" Uso del metodo pop (eliminar por posicion) para objetos de tipo libro"""
obj_bd_libro.eliminar_por_pos_libro(1)

""" Uso del metodo index (buscar) para objetos de tipo libro """
indice = obj_bd_libro.buscar_libro(obj_libro4)
print(f"El libro fue encontrado en la posicion: {indice}")

""" Uso del metodo count (contar) para objetos de tipo libro """
obj_bd_libro.contar_libro(obj_libro5)

""" Uso del metodo sort (ordenar) para objetos de tipo libro """
#obj_bd_libro.ordenar_libros()
obj_bd_libro.ordenar_libros()

""" Uso del metodo reverse (invertir) para objetos de tipo libro """
obj_bd_libro.invertir_libros()

""" Este metodo se usa para imprimir la informacion de la clase hasta el momento"""
obj_bd_libro.mostrar_info_libro()

""" Aqui terminan los metodos de la clase base_datos_libro (lista de objetos) """

""" METODOS DE LA BASE DE DATOS PARA LA CLASE api_datos_autores (LISTA DE LISTAS) """
""" Creacion de la instancia del objeto de la clase api_datos_autores """

obj_datos_autores = api_datos_autores() 

""" Creamos 3 listas de autores """
autor1 = ["Juan", 33, "casado", "colombiano"]
autor2 = ["Ana", 28, "soltera", "peruana"]
autor3 = ["Luis", 40, "casado", "chileno"]

""" Uso del metodo append (guardar) para listas de tipo autor """
obj_datos_autores.guardar_autores(autor1)
obj_datos_autores.guardar_autores(autor2)
obj_datos_autores.guardar_autores(autor3)

""" Uso del metodo extend (extender) para listas de tipo autor """
autor4 = [["Camilo", 21, "soltero", "colombiano"]]
obj_datos_autores.extender_autores(autor4)

""" Uso del metodo insert (insertar) para listas de tipo autor """
autor5 = ["Carlos", 99, "casado", "colombiano"]
obj_datos_autores.insertar_autor(autor5, 1)

""" Uso del metodo remove (eliminar) para listas de tipo autor """
obj_datos_autores.eliminar_autor(autor1)

""" Uso del metodo pop (eliminar por posicion) para listas de tipo autor """
obj_datos_autores.eliminar_por_pos_autor(3)

""" Uso del metodo index (buscar) para listas de tipo autor """
pos = obj_datos_autores.buscar_autor("Carlos")
print(f"El autor Carlos esta en la posicion: {pos}")

""" Uso del metodo count (contar) para listas de tipo autor """
print(f"Hay {obj_datos_autores.contar_autores("colombiano")} autor(es) de esta nacionalidad")

""" Uso del metodo sort (ordenar) para lista de tipo autor """
obj_datos_autores.ordenar_autores()

""" Uso del metodo reverse (invertir) para listas de tipo autor """
obj_datos_autores.invertir_autores()

""" Uso del metodo mostrar_info_autores para listas de tipo autor """
obj_datos_autores.mostrar_info_autores()


