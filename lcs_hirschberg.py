#algoritmo de Hirschberg para LCS.
# Uso programación dinámica en espacio lineal añadiendo divide y vencerás.

def _lcs_score_prefix(x, y):
    # calculo la última fila de la tabla de LCS(x, y) usando solo una dimensión
    fila_anterior = [0] * (len(y) + 1)

    for letra_x in x:
        fila_actual = [0]
        for j, letra_y in enumerate(y):
            if letra_x == letra_y:
                fila_actual.append(fila_anterior[j] + 1)
            else:
                # me quedo con el máximo entre lo que llevamos y lo de la fila anterior
                if fila_actual[-1] >= fila_anterior[j + 1]:
                    fila_actual.append(fila_actual[-1])
                else:
                    fila_actual.append(fila_anterior[j + 1])
        fila_anterior = fila_actual

    return fila_anterior


def hirschberg_lcs(a, b):
    m = len(a)
    n = len(b)

    if m == 0 or n == 0:
        return ""
    if m == 1:
        # si la letra se encuentra en b, la devolvemos como LCS
        return a if a[0] in b else ""

    mitad = m // 2
    izquierda = a[:mitad]
    derecha = a[mitad:]

    # puntuaciones de LCS para la parte izquierda
    score_izq = _lcs_score_prefix(izquierda, b)
    # puntuaciones de LCS para la parte derecha y trabajando sobre las cadenas a la inversa
    score_der = _lcs_score_prefix(derecha[::-1], b[::-1])

    # co esto podemos buscar el mejor punto para "partir" b
    mejor_k = 0
    mejor_valor = -1

    for k in range(n + 1):
        total = score_izq[k] + score_der[n - k]
        if total > mejor_valor:
            mejor_valor = total
            mejor_k = k

    b_izq = b[:mejor_k]
    b_der = b[mejor_k:]

    # para llamar a la recursiva sobre las mitades
    return hirschberg_lcs(izquierda, b_izq) + hirschberg_lcs(derecha, b_der)

