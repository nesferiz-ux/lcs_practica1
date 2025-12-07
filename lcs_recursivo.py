#  Esta es la más lenta, de los tres
# pero sirve para poder entender mejor la definición del problema.

def lcs_recursivo_len(a, b, i=0, j=0):
    # si se llega al final de alguna cadena ya no habrá más coincidencias
    if i == len(a) or j == len(b):
        return 0

    # si las letras coinciden, avanzamos en las dos
    if a[i] == b[j]:
        return 1 + lcs_recursivo_len(a, b, i+1, j+1)

    # si no coinciden, probamos las dos opciones posibles que existen de continuar avanzando entre
    # avanzar en a o avanzar en b
    op1 = lcs_recursivo_len(a, b, i+1, j)
    op2 = lcs_recursivo_len(a, b, i, j+1)

    return max(op1, op2)
