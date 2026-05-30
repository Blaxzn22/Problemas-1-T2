import random
import os
import time

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

def solicitar_tamano():
    while True:
        try:
            n = int(input("¿Cuántos elementos por lado debe tener la matriz cuadrada (N x N)? N = "))
            if n > 0:
                total = n * n
                disponibles = len(range(99, 1000))
                if total > disponibles:
                    print(f"El tamaño máximo permitido es 30 x 30 (hay {disponibles} números únicos entre 99 y 999).")
                else:
                    return n
        except ValueError:
            print("Por favor ingresa un número entero válido.")


def crear_matriz(n):
    numeros = random.sample(range(99, 1000), n * n)
    matriz = []
    for i in range(n):
        fila = numeros[i * n : (i + 1) * n]
        matriz.append(fila)
    return matriz


def mostrar_matriz(matriz):
    print("\n=== MATRIZ GENERADA  ===")
    for fila in matriz:
        print("  " + "  ".join(str(num) for num in fila))
    print()


def contar_y_recolectar(arreglo):
    if len(arreglo) == 1:
        num = arreglo[0]
        if num % 5 == 0 or num % 7 == 0:
            return 1, [num]
        else:
            return 0, []

    mitad = len(arreglo) // 2
    izquierda = arreglo[:mitad]
    derecha   = arreglo[mitad:]

    conteo_izq, lista_izq = contar_y_recolectar(izquierda)
    conteo_der, lista_der = contar_y_recolectar(derecha)

    return conteo_izq + conteo_der, lista_izq + lista_der


def calcular_multiplos_matriz(matriz):
    lista_plana = []
    for fila in matriz:
        for num in fila:
            lista_plana.append(num)
    return contar_y_recolectar(lista_plana)


def mostrar_multiplos(multiplos, n):
    print("=== NÚMEROS MÚLTIPLOS DE 5 O 7  ===")
    fila = []
    for num in multiplos:
        fila.append(str(num))
        if len(fila) == n:
            print("  " + "  ".join(fila))
            fila = []
    if fila:
        print("  " + "  ".join(fila))
    print()


def main():
    limpiar()
    print("=" * 50)
    print("  MATRIZ N x N  -  Divide y Vencerás")
    print("=" * 50)

    n = solicitar_tamano()

    time.sleep(1)
    limpiar()

    matriz = crear_matriz(n)
    mostrar_matriz(matriz)

    input("Presiona ENTER para ver los múltiplos de 5 o 7...")
    limpiar()

    total, multiplos = calcular_multiplos_matriz(matriz)
    mostrar_multiplos(multiplos, n)

    input("Presiona ENTER para ver el resumen final...")
    limpiar()

    print("=" * 50)
    print("  RESUMEN FINAL")
    print("=" * 50)
    print(f"Tamaño de la matriz               : {n} x {n} = {n * n} elementos")
    print(f"Total múltiplos de 5 o 7          : {total}")
    print("=" * 50)


if __name__ == "__main__":
    main()
