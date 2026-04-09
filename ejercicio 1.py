#TP integrador
#Ana Clara Pennacchio
#DNI 41710268

#Ejecicio 1
nombre = ""
productos = ""
precio = ""
descuento = ""
total_s = 0                                 #sin descuento
total_c = 0                                 #con descuento
ahorro = 0                                  #ahorro total
promedio = 0
while not nombre.isalpha():             
    nombre = input("ingrese su nombre:")
while not productos.isdigit():
    productos = input("Ingrese la cantidad de productos: ")
productos = int(productos)                  #conversion a enteros
for i in range (1,productos+1,1):           #iteracion en la cantidad de productos
    while not precio.isdigit():
        precio = input(f"Ingrese el precio del {i} producto: ")
    precio = int(precio)
    total_s += precio                       #suma del total sin descuento
    while not (descuento == "s" or descuento == "S" or descuento == "n" or descuento == "N"): #Mientras no sea si o no
        descuento = input("¿Tiene descuento? Contestar con S/N: ")
    if descuento == "s" or descuento == "S":#Si tiene descuento    
        precio -= (precio/10)
    descuento = ""                          #Reinicia el descuento para la siguiente iteracion
    total_c += precio                       #suma total con descuento
    precio = ""                             #reinicio precio para siguiente iteracion
ahorro = total_s-total_c
promedio = total_s/productos
print(f"El total sin descuentos es: ${total_s}\nCon deescuentos: ${total_c:.2f}\nEl ahorro total: ${ahorro:.2f}\ny el promedio por producto es: ${promedio:.2f}")

