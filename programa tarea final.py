# Matriz de artículos
inventario = [
    ["01", "Teclado", 5, 10],
    ["02", "Mouse", 12, 10],
    ["03", "Monitor", 5, 8],
    ["04", "USB", 20, 15],
    ["05", "Audifonos", 7, 7]
]

# Función para calcular cuánto se debe pedir de cada uno de los artículos
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Lista final de pedidos
print("LISTA DE PEDIDOS")

for articulo in inventario:

    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", pedido)
    print("----------------------")