#author Martinez Olea Omar
def ver_laberinto(archivo):
    with open(archivo, 'r') as archivo:
        todas_filas = int(archivo.readline().strip())
        todas_columnas = int(archivo.readline().strip())

        laberinto = []
        for _ in range(todas_filas):
            linea = [celda.strip() for celda in archivo.readline().strip().split(',')]
            laberinto.append(linea)

    return laberinto, todas_filas, todas_columnas


def localizarEyS(laberinto, caracter):
    for fila in range(len(laberinto)):
        for columna in range(len(laberinto[0])):
            if laberinto[fila][columna] == caracter:
                return (fila, columna)
    return None


def movimiento(laberinto, espacio_visitado, fila, columna):
    num_filas = len(laberinto)
    num_columnas = len(laberinto[0])

    if fila < 0 or fila >= num_filas or columna < 0 or columna >= num_columnas:

        return False
    nuevo_valor = laberinto[fila][columna]

    if nuevo_valor in ('0', 'E', 'S') and not espacio_visitado[fila][columna]:
        return True

    return False


def busca_salida(laberinto):
    posicion_e = localizarEyS(laberinto, 'E')
    posicion_s = localizarEyS(laberinto, 'S')

    if posicion_e is None or posicion_s is None:
        print("No hay Entrada o Salida")
        return

    # movimientos_direccion 
    # son:  arriba, abajo, izquierda, derecha
    movimientos_direccion = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # pila, cada elemento es posicion_actual, ruta_hasta_ahora
    nueva_pila = [(posicion_e, [posicion_e])]

    # casillas de los que ya hemos visitado
    visitado = [[False for _ in range(len(laberinto[0]))] for _ in range(len(laberinto))]

    while nueva_pila:
        posicion_actual, camino = nueva_pila.pop()
        ultima_fila, ultima_columna = posicion_actual

        if posicion_actual == posicion_s:
            print("Felicidades, escapaste del laberinto")
            for paso in camino:
                print(paso)
            return

        if not visitado[ultima_fila][ultima_columna]:
            visitado[ultima_fila][ultima_columna] = True

            for d in movimientos_direccion:
                nueva_fila = ultima_fila + d[0]
                nueva_columna = ultima_columna + d[1]

                if movimiento(laberinto, visitado, nueva_fila, nueva_columna):
                    nueva_ruta = camino + [(nueva_fila, nueva_columna)]
                    nueva_pila.append(((nueva_fila, nueva_columna), nueva_ruta))

    print("No existe camino posible de la entrada a la salida, perdonnnn")


if __name__ == "__main__":
    archivo_laberinto = "entrada.txt"
    laberinto, filas, columnas = ver_laberinto(archivo_laberinto)

    print("Laberinto")
    for fila in laberinto:
        print(' '.join(fila))
    busca_salida(laberinto)