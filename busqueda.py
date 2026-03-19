
lista = [5, 10, 15, 20, 25, 30, 35, 40]
def pedir_numero (lista, objetivo):
    inicio = 0 
    fin = len(lista) -1 

    while inicio <= fin:
        medio = (inicio + fin ) //2
        if lista [medio] == objetivo:
            return medio 
        elif lista [medio] < objetivo:
            inicio = medio +1 
        else:
            fin = medio - 1 

    return -1 
seguir = "si"
while seguir == "si":
    numero_pedido = int(input("¿que numero quiere?"))
    resultado = pedir_numero (lista, numero_pedido)
    if resultado != -1: 
        print (f"talla encontrada en la poscision: {resultado}")
    else:
        print("talla no disponible ")
    seguir = input("¿quieres buscar otra talla? (si/no): ")