

menu_pizza = {
    'Vegetariano': [ 
        {
            'Producto': 'Pizza Margarita',
            'Precio': 450.00
        },
        {
            'Producto': 'Pizza 4 Quesos',
            'Precio': 600.00
        },
        {
            'Producto': 'Pizza Pimientos',
            'Precio': 500.00
        }
    ],
    'No Vegetariano': [
        {
            'Producto': 'Pizza Pepperoni',
            'Precio': 550.00
        },
        {
            'Producto': 'Pizza Napolitana',
            'Precio': 650.00
        }
    ]
}

pedidos = []



def tomar_orden():

    cliente = input('Digite el nombre del cliente: ')

    print('Elegir la opcion deseada: ')
    for count, x in enumerate(menu_pizza.keys()):
        print(f'{count+1} - {x}')
    tipo_pizza = int(input('\nElegir la opcion por el numero: '))
    tipo_pizza = list(menu_pizza.keys())[tipo_pizza-1]

    print('Elegir la opcion deseada: ')
    for count, x in enumerate(menu_pizza[tipo_pizza]):
        print(f'{count+1} - {x['Producto']} ... RD${x['Precio']}')
    sabor_pizza = int(input('\nElegir la opcion por el numero: '))
    sabor_pizza = menu_pizza[tipo_pizza][sabor_pizza-1]

    cantidad_pizza = int(input('Digite la cantidad de pizzas: '))


    pedidos.append({
            "cliente": cliente,
            "pizza": sabor_pizza['Producto'],
            "cantidad": cantidad_pizza,
            "subtotal": cantidad_pizza*sabor_pizza['Precio']
        })



while True:

    print('Bienvenido a Bella Napoli')

    print('Elegir la opcion deseada: ')
    print('1- Registrar orden')
    print('2- Ver las ordenes')
    print('3- Salir')
    opciones = int(input('\nElegir la opcion por el numero (1-3): '))

    match(opciones):
        case 1:
            tomar_orden()
        case 2:
            print(pedidos)
        case 3:
            break
        case _:
            print('elegir una de las opciones mencionadas')


