

# Diccionario de inventario
inventario = {
    "camisa": {"precio": 20.5, "cantidad": 15},
    "pantalon": {"precio": 35.0, "cantidad": 10},
    "zapatos": {"precio": 50.0, "cantidad": 5},
    "sombrero": {"precio": 12.0, "cantidad": 0},
    "chaqueta": {"precio": 60.0, "cantidad": 3}
}

def verificar_producto():
    """Función que verifica si un producto existe y su stock"""
    producto = input("¿Qué producto buscas? ").lower()
    
    if producto in inventario:
        producto_info = inventario[producto]
        
        if producto_info["cantidad"] > 0:
            print(f" Tenemos {producto}. Precio: ${producto_info['precio']}, Stock: {producto_info['cantidad']}")

        else:
            print(f" {producto} está agotado")
    else:
        print(f"No tenemos {producto} en el inventario")

# Usar la función
print("Bienvenido al sistema de inventario")
while True:
    verificar_producto()
    
    otra_vez = input("\n¿Buscar otro producto? (sí/no): ").lower()
    if otra_vez != 'sí' and otra_vez != 'si':
        break