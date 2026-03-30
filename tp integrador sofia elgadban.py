#EJERCICIO 1 

nombre = input("Ingrese su nombre: ")
while not nombre.isalpha():
    nombre = input("Ingrese un nombre válido: ")

productos = input("Ingrese la cantidad de productos: ")
while not productos.isdigit() or int(productos) == 0:
    productos = input("Ingrese una cantidad válida: ")
productos = int(productos)

total_sin = 0
total_con = 0

for i in range(productos):
    print("Producto", i + 1)

    precio = input("Ingrese el precio: ")
    while not precio.isdigit():
        precio = input("Ingrese un precio válido: ")
    precio = int(precio)

    total_sin += precio

    descuento = input("¿Tiene descuento? (S/N): ")

    while descuento.lower() != "s" and descuento.lower() != "n":
        descuento = input("Ingrese S o N: ")

    if descuento.lower() == "s":
        precio_con_desc = precio * 0.9
    else:
        precio_con_desc = precio

    total_con += precio_con_desc

ahorro = total_sin - total_con
promedio = total_con / productos

print("Total sin descuentos:", total_sin)
print("Total con descuentos:", total_con)
print("Ahorro:", ahorro)
print(f"Promedio por producto: {promedio:.2f}") 

#EJERCICIO 2

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0

while intentos < 3:
    print("Intento", intentos + 1, "/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido")

        salir = False
        while salir == False:
            print("\n1) Estado")
            print("2) Cambiar clave")
            print("3) Mensaje")
            print("4) Salir")

            opcion = input("Opción: ")

            if opcion.isdigit():
                opcion = int(opcion)

                if opcion >= 1 and opcion <= 4:

                    if opcion == 1:
                        print("Inscripto")

                    elif opcion == 2:
                        nueva = input("Nueva clave: ")
                        confirmar = input("Confirmar clave: ")

                        if len(nueva) < 6:
                            print("Error: mínimo 6 caracteres.")
                        elif nueva != confirmar:
                            print("Error: no coinciden.")
                        else:
                            clave_correcta = nueva
                            print("Clave cambiada")

                    elif opcion == 3:
                        print("Seguí metiéndole!")

                    elif opcion == 4:
                        print("Salir")
                        salir = True

                else:
                    print("Error: opción fuera de rango")
            else:
                print("Error: ingrese un número válido")

        break

    else:
        print("Error: credenciales inválidas")
        intentos += 1

if intentos == 3:
    print("Cuenta bloqueada")


#EJERCICIO 3 

# turnos lunes (4)
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

# turnos martes (3)
martes1 = ""
martes2 = ""
martes3 = ""

# operador
operador = input("Nombre del operador: ")

while not operador.isalpha():
    operador = input("Solo letras. Reingrese: ")

salir = False

while salir == False:
    print("\n1) Reservar")
    print("2) Cancelar")
    print("3) Ver agenda del dia")
    print("4) Resumen")
    print("5) Salir")

    op = input("Opcion: ")

    if op.isdigit():
        op = int(op)

        if op >= 1 and op <= 5:

            # RESERVAR
            if op == 1:
                dia = input("Dia (1-Lunes, 2-Martes): ")

                if dia == "1":
                    nombre = input("Nombre paciente: ")

                    if nombre.isalpha():
                        if nombre != lunes1 and nombre != lunes2 and nombre != lunes3 and nombre != lunes4:

                            if lunes1 == "":
                                lunes1 = nombre
                            elif lunes2 == "":
                                lunes2 = nombre
                            elif lunes3 == "":
                                lunes3 = nombre
                            elif lunes4 == "":
                                lunes4 = nombre
                            else:
                                print("No hay turnos disponibles")
                        else:
                            print("Ya existe ese nombre")
                    else:
                        print("Solo letras")

                elif dia == "2":
                    nombre = input("Nombre paciente: ")

                    if nombre.isalpha():
                        if nombre != martes1 and nombre != martes2 and nombre != martes3:

                            if martes1 == "":
                                martes1 = nombre
                            elif martes2 == "":
                                martes2 = nombre
                            elif martes3 == "":
                                martes3 = nombre
                            else:
                                print("No hay turnos disponibles")
                        else:
                            print("Ya existe ese nombre")
                    else:
                        print("Solo letras")

            # CANCELAR
            elif op == 2:
                dia = input("Dia (1-Lunes, 2-Martes): ")
                nombre = input("Nombre paciente: ")

                if dia == "1":
                    if nombre == lunes1:
                        lunes1 = ""
                    elif nombre == lunes2:
                        lunes2 = ""
                    elif nombre == lunes3:
                        lunes3 = ""
                    elif nombre == lunes4:
                        lunes4 = ""
                    else:
                        print("No encontrado")

                elif dia == "2":
                    if nombre == martes1:
                        martes1 = ""
                    elif nombre == martes2:
                        martes2 = ""
                    elif nombre == martes3:
                        martes3 = ""
                    else:
                        print("No encontrado")

            # VER AGENDA
            elif op == 3:
                dia = input("Dia (1-Lunes, 2-Martes): ")

                if dia == "1":
                    print("Lunes:")
                    print("1:", lunes1 if lunes1 != "" else "(libre)")
                    print("2:", lunes2 if lunes2 != "" else "(libre)")
                    print("3:", lunes3 if lunes3 != "" else "(libre)")
                    print("4:", lunes4 if lunes4 != "" else "(libre)")

                elif dia == "2":
                    print("Martes:")
                    print("1:", martes1 if martes1 != "" else "(libre)")
                    print("2:", martes2 if martes2 != "" else "(libre)")
                    print("3:", martes3 if martes3 != "" else "(libre)")

            # RESUMEN
            elif op == 4:
                ocupados_lunes = 0
                ocupados_martes = 0

                if lunes1 != "": ocupados_lunes += 1
                if lunes2 != "": ocupados_lunes += 1
                if lunes3 != "": ocupados_lunes += 1
                if lunes4 != "": ocupados_lunes += 1

                if martes1 != "": ocupados_martes += 1
                if martes2 != "": ocupados_martes += 1
                if martes3 != "": ocupados_martes += 1

                print("Lunes ocupados:", ocupados_lunes, "libres:", 4 - ocupados_lunes)
                print("Martes ocupados:", ocupados_martes, "libres:", 3 - ocupados_martes)

                if ocupados_lunes > ocupados_martes:
                    print("Mas turnos: Lunes")
                elif ocupados_martes > ocupados_lunes:
                    print("Mas turnos: Martes")
                else:
                    print("Empate")

            # SALIR
            elif op == 5:
                salir = True

        else:
            print("Opcion fuera de rango")
    else:
        print("Ingrese un numero")


