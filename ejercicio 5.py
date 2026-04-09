#TP integrador
#Ana Clara Pennacchio
#DNI 41710268

#Ejercicio 5
nombre = "" 
turno_g = True                          #turno gladiador
hp_g = 100                              #vida gladiador
hp_e = 100                              #vida enemigo
pociones = 3                            #pociones de vida
daño_base_g = 15                        #ataque pesado
daño_base_e = 12                        #daño base enemigo
opcion = ""
multiplicador = 1
while not nombre.isalpha():         
    nombre = input("Ingrese el nombre de su personaje: ")
    if not nombre.isalpha():
        print("Error: Solo se permiten letras")

while hp_g > 0 and hp_e >0:
    if turno_g:                         #turno jugador
        print(f"Vida de {nombre}: {hp_g} | Vida del enemigo: {hp_e} | Pociones de vida: {pociones}")      #Menu jugador
        while not opcion.isdigit() or opcion not in ("1", "2", "3"):
            opcion = input(f"1) Ataque pesado\n2) Rafaga Veloz\n3) Curar\n")
            if opcion == "1":           #ataque pesado
                if hp_e < 20:           #Multiplicador de daño (golpe critico)
                    multiplicador = 1.5
                hp_e -= (daño_base_g * multiplicador)
                print(f"Atacaste al enemigo por {daño_base_g * multiplicador} puntos de daño.")
                multiplicador = 1       #Reinicio de multiplicador
                turno_g = False
            elif opcion == "2":         #rafaga veloz
                for i in range (3):
                    hp_e -= 5
                    print(f"> Golpe conectado por 5 de daño")
                turno_g = False
            elif opcion == "3":         #curar
                if pociones > 0:        #Si hay pociones
                    hp_g += 30
                    pociones -= 1
                    print("¡Te curaste 30 puntos de vida!")
                else:                   #Si no hay pociones
                    print("¡No quedan pociones!")
                turno_g = False
            else:
                print("Ingrese una opción válida.")
        opcion = ""
        
    else:
        hp_g -= 12
        print ("¡El enemigo te atacó por 12 puntos de daño!")
        turno_g = True
if hp_g > 0:
    print (f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")