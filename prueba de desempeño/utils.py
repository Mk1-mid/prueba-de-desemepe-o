def agregar_producto(inventario, titulo,autor,categoria, precio, cantidad,venta,descuento):

    # Variable to check if the product already exists
    encontrado = False
    # Browse all items in inventory
    for productos in inventario:
        # If you find a product with the same name
        if productos["titulo"] == titulo:
            encontrado = True
            print("already exists")
            break
    # If the product does not exist, add it to the inventory.
    if not encontrado:
        # Create the dictionary for the new product
        productos = {
            "titulo":titulo,
            "autor": autor,
            "categoria":categoria,
            "precio": precio,
            "cantidad": cantidad,
            "venta":venta,
            "descuento":descuento 
        }
        # Add the product to the list
        inventario.append(productos)
        return(inventario)


def mostrar_producto(inventario):

    # Check if the inventory is empty
    if len(inventario) == 0:
        print("The inventory is empty")
        return
    # Scan and print each product with its information
    for producto in inventario:
        print(f"""title: {producto['titulo']}| author: {producto["autor"]}| category: {producto["categoria"]}| Price: {producto['precio']}
                | Amount: {producto['cantidad']}| sold: {producto['vendidas']}discounts{producto["descuentos"]}""")


def buscar_producto(inventario, titulo):

    # Browse all products
    for productos in inventario:
        # If you find the product by name
        if titulo == productos["titulo"]:
            return(productos)
    # No products found
    else:
        return None


def actualizar_producto(inventario, nombre, nueva_categoria,nuevo_autor,nuevo_precio, nueva_cantidad):

    # Browse all products
    for productos in inventario:
        # If you find the product by name
        if nombre == productos["titulo"]:
            # Update the price only if it is not None
            if nuevo_autor is not None:
                productos["autor"] = nuevo_autor
            if nueva_categoria is not None:
                productos["categoria"] = nueva_categoria
            if nuevo_precio is not None:
                productos["precio"] = nuevo_precio
            if nueva_cantidad is not None:
                productos["cantidad"] = nueva_cantidad
            print(f"product {nombre} updated")
            return(True)
        else:
            print("product not found")
            return(False)


def eliminar_producto(inventario, nombre):

    # Browse all products
    for productos in inventario:
        # If you find the product by name
        if nombre == productos["titulo"]:
            # Remove the product from the list
            inventario.remove(productos)
            print("deleted product")
            return (True)
    # If the product was not found
    else:
        print("product not found")
        return(False)


def calcular_total(inventario):

    # Accumulator for total value
    total = 0
    # Total product quantity counter
    cantidad_productos = 0

    # Browse each product
    for producto in inventario:
        # Add up the quantity of each product
        cantidad_productos += producto["cantidad"]
        # Add up the total value (price * quantity of each product)
        total += producto["precio"] * producto["cantidad"]

    # Print the result of all statistics
    print(f"Total value of inventory  : {total} and the total amount is {cantidad_productos}")
    return(inventario)


def calcular_ingresos(inventario):
    #create the variables for income and total income    
    ingreso = 0
    ingreso_total= 0
    # Browse each product
    for productos in inventario:
        precio = productos['precio']
        ventas = productos['ventas']
        descuento = productos.get('descuento', 0)
        #take prices and sales to calculate income 
        ingreso += precio * ventas
        precio_con_descuento = precio * (1 - descuento/100)
        ingreso_total += precio_con_descuento * ventas
    
    print(f"Net Income (without deductions): ${ingreso:.2f}")
    print(f"Total Revenue (with discounts): ${ingreso_total:.2f}")
    print(f"Total discounts applied: ${ingreso - ingreso_total:.2f}")


def reporte_autor(inventario):
    #create the dictionary to store sales by author
    ventas_por_autor = {}
    # Browse each product
    for productos in inventario:
        autor = productos['autor']
        ventas = productos['ventas']
        precio = productos['precio']
        total = ventas * precio
        #check if the author is in the created dictionary
        if autor in ventas_por_autor:
            ventas_por_autor[autor]['cantidad'] += ventas
            ventas_por_autor[autor]['total'] += total
        else:
            ventas_por_autor[autor] = {
            'cantidad': ventas,
            'total': total
            }
    
    print("sales by author:")
    for autor, datos in ventas_por_autor.items():
        print(f"{autor}: {datos['cantidad']} books sold - ${datos['total']:.2f}")



def vender_producto(inventario,titulo_v,cantidad_v,precio_v,):
    # Browse each product
    for productos in inventario:
        cantidad=productos["cantidad"]
        precio=productos["precio"]
        precio_v=precio*cantidad_v
        #if the book is in the inventory
        if titulo_v== productos["titulo"]:
            #verify that there are enough items in inventory 
            if cantidad_v<= cantidad:
                #if sales exceed 300,000, you get a 10% discount
                if precio_v>=300000:
                    precio_v=(precio*cantidad_v)*0.9
                    print("tiene un descuento del 10% ")

                cant=productos["cantidad"]
                nueva_cantidad=cant-(cantidad_v*0.5)
                ventas=productos["ventas"]
                productos["ventas"]=ventas+(cantidad_v*0.5)
                productos["cantidad"]=nueva_cantidad
                return (True)
            
            elif cantidad_v > cantidad :
                return False
        
def mas_vendidos (inventario):
    #sort the list using the lambda function to perform anonymous execution of the key
    mas_v= sorted(inventario, key=lambda producto: producto['ventas'], reverse=True)[:3]
    #loop through the products printing the products using the best_selling function to sort and enumerate to list them
    for i, producto in enumerate(mas_v, 1):
        print(f"{i}. {producto['titulo']} - {producto['ventas']} units sold")


