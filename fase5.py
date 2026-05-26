# ==========================================
# Dayana Marcela Valenzuela Erazo
# Grupo: 213022A_2201
# Programa: Fundamentos de programación
# Código Fuente: Autoría propia
# ==========================================
# PROGRAMA: Auditoría de Inventario
# ==========================================

# Matriz de artículos
inventario = [
    [101, "Arroz", 5, 10],
    [102, "Azúcar", 12, 10],
    [103, "Café", 3, 8],
    [104, "Sal", 15, 10],
    [105, "Aceite", 2, 6]
]

# ------------------------------------------
# Función para calcular cantidad a pedir
# ------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido


# ------------------------------------------
# Mostrar lista de pedidos
# ------------------------------------------
print("LISTA DE PEDIDOS")
print("---------------------------")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("---------------------------")