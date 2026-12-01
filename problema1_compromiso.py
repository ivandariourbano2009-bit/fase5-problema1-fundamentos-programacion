"""Fase 5 - Evaluacion Final POA
Problema 1: Clasificacion del nivel de compromiso de sesiones.
Autor: Ivan Dario Urbano Chavez
Curso: Fundamentos de Programacion - 213022
"""


def clasificar_compromiso(duracion, clics):
    """Retorna Alto, Bajo o Medio segun duracion y numero de clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    """Muestra el ID del cliente y su clasificacion final."""
    print("=" * 54)
    print("INFORME DE NIVEL DE COMPROMISO DE LAS SESIONES")
    print("=" * 54)
    print(f"{'ID cliente':<15}{'Duracion (s)':<16}{'Clics':<10}{'Nivel'}")
    print("-" * 54)

    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{duracion:<16}{clics:<10}{nivel}")

    print("=" * 54)


def main():
    sesiones = [
        [1001, 240, 12],
        [1002, 45, 7],
        [1003, 150, 9],
        [1004, 200, 2],
        [1005, 90, 5],
        [1006, 300, 10],
    ]
    generar_informe(sesiones)


if __name__ == "__main__":
    main()
