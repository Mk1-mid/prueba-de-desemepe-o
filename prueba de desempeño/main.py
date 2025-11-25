from datetime import date
from utils import (
    agregar_producto,
    mas_vendidos,
    calcular_total,
    actualizar_producto,
    buscar_producto,
    eliminar_producto,
    vender_producto,
    calcular_ingresos,
    reporte_autor
)
fecha=date.today()
nombre_cliente=[]

# Inicializa el inventario como una lista vacía
inventario = [{"titulo":"el nombre del viento",
            "autor": "patric rotfut",
            "categoria":"fantasia",
            "precio": 85000.0,
            "cantidad": 20,"ventas":0},
            {"titulo":"el temor de un hombre sabio",
            "autor": "patric rotfut",
            "categoria":"fantasia",
            "precio": 80000.0,
            "cantidad": 25,"ventas":0},
            {"titulo":"sherlock holmes y el sabueso de baskervill",
            "autor": "sir arthur conan doil",
            "categoria":"misterio",
            "precio": 65000.0,
            "cantidad": 40,"ventas":4},
            {"titulo":"sherlock holmes diario en rosa",
            "autor": "sir arthur conan doil",
            "categoria":"fantasia",
            "precio": 65000.0,
            "cantidad": 40,"ventas":2},
            {"titulo":"el señor de los anillos ya comunidad del anillo",
            "autor": "r.r. tolkien",
            "categoria":"fantasia",
            "precio": 105000.0,
            "cantidad": 10,
            "ventas":0},
            {"titulo":"mid",
            "autor": "yo",
            "categoria":"fan",
            "precio": 100000.0,
            "cantidad": 10,"ventas":1},

]
nombre=input("User name: ").lower().strip()
venta={
    nombre:inventario
}
# Initialize the menu option
opt = 0

# Main menu that repeats until the user selects exit (option 7)
while opt != 7:
    nombre_cliente.append(venta)
    try:
        # Show the menu and ask for the option
        opt = int(
            input(
                """ Menu:
1. Add book
2. Sell book
3. Search for product
4. Update product
5. Delete product
6. Statistics
7. Log out
Choose an option: """
            )
        )

        # Executes the function according to the selected option
        if opt == 1:
            # Request information about the new product
            titulo = input("Book title: ").lower().strip()
            autor = input("Author's name: ").lower().strip()
            categoria = input("book category: ").lower().strip()
            precio = float(input("Price of the book: "))
            cantidad = int(input("Quantity of books: "))
            # Call the function to add the product
            agregar_producto(inventario,titulo, autor,categoria, precio, cantidad)

        elif opt == 2:
            # Display all products in inventory
            titulo_v= input("Name of the book you want to buy: ").lower().strip()
            cantidad_v = int(input("Number of books you will purchase: "))
            precio_v=0
            vender_producto(inventario,titulo_v,cantidad_v,precio_v,)
            if vender_producto(inventario,titulo_v,cantidad_v,precio_v):
                    print(f"gracias {nombre} por su compra de: {titulo_v} el en la fecha{fecha}")
                    print(f"compro {cantidad_v} tiene que pagar {precio_v}")
            else:
                print("compra invalida")
                
    

        elif opt == 3:
            # Request the name of the product to search for
            titulo = input("Name of the book you want to search for: ").lower().strip()
            # Search for the product
            producto = buscar_producto(inventario, titulo)
            # Display the search results
            if producto:
                print(f"Product found: {producto}")
            else:
                print("Product not found")

        elif opt == 4:
            # Request the name of the product to be updated
            nombre = input("Nombre del libro a actualizar: ").lower().strip()
            nuevo_autor = input("New author : ")
            nueva_categoria = input("New category: ")
            nuevo_precio = input("New price : ")
            nueva_cantidad = input("New amount ):")

            # Convert to None if empty, or to float/int if it has a value
            nuevo_precio = float(nuevo_precio) if nuevo_precio else None
            nueva_cantidad = int(nueva_cantidad) if nueva_cantidad else None

            # Update the product and display the result
            if actualizar_producto(inventario, nombre, nueva_categoria,nuevo_autor,nuevo_precio, nueva_cantidad):
                print("Product successfully updated")
            else:
                print("Product not found")

        elif opt == 5:
            # Request the name of the product to be removed
            nombre = input("Name of the product to be removed: ").lower().strip()
            # Elimina el producto y muestra el resultado
            if eliminar_producto(inventario, nombre):
                print("Product removed")
            else:
                print("Product not found")

        elif opt == 6:
            # Calcula y muestra las estadísticas del inventario
            calcular_total(inventario)
            mas_vendidos (inventario)
            reporte_autor( inventario)
            calcular_ingresos(inventario)


        elif opt == 7:
            # Farewell message and exit from the program
            print("See you later!")
            break

        else:
            # Message if the option is invalid
            print("Invalid option")

    except ValueError:
        # Catch errors if the user enters a non-numeric value
        print("Error: You must enter a valid number")