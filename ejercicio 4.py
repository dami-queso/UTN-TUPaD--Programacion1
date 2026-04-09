#TP integrador
#Ana Clara Pennacchio
#DNI 41710268

#Ejercicio 4
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
bloqueo = False
contador = 0            #forcejeo
codigo_parcial = ""
nombre = ""
opcion = ""
boton = ""
print("Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo limitados.")
print("Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.")
while not nombre.isalpha():
    nombre = input("Ingrese su nombre: ")
while energia > 0 and tiempo > 0 and cerraduras_abiertas != 3 and bloqueo != True:
    if alarma and tiempo <=3:           #activa bloqueo
        bloqueo = True
        break
    print(f"Tiene {energia} energia, {cerraduras_abiertas} abiertas y {tiempo} tiempo.")
    opcion = input("1) Forzar cerradura\n2) Hackear panel\n3)Descansar\n")
    if opcion.isdigit():
        if opcion == "1":
            #Forzar cerradura (costo: -20 energía, -2 tiempo)
            energia -= 20
            tiempo -= 2
            contador += 1
            if contador >= 3:           #activacion alarma anti spam
                print("La cerradura se trabó. ¡Alarma activada!")
                alarma = True           
                contador = 0            #reinicio contador
            elif alarma == False:       #si no hay alarma
                if energia < 40:
                    boton = ""          #reinicio boton
                    while boton != "1" and boton != "2" and boton != "3":
                        boton = input("Riesgo de alarma, toque un botón (1, 2 o 3): ")
                    if boton == "3":    #Si elige el tercer boton
                        print("Alarma activada.")
                        alarma = True
                    else:               #Si elige cualquiera de los otros dos
                        print("La alarma no se activó.")
                        cerraduras_abiertas += 1
                else:                   #Abre 1 cerradura
                    cerraduras_abiertas += 1
        elif opcion == "2":
            #Hackear panel (costo: -10 energía, -3 tiempo)
            energia -= 10
            tiempo -= 3
            contador = 0                #reinicia contador
            for i in range (4):         #agrega 4 caracteres al codigo
                codigo_parcial += "X"
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas +=1 #mientras sea menor a 9, abre cerradura
        elif opcion == "3":
            #Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)
            tiempo -=1
            if alarma == False:         #suma energia
                energia += 15  
            else:                       #suma menos energia
                energia += 5
            if energia > 100:           #No permite que la energia sea mayor a 100
                energia = 100
        else:
            print("Ingrese una opción válida.")
    else:
        print("Ingrese una opción válida.")
if cerraduras_abiertas == 3:
    print(f"¡Felicidades, {nombre}! Abriste las tres puertas a tiempo")
elif energia <= 0 or tiempo <= 0 or bloqueo == True:
    print(f"¡Buena suerte la proxima, {nombre}")