# Funciones para generar cadenas y para medir tiempo/memoria.

import random
import time
import tracemalloc

ALFABETO = "ACGT"   # alfabeto que estoy usando para las pruebas


def cadena_aleatoria(n):
    # genera una cadena aleatoria de longitud n
    return "".join(random.choice(ALFABETO) for _ in range(n))


def medir_tiempo_memoria(func, *args):
    # empezamos a medir memoria
    tracemalloc.start()
    inicio = time.perf_counter()

    res = func(*args)

    fin = time.perf_counter()
    actual, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tiempo = fin - inicio

    # devolvemos el tiempo, memoria pico y el resultado que devolvió la función
    return tiempo, pico, res
