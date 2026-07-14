
acceso = True
peliculas = {'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False], 
            'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
            'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
            'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
            'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
            'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False], 
            'P107': ['Godzilla', 'drama', 110, 'B', 'Español', False], 
             }

cartelera = {'P101': [5990, 40], 
            'P102': [7990, 0], 
            'P103': [4990, 25], 
            'P104': [6990, 12],
            'P105': [8990, 8], 
            'P106': [7490, 3],
            'P107': [9000,67]}
def menu():
    try:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cúpos por género")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de la película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir")
        print("=====================================")
        opcion = int(input("Ingrese una opcion: "))
        return opcion
    except ValueError:
        print("Ingrese un numero entero para realizar cualquier procedimiento.")
        return 0

#Primera funcion 
def cpg(peliculas,  cartelera):
    print("========== CÚPOS POR GÉNERO ==========")
    total_cupos = 0
    genero_encontrar = False
    genero_buscar = input("Ingrese el nombre del genero que esta buscando: ").lower()
    print("=====================================")
    for codigo, datos_pelicula in peliculas.items():
        if genero_buscar == datos_pelicula[1]:
            genero_encontrar = True
            datos_cartelera = cartelera[codigo]
            print(f"Codigo: {codigo}")
            print(f"Pelicula: {datos_pelicula[0]}")
            print(f"Cupos: {datos_cartelera[1]}")
            total_cupos = total_cupos + datos_cartelera[1]
            print("=====================================")
        
    if genero_encontrar == False:
        print(f"No contamos con el genero {genero_buscar} en nuestra cartelera")
    elif total_cupos == 0:
        print(f"No quedan cupos disponibles para el genero {genero_buscar}")
    else:
        print(f"Total cupos: {total_cupos}")


def busqueda_precio():
    try:
        p_min = int(input("Ingrese el valor minimo: "))
        p_max = int(input("Ingrese el valor maximo: "))
        if p_min >= 0 and p_max >= 0:
            if p_max > p_min:
                return p_min, p_max
            else: 
                print("Error: el valor minimo debe ser menjor que el valor maximo, intente de nuevo")
        else: 
            print("Error: los precios no pueden ser negativos, intente de nuevo")
    except ValueError:
        print("Ingrese un valor entero, intente de nuevo")


def bpr(peliculas, cartelera):
    print("========== BÚSQUEDA DE PELÍCULAS POR RANGO DE PRECIO ==========")
    rango =busqueda_precio()
    print("=====================================")
    if not rango:
        return
    p_min, p_max = rango
    encontrado = False
    for codigo, datos_cartelera in cartelera.items():
        precio_pelicula = datos_cartelera[0]
        if p_min <= precio_pelicula <= p_max:
            encontrado = True
            nombre = peliculas[codigo][0]
            print(f"Codigo: {codigo}")
            print(f"Pelicula: {nombre}")
            print(f"Precio: {datos_cartelera[0]}")
            print(f"Cupos: {datos_cartelera[1]}")
            print("=====================================")
    if encontrado == False:
        print("No se encontraron peliculas en ese rango de precio")

def buscar_codigo(cartelera, codigo_buscar):
    if codigo_buscar in cartelera:
        return True
    else:
        return False

def app(cartelera):
    try:
        print("========== ACTUALIZAR PRECIO DE LA PELÍCULA ==========")
        codigo_buscar = input("Ingrese el codigo de la pelicula a buscar: ").upper()
        existe = buscar_codigo(cartelera, codigo_buscar)
        if existe:
            nuevo_precio = int(input("Ingrese el nuevo precio: "))
            if nuevo_precio > 0:
                cartelera[codigo_buscar][0] = nuevo_precio
                print("Precio actualizado con exito")
            else:
                print("El precio debe de ser mayor que 0")
        else:
            print("El codigo que busca no existe, intente de nuevo")
    except ValueError:
        print("Ingrese un numero entero, intente de nuevo")

