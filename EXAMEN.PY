Libro = {
    'L001' : ['Sombras del Sur', 'A Rojas', 'novela',2019, 'AndesPress',False],
    'L002' : ['Python en Ruta', 'M. Diaz', 'tecnologia', 2023, 'CodeBooks', True ],
    'L003' : ['Mar y Viento', 'C. Silva', 'Poesia', 2017, 'Litoral', False],
    'L004' : ['Historia Breve', 'J. perez', 'historia', 2015, 'Cronos', False],
    'L005' : ['Mundos Lejanos', 'L.Torres', 'ciencia ficcion', 2021, 'Orion', True],
    'L006' : ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False],

}

Prestamos = {
    'L001' : [500, 4],
    'L002' : [700, 0],
    'L003' : [300, 10],
    'L004' : [400, 2],
    'L005' : [600, 1],
    'L006' : [350, 6],
    
    }
def Tilulo_Del_Libro(Titulo):
    return

def Nombre_Del_Autor(autor):
    return

def Genero_literario_Del_Libro(genero):
    return

def Año_de_publicacion(año):
    return 

def Editorial_que_publica_el_libro(editorial):
    return

def Indica_si_el_libro_es_una_novedad_editorial(es_novedad):
    return
    'S' = True
    'N' = False

def Valor_de_la_multa_por_dia_de_atraso_en_pesos(precio_multa):
    return

def Cantidad_de_copias_para_prestamo(copias_disponibles):
    return 

def leer_opcion():
    return

while True:
    try:
        print("1. Copias por género")
        print("2. Búsqueda de libros por rango de multa")
        print("3. Actualixar multa de libro")
        print("4. Agregar libro")
        print("5. Eliminar libro")
        print("6. Salir")
        opcion = ("elija una opcion")

        if opcion == "1":
            genero = input("ingrese genero literario")
            Genero_literario_Del_Libro(genero)
        elif opcion == "2":
            Cantidad_de_copias_para_prestamo
        elif opcion == "3":
            Valor_de_la_multa_por_dia_de_atraso_en_pesos
        elif opcion == "4":
            genero = input("ingrese genero literario")
            Genero_literario_Del_Libro(genero) 
            
        elif opcion == "5":
            print()
        elif opcion == "6":
            print()
        else:
            print()
    except: ValueError