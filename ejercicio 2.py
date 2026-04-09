#TP integrador
#Ana Clara Pennacchio
#DNI 41710268

#Ejercicio 2
usuario_correcto = "alumno"
clave_correcta = "python123"
usuario = ""
clave = ""
nueva_clave = ""
confirmacion = ""
frase = "¡Un paso es mas que ninguno!"
opcion = 0
intentos = 0
for i in range (3):                         #3 oprtunidades
    usuario = input("Ingrese el usuario: ")
    clave = input("Ingrese la contraseña: ")
    if (usuario == usuario_correcto and clave == clave_correcta):
        break                               #Sale del for si coinciden con el usuario y la contraseña
    else:
        print("Intente nuevamente.")        #nuevo intento
        intentos +=1                        #contador de intentos
if intentos == 3:                           #Si falla tres veces
    print("Cuenta Bloqueada.")
else:
    while opcion != "4":                    #menu mientras no se seleccione salir
        opcion = input("1) Estado\n2) Cambiar clave\n3) Mensaje\n4) Salir\n")
        if opcion.isdigit():
            if opcion == "1":               #estado
                print("Inscripto")
            elif opcion == "2":             #cambiar clave
                while True:
                    nueva_clave = input("Ingrese una nueva clave de al menos 6 digitos: ")
                    if len(nueva_clave) < 6:
                        print("La clave no alcanza los 6 digitos")
                        continue            ##Si no llega a los 6 digitos saltea la confirmacion
                    confirmacion = input("Ingrese la misma clave para confirmar: ")
                    if nueva_clave == confirmacion:
                        print("Clave cambiada con exito.")
                        clave = nueva_clave #cambio de clave
                        break
                    else:
                        print("Las claves no coinciden.")
                nueva_clave = ""
            elif opcion == "3":             #mensaje
                print(frase)
            elif opcion == "4":             #salir
                print("¡Hasta luego!")
            else:
                print("Ingrese una opción válida.")
        else:
                print("Ingrese una opción válida.")