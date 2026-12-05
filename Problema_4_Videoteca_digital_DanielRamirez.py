# PROBLEMA 4: VIDEOTECA DIGITAL
#Jose Daniel Ramírez Murcia
#Ingeniería en IA y ciencia de datos
# Curso: Fundamentos de Programacion - UNAD
#Autoría propia

# El programa cuenta los titulos que cumplen dos criterios:
# calificacion minima y ano de lanzamiento minimo.

# 1. Crear la matriz con los datos de siete titulos.
# Cada fila contiene: titulo, ano, calificacion y genero.

catalogo = [
    ["Nuevo viaje", 2022, 8.5, "Accion"],
    ["Pasión oculta", 2018, 7.8, "Romance"],
    ["Caidas peligrosas", 2017, 9.2, "Drama"],
    ["Mentes perdidas", 2024, 6.5, "Suspenso"],
    ["Mundo oculto", 2020, 7.0, "Aventura"],
    ["Rio profundo", 2022, 6.9, "Documental"],
    ["Ciudad futura", 2025, 9.0, "Accion"]
]

# 2. Definir los criterios de seleccion.
calificacion_minima = 7
anio_minimo = 2020


# 3. Crear una funcion que cuente los titulos que cumplen los criterios.
def contar_titulos(catalogo, calificacion_minima, anio_minimo):

    # El contador comienza en cero.
    contador = 0

    # Recorrer uno por uno los titulos de la matriz.
    for registro in catalogo:

        # Obtener el ano y la calificacion del titulo actual.
        anio = registro[1]
        calificacion = registro[2]

        # Verificar que se cumplan las dos condiciones.
        if calificacion >= calificacion_minima and anio >= anio_minimo:

            # Si cumple ambas condiciones, aumentar el contador.
            contador = contador + 1

    # Devolver la cantidad total encontrada.
    return contador


# 4. Ejecutar la funcion y guardar el resultado.
total = contar_titulos(catalogo, calificacion_minima, anio_minimo)


# 5. Mostrar el resultado en pantalla.
print("RESULTADO DE LA VIDEOTECA")
print("Cantidad de titulos que cumplen los criterios:", total)