def validar_codigo(peliculas, codigo_nuevo):
    if codigo_nuevo in peliculas or codigo_nuevo == "":
        return False
    else:
        return True
def validar_titulo(titulo_nuevo):
    if titulo_nuevo == "":
        return False
    else:
        return True
def validar_genero(genero_nuevo):
    if genero_nuevo == "":
        return False
    else:
        return True
def validar_duracion(duracion_nuevo):
    if duracion_nuevo <= 0:
        return False
    else:
        return True
def validar_idioma(idioma_nuevo):
    if idioma_nuevo == "":
        return False
    else:
        return True
def validar_es_3d(es_3d_nuevo):
    if es_3d_nuevo == "s" or es_3d_nuevo == "n":
        return True
    else:
        return False
def validar_clasifiacion(clasificacion_nuevo):
    if clasificacion_nuevo == "A" or clasificacion_nuevo == "B" or clasificacion_nuevo == "C":
        return True
    else: 
        return False
def validar_precio (precio_nuevo):
    if precio_nuevo <= 0:
        return False
    else:
        return True
def validar_cupos (cupos_nuevo):
    if cupos_nuevo <= 0:
        return False
    else:
        return True
def ap(peliculas, cartelera):
    try:
        print("========== AGREGAR PELÍCULA ==========")
        codigo_nuevo =input("Codigo: ").upper().strip()
        v1 = validar_codigo(codigo_nuevo, peliculas)
        titulo_nuevo = input("Titulo: ").strip()
        v2 = validar_titulo(titulo_nuevo)
        genero_nuevo = input("Genero: ").lower().strip()
        v3 = validar_genero(genero_nuevo)
        duracion_nuevo = int(input("Duracion: "))
        v4 = validar_duracion(duracion_nuevo)
        clasificacion_nuevo = input("Clasificacion: ").upper()
        v5 = validar_clasifiacion(clasificacion_nuevo)
        idioma_nuevo = input("Idioma: ").strip()
        v6 = validar_idioma(idioma_nuevo)
        es_3d_nuevo = input("3D ('s' o 'n'): ")
        v7 = validar_es_3d(es_3d_nuevo)
        precio_nuevo = int(input("Precio:"))
        v8 = validar_precio (precio_nuevo)
        cupos_nuevo = int(input("Cupos: "))
        v9 = validar_cupos(cupos_nuevo)
        if v1 and v2 and v3 and v4 and v5 and v6 and v7 and v8 and v9: 
            peliculas[codigo_nuevo] = [titulo_nuevo, genero_nuevo, duracion_nuevo, clasificacion_nuevo, idioma_nuevo, es_3d_nuevo == 's']
            cartelera[codigo_nuevo] = [precio_nuevo, cupos_nuevo]
            print("Pelicula registrada con exito")
    except ValueError:
        print("Ingreo mal un dato, intente de nuevo")
def ep (cartelera,peliculas):
    print("========== ELIMINAR PELÍCULA ==========")
    codigo_buscar = input("Ingrese el codigo de la pelicula a buscar: ").upper()
    existe = buscar_codigo(cartelera, codigo_buscar)
    if existe:
        del cartelera[codigo_buscar]
        del peliculas[codigo_buscar]
        print("Pelicula eliminada con exito")
    else: 
        print("la pelicula que buscaste no existe intentelo de nuevo")

while acceso:
    opcion = menu()
    if opcion == 1:
        cpg(peliculas, cartelera)
    elif opcion == 2:
        bpr(peliculas,cartelera)
    elif opcion == 3: 
        app(peliculas,cartelera)
    elif opcion == 4:
        ap(peliculas, cartelera)
    elif opcion == 5:
        ep(cartelera,peliculas)
    elif opcion == 6: 
        print("Gracias por usar, hasta pronto")
        acceso = False
    else:
        print("No existe esa opcion porfavor intentelo de nuevo ")