# pruebas_lcs.py
# Aquí lanzo las pruebas de las tres versiones de LCS.

from lcs_recursivo import lcs_recursivo_len
from lcs_hirschberg import hirschberg_lcs
from lcs_dinamico import lcs_dp
from utilidades import cadena_aleatoria, medir_tiempo_memoria


def ejecutar_pruebas():
    # tamaños pequeños para la recursiva (si se suben mucho se vuelve lentísima)
    tamanos_pequenos = [8, 10, 12, 14, 15]

    # estos son para Hirschberg y la versión dinámica (ahora ya 5 tamaños y el mayor >= 1000)
    tamanos_grandes = [100, 250, 500, 750, 1000]

    print("=== PRUEBAS LCS ===\n")

    # --------- Versión recursiva
    print(">>> Versión A: Recursiva directa")
    print("Tamaño | Tiempo (s) | Memoria KB")
    for n in tamanos_pequenos:
        a = cadena_aleatoria(n)
        b = cadena_aleatoria(n)
        t, mem, _ = medir_tiempo_memoria(lcs_recursivo_len, a, b)
        print(f"{n:6d} | {t:.6f} | {mem/1024:.2f}")
    print()

    # --------- Hirschberg
    print(">>> Versión B: Hirschberg")
    print("Tamaño | Tiempo (s) | Memoria KB | Long LCS")
    for n in tamanos_grandes:
        a = cadena_aleatoria(n)
        b = cadena_aleatoria(n)
        t, mem, lcs = medir_tiempo_memoria(hirschberg_lcs, a, b)
        print(f"{n:6d} | {t:.6f} | {mem/1024:.2f} | {len(lcs)}")
    print()

    # --------- Programación dinámica tabular
    print(">>> Versión C: Dinámica tabular")
    print("Tamaño | Tiempo (s) | Memoria KB | Long LCS")
    for n in tamanos_grandes:
        a = cadena_aleatoria(n)
        b = cadena_aleatoria(n)
        t, mem, lcs = medir_tiempo_memoria(lcs_dp, a, b)
        print(f"{n:6d} | {t:.6f} | {mem/1024:.2f} | {len(lcs)}")


if __name__ == "__main__":
    ejecutar_pruebas()
