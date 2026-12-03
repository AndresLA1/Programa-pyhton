"""
Fase 5 - Evaluación Final POA
Problema 3: Control de inventario interactivo.
"""


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def procesar_inventario_interactivo() -> None:
    print("=" * 55)
    print("SISTEMA DE CONTROL DE INVENTARIO SUPERMERCADO")
    print("=" * 55)

    try:
        n = int(input("Ingrese la cantidad de productos a registrar: "))
    except ValueError:
        print("Por favor, ingrese un número válido.")
        return

    inventario = []

    # Captura de datos por teclado
    for i in range(n):
        print(f"\nProducto {i + 1}:")
        nombre = input("Nombre del artículo: ")
        stock_actual = int(input("Cantidad de stock actual: "))
        stock_minimo = int(input("Cantidad de stock mínimo requerido: "))
        inventario.append([nombre, stock_actual, stock_minimo])

    # Procesamiento y salida
    print("\n" + "=" * 55)
    print("REPORTE FINAL DE REABASTECIMIENTO")
    print("=" * 55)

    for item in inventario:
        nombre, stock_actual, stock_minimo = item
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre:<25} | Cantidad a pedir: {cantidad_pedir}")

    print("=" * 55)


if __name__ == "__main__":
    procesar_inventario_interactivo()