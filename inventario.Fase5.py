inventario = [
    ["A01", "Arroz", 3, 10],
    ["A02", "Aceite", 8, 5],
    ["A03", "Azucar", 2, 7],
    ["A04", "Cafe", 10, 10],
    ["A05", "Leche", 1, 6]
]

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido

print("LISTA DE PEDIDOS")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("-------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)