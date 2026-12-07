
def contar_titulos_criterios(catalogo, umbral_calificacion, anio_limite):
    """
    Cuenta cuántos títulos de la matriz cumplen simultáneamente con:
    - Calificación mayor o igual al umbral definido.
    - Año de lanzamiento mayor o igual al año límite establecido.
    """
    contador = 0
    
    for pelicula in catalogo:
        # Índices de cada fila:
        # [0] Título | [1] Año de lanzamiento | [2] Calificación | [3] Género
        anio_lanzamiento = pelicula[1]
        calificacion = pelicula[2]
        
        if calificacion >= umbral_calificacion and anio_lanzamiento >= anio_limite:
            contador += 1
            
    return contador


def main():
    # Matriz con 7 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    matriz_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Inception", 2010, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.4, "Drama"],
        ["Avatar: El camino del agua", 2022, 7.6, "Aventura"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.6, "Animación"],
        ["Interstellar", 2014, 8.7, "Ciencia Ficción"],
        ["Top Gun: Maverick", 2022, 8.3, "Acción"]
    ]
    
    # Criterios de popularidad y actualidad definidos
    umbral_calificacion = 8.0
    anio_limite = 2020
    
    # Llamado a la función modular
    total_cumplen = contar_titulos_criterios(
        matriz_videoteca, 
        umbral_calificacion, 
        anio_limite
    )
    
    # Presentación de resultados
    print("=== REPORTE DE CATÁLOGO - VIDEOTECA DIGITAL ===")
    print(f"Criterios: Calificación >= {umbral_calificacion} y Año >= {anio_limite}\n")
    print(f"Total de títulos en catálogo: {len(matriz_videoteca)}")
    print(f"Número total de títulos que cumplen ambos criterios: {total_cumplen}")


if __name__ == "__main__":
    main()