#EJERCICIO 4 

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

# nombre
nombre = input("Nombre del agente: ")

while not nombre.isalpha():
    nombre = input("Solo letras. Reingrese: ")

# juego
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    print("\nEnergia:", energia, "| Tiempo:", tiempo, "| Cerraduras:", cerraduras_abiertas, "| Alarma:", alarma)

    print("1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    op = input("Opcion: ")

    while not op.isdigit():
        op = input("Ingrese un numero: ")

    op = int(op)

    if op == 1:
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # regla anti-spam
        if racha_forzar == 3:
            alarma = True
            print("La cerradura se trabo! Alarma activada")
        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma (1-3): ")

                while not riesgo.isdigit():
                    riesgo = input("Ingrese numero 1-3: ")

                riesgo = int(riesgo)

                if riesgo == 3:
                    alarma = True
                    print("Se activo la alarma!")

            if not alarma:
                cerraduras_abiertas += 1
                print("Abriste una cerradura")

    elif op == 2:
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        for i in range(4):
            print("Hackeando...")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrio una cerradura por hackeo")

    elif op == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma == True:
            energia -= 10

    else:
        print("Opcion invalida")

    # bloqueo por alarma
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma")
        break

# resultados
if cerraduras_abiertas == 3:
    print("GANASTE")

elif energia <= 0 or tiempo <= 0:
    print("PERDISTE")

elif alarma == True and tiempo <= 3:
    print("PERDISTE por bloqueo")


#EJERCICIO 5 

    print("--- BIENVENIDO A LA ARENA ---")

# nombre
nombre = input("Nombre del Gladiador: ")

while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# stats
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_jugador = 15
danio_enemigo = 12
turno_jugador = True

print("\n=== INICIO DEL COMBATE ===")

# combate
while vida_jugador > 0 and vida_enemigo > 0:

    print("\n=== NUEVO TURNO ===")
    print(nombre, "(HP:", vida_jugador, ") vs Enemigo (HP:", vida_enemigo, ") | Pociones:", pociones)

    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")

    op = input("Opcion: ")

    while not op.isdigit():
        print("Error: Ingrese un numero valido.")
        op = input("Opcion: ")

    op = int(op)

    if op < 1 or op > 3:
        print("Error: opcion invalida")
        continue

    # ATAQUE PESADO
    if op == 1:
        if vida_enemigo < 20:
            danio = danio_jugador * 1.5
        else:
            danio = danio_jugador

        vida_enemigo -= int(danio)
        print("Atacaste por", int(danio), "de daño")

    # RAFAGA
    elif op == 2:
        print(">> Inicias una rafaga!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    # CURAR
    elif op == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 de vida")
        else:
            print("No quedan pociones!")

    # turno enemigo (SIEMPRE ataca)
    if vida_enemigo > 0:
        vida_jugador -= danio_enemigo
        print("El enemigo te ataco por 12 de daño")

# resultado final
print("\n=== FIN DEL JUEGO ===")

if vida_jugador > 0:
    print("VICTORIA!", nombre, "gano la batalla")
else:
    print("DERROTA. Has caido en combate")

    