#TP integrador
#Ana Clara Pennacchio
#DNI 41710268

#Ejercicio 3
nombre = ""
opcion = ""
dia = ""
#lunes = 4
l1 = ""
l2 = ""
l3 = ""
l4 = ""
#martes = 3
m1 = ""
m2 = ""
m3 = ""
turnosL = 0
turnosM = 0
while not nombre.isalpha():
    nombre = input("Ingrese su nombre:")
nombre = ""
while opcion != "5":                        #Mientras no se elija salir
    opcion = input("1) Reservar turno\n2) Cancelar turno\n3) Ver agenda del día\n4) Ver resumen general\n5) Cerrar sistema \n")
    if opcion.isdigit():                    #verifica entrada menu
        if opcion == "1":                   #Reserva turno
            while dia != "1" and dia != "2":#verifica entrada dia
                dia = input ("Ingrese el dia:\n1) Lunes\n2) Martes\n")
                if dia.isdigit():
                    if dia == "1" or dia == "2":
                        while not nombre.isalpha():
                            nombre = input("Ingrese su nombre:")
                        if dia == "1":      #verifica turnos dispoibles el lunes (y que no tenga turno de antes)
                            if nombre != l1 and nombre != l2 and nombre != l3 and nombre != l4:
                                if  l1 == "":
                                    l1 = nombre
                                elif l2 == "":
                                    l2 = nombre    
                                elif l3 == "":
                                    l3 = nombre 
                                elif l4 == "":
                                    l4 = nombre 
                                else:
                                    print ("No hay turnos disponibles.")
                            else:
                                print ("Ya tiene un turno.")
                        elif dia == "2":    #verifica turnos dispoibles el martes (y que no tenga turno de antes)
                            if nombre != m1 and nombre != m2 and nombre != m3:
                                if  m1 == "":
                                    m1 = nombre
                                elif m2 == "":
                                    m2 = nombre    
                                elif m3 == "":
                                    m3 = nombre 
                                else:
                                    print ("No hay turnos disponibles.")
                            else:
                                print ("Ya tiene un turno.")
                        nombre = ""         #reinicia nombre
                    else:
                        print("Ingrese una opción válida.")
                else:
                    print("Ingrese una opción válida.")
            dia = ""                        #reinicia dia
        elif opcion == "2":                 #cancela turno
            while dia != "1" and dia != "2":
                dia = input ("Ingrese el dia:\n1) Lunes\n2) Martes\n")
                if dia.isdigit():
                    if dia == "1" or dia == "2":
                        while not nombre.isalpha():
                            nombre = input("Ingrese su nombre:")
                        if dia == "1":
                            if nombre == l1:
                                l1 = ""
                            elif nombre == l2:
                                l2 = ""
                            elif nombre == l3:
                                l3 = ""
                            elif nombre == l4:
                                l4 = ""
                            else:
                                print("No hay coincidencias.") #si no se encuentra el nombre en ningun turno
                        elif dia == "2":
                            if nombre == m1:
                                m1 = ""
                            elif nombre == m2:
                                m2 = ""
                            elif nombre == m3:
                                m3 = ""
                            else:
                                print("No hay coincidencias.")  #si no se encuentra el nombre en ningun turno
                        nombre = ""
                    else:
                        print("Ingrese una opción válida.")
                else:
                    print("Ingrese una opción válida.")
            dia = ""
        elif opcion == "3":                 #ver agenda
            while dia != "1" and dia != "2":
                dia = input ("Ingrese el dia:\n1) Lunes\n2) Martes\n")
                if dia.isdigit():
                    if dia == "1":
                        print("Turnos del lunes:\n")
                        print ("Turno 1: libre" )if l1 == "" else print(f"Turno 1: {l1}")
                        print ("Turno 2: libre" )if l2 == "" else print(f"Turno 2: {l2}")
                        print ("Turno 3: libre" )if l3 == "" else print(f"Turno 3: {l3}")
                        print ("Turno 4: libre" )if l4 == "" else print(f"Turno 4: {l4}")
                    elif dia == "2":
                        print("Turnos del martes:\n")
                        print ("Turno 1: libre" )if m1 == "" else print(f"Turno 1: {m1}")
                        print ("Turno 2: libre" )if m2 == "" else print(f"Turno 2: {m2}")
                        print ("Turno 3: libre" )if m3 == "" else print(f"Turno 3: {m3}")
                    else:
                        print("Ingrese una opción válida.")
                else:
                    print("Ingrese una opción válida.")
            dia = ""
        elif opcion == "4":                  #ver resumen general
            turnosL = 0
            turnosM = 0
            print("Turnos del lunes:\n")
            if l1 == "":
                print ("Turno 1: libre" )
                turnosL += 1
            else:
                print("Turno 1: ocupado")
            if l2 == "":
                print ("Turno 2: libre" )
                turnosL += 1
            else:
                print("Turno 2: ocupado")            
            if l3 == "":
                print ("Turno 3: libre" )
                turnosL += 1
            else:
                print("Turno 3: ocupado")            
            if l4 == "":
                print ("Turno 4: libre" )
                turnosL += 1
            else:
                print("Turno 4: ocupado") 
            print("Turnos del martes:\n")
            if m1 == "":
                print ("Turno 1: libre" )
                turnosM += 1
            else:
                print("Turno 1: ocupado")
            if m2 == "":
                print ("Turno 2: libre" )
                turnosM += 1
            else:
                print("Turno 2: ocupado")            
            if m3 == "":
                print ("Turno 3: libre" )
                turnosM += 1
            else:
                print("Turno 3: ocupado")  
            if turnosL > turnosM:
                print("El lunes hay más turnos disponibles.")
            elif turnosM > turnosL:
                print("El martes hay más turnos disponibles.")
            else:
                print("Ambos días tienen la misma cantidad de turnos disponibles.")
        elif opcion == "5":
            print("¡Hasta luego!")
        else:
            print("Ingrese una opción válida.")
    else:
        print("Ingrese una opción válida.")
