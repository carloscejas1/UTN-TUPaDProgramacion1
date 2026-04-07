# Actividad 1

name = input("Nombre del cliente: ")

while not name.isalpha():
    print("El nombre no puede contener Números, intentalo de nuevo: ")
    name = input("Nombre del cliente: ")

products = input("Ingrese la cantidad de productos a comprar: ")

while not products.isdigit() or int(products) <= 0:
    print("Número no valido, intentalo de nuevo ")
    products = input("Ingrese la cantidad de prductos a comprar: ")

products = int(products)

totalWithDiscount = 0
totalWithoutDiscount = 0

for i in range(1, products + 1):
    productPrice = input(f"Ingrese el precio del Producto {i}: ")

    while not productPrice.isdigit():
        productPrice = input("Ingrese un numero valido: ")

    productPrice = float(productPrice)
    totalWithoutDiscount += productPrice

    discount = input(f"¿El Producto {i} tiene descuento? s/n: ").lower()

    while discount != "s" and discount != "n":
        discount = input("Por favor ingrese 'S'(descuento si) o 'N'(Descuento no): ")

    if discount == "s":
        productPrice = productPrice - (productPrice * 0.10)

    totalWithDiscount += productPrice

saving = totalWithoutDiscount - totalWithDiscount
average = totalWithDiscount / products

print(f"Cliente: {name}")
print(f"Cantidad de productos: {products}")

print(f"Total sin descuentos: {totalWithoutDiscount}")
print(f"Total con descuentos: {totalWithDiscount}")
print(f"Ahorro: {saving}")
print(f"Promedio por producto: {average:.2f}")

# Actividad 2

userCorrect = "alumno"
passwordCorrect = "python123"

tried = 1
acces = False

while tried <= 3:
    user = input(f"Intento{tried}/3 - Usuario: ")
    password = input("Clave: ")
    if user == userCorrect and password == passwordCorrect:
        print("Acceso concedido")
        acces = True
        break
    else:
        print("Error: Credenciales invalidas")
        tried += 1

if not acces:
    print("Cuenta bloqueada")

while acces:
    option = input("1) Estado  2) Cambiar Clave  3) Mensaje  4) Salir | Elige una opción: ")

    if not option.isdigit():
        print("Error: Ingrese un número válido.")
        continue

    option = int(option)

    if option < 1 or option > 4:
        print("Error: Opción fuera de rango.")
        continue

    if option == 1:
        print("Estado: Inscripto.")
    elif option == 2:
        newPassword = input("Ingrese nueva clave: ")
        newPasswordConfirmed = input("Confirmar clave: ")
        if newPassword != newPasswordConfirmed:
            print("Error: Las claves no coinciden.")
        else:
            passwordCorrect = newPassword
            print("Clave cambiada con exito.")
    elif option == 3:
        print("Tu puedes lograrlo, creelo, llamalo, eres especial.")
    elif option == 4:
        print("Saliendo del Sistema")
        break

# Actividad 3

operador = input("Ingrese su nombre: ")

while not operador.isalpha():
    print("El nombre del operador no puede contener numeros. Intentalo de nuevo")
    operador = input("Ingrese su nombre: ")

menu = True

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while menu:
    option2 = input("1) Reservar turno. 2) Cancelar turno. 3) Ver agenda del dia. 4) Ver resumen general. 5) Cerrar sistema. ")
    
    if not option2.isdigit():
        print("Error: Ingrese un número válido.")
        continue

    option2 = int(option2)

    if option2 < 1 or option2 > 5:
        print("Error: Opción fuera de rango.")
        continue

    if option2 == 1:
        day = input("Elige dia: 1) Lunes. 2) Martes ")
        
        if not day.isdigit():
            print("Error: Ingrese un numero valido: ")
            continue

        day = int(day)

        if day != 1 and day != 2:
            print("Error: Indique 1 para lunes o 2 para martes: ")
            continue

        paciente = input("Ingrese nombre del paciente: ")

        while not paciente.isalpha():
                paciente = input("El nombre del paciente no puede contener numeros, intentalo de nuevo: ")

        if day == 1:
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: El paciente ya tiene turno asignado.")
                continue

            if lunes1 == "":
                lunes1 = paciente
            elif lunes2 == "":
                lunes2 = paciente
            elif lunes3 == "":
                lunes3 = paciente
            elif lunes4 == "":
                lunes4 = paciente
            else:
                print("No hay turnos disponibles para el lunes.")
                continue

            print("Turno reservado correctamente.")

        if day == 2:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("El paciente ya tiene turno asignado")
                continue

            if martes1 == "":
                martes1 = paciente
            elif martes2 == "":
                martes2 = paciente
            elif martes3 == "":
                martes3 = paciente
            else:
                print("No hay turnos disponibles para el martes.")
                continue

            print("Turno reservado con exito.")

    if option2 == 2:
        day = input("Elige dia: 1) Lunes. 2) Martes ")

        if not day.isdigit():
            print("Error: Ingrese un numero valido.")
            continue

        day = int(day)

        if day != 1 and day != 2:
            print("Error: Indique 1 para lunes o 2 para martes.")
            continue
        
        paciente = input("Ingrese nombre del paciente a cancelar: ")

        while not paciente.isalpha():
            paciente = input("El nombre no puede contener numeros, intentalo de nuevo: ")

        deleted = False

        if day == 1:
            if lunes1 == paciente:
                lunes1 = ""
                deleted = True
            elif lunes2 == paciente:
                lunes2 = ""
                deleted = True
            elif lunes3 == paciente:
                lunes3 = ""
                deleted = True
            elif lunes4 == paciente:
                lunes4 = ""
                deleted = True

        elif day == 2:
            if martes1 == paciente:
                martes1 = ""
                deleted = True
            elif martes2 == paciente:
                martes2 = ""
                deleted = True
            elif martes3 == paciente:
                martes3 = ""
                deleted = True

        if deleted:
            print("Turno cancelado correctamente.")
        else:
            print("No se encontró un turno con ese nombre.")

    if option2 == 3:
        day = input("Elige dia: 1) Lunes. 2) Martes ")

        if not day.isdigit():
            print("Error: Ingrese un numero valido.")
            continue

        day = int(day)

        if day != 1 and day != 2:
            print("Error: Indique 1 para lunes o 2 para martes.")
            continue

        if day == 1:
            print("Agenda del Lunes:")
        
            if lunes1 == "":
                print("Turno 1: libre")
            else:
                print("Turno 1:", lunes1)

            if lunes2 == "":
                print("Turno 2: libre")
            else:
                print("Turno 2:", lunes2)

            if lunes3 == "":
                print("Turno 3: libre")
            else:
                print("Turno 3:", lunes3)

            if lunes4 == "":
                print("Turno 4: libre")
            else:
                print("Turno 4:", lunes4)

        elif day == 2:
            print("Agenda del Martes:")
        
            if martes1 == "":
                print("Turno 1: libre")
            else:
                print("Turno 1:", martes1)

            if martes2 == "":
                print("Turno 2: libre")
            else:
                print("Turno 2:", martes2)

            if martes3 == "":
                print("Turno 3: libre")
            else:
                print("Turno 3:", martes3)
    
    if option2 == 4:

        ocupadosLunes = 0
        ocupadosMartes = 0

        if lunes1 != "":
            ocupadosLunes += 1
        if lunes2 != "":
            ocupadosLunes += 1
        if lunes3 != "":
            ocupadosLunes += 1
        if lunes4 != "":
            ocupadosLunes += 1

        if martes1 != "":
            ocupadosMartes += 1
        if martes2 != "":
            ocupadosMartes += 1
        if martes3 != "":
            ocupadosMartes += 1

        print("Turnos ocupados:")
        print(f"Lunes: {ocupadosLunes}")
        print(f"Martes: {ocupadosMartes}")

        if ocupadosLunes > ocupadosMartes:
            print("El lunes tiene más turnos ocupados.")
        elif ocupadosMartes > ocupadosLunes:
            print("El martes tiene más turnos ocupados.")
        else:
            print("Ambos días tienen la misma cantidad de turnos.")

    if option2 == 5:
        print("Sistema cerrado.")
        menu = False

# Actividad 4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

agente = input("Ingrese el nombre del agente: ")

while not agente.isalpha():
    agente = input("El nombre del agente no puede contener numeros, intentalo de nuevo: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    print("\n--- ESTADO ---")
    print("Energia:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", alarma)

    opcion = input("1) Forzar 2) Hackear 3) Descansar: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Error. Ingrese opcion valida: ")

    if opcion == "1":
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # regla anti-spam
        if racha_forzar == 3:
            alarma = True
            print("¡Activaste la alarma por forzar demasiado!")
        else:
            if energia < 40:
                print("¡Riesgo de alarma!")
                num = input("Ingrese numero 1-3: ")

                while not num.isdigit() or int(num) < 1 or int(num) > 3:
                    num = input("Numero invalido: ")

                if num == "3":
                    alarma = True

            if not alarma:
                cerraduras_abiertas += 1
                print("Abriste una cerradura")

    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        for i in range(4):
            print("Hackeando paso", i+1)
            codigo_parcial += "A"
            print("Codigo parcial:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("¡Hackeo exitoso! Se abrió una cerradura.")

    elif opcion == "3":
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("La alarma te afecta, pierdes energía extra")

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma. PERDISTE")
        break

    if cerraduras_abiertas == 3:
        print("¡VICTORIA!")
        break
    elif energia <= 0 or tiempo <= 0:
        print("DERROTA")
        break

# Actividad 5

print("--- BIENVENIDO A LA ARENA ---")
gladiador = input("Nombre del Gladiador: ")

while not gladiador.isalpha():
    gladiador = input("Error: Solo se permiten letras. ")

vidaGladiador = 100
vidaEnemigo = 100
pocionesDeVida = 3
danoBase = 15
danoBaseEnemigo = 12
turnoGladiador = True

print("=== INICIO DEL COMBATE ===")

while vidaGladiador > 0 and vidaEnemigo > 0:
    print(f"{gladiador} (HP:{vidaGladiador}) vs Enemigo (HP:{vidaEnemigo}) | Pociones: {pocionesDeVida}")
    while turnoGladiador:
        accion = input("Elige una opción: " \
        "1. Ataque pesado " \
        "2. Rafaga veloz " \
        "3. Curar ")

        while not accion.isdigit() or int(accion) < 1 or int(accion) > 3:
            accion = input("Error: Ingrese un número válido. ")
        
        if int(accion) == 1:
            print("Opción: 1")
            if vidaEnemigo < 20:
                dano = danoBase * 1.5
                print("Golpe Crítico")
            else:
                dano = danoBase
            
            vidaEnemigo -= dano
            print(f"¡Atacaste al enemigo por {dano} puntos de daño!")

        elif int(accion) == 2:
            print("Opción: 2")
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vidaEnemigo -= 5
                print("> Golpe conectado por 5 de daño")

        elif int(accion) == 3:
            if pocionesDeVida > 0:
                print("Opción: 3")
                vidaGladiador += 30
                pocionesDeVida -= 1
                print(">> ¡Te curaste! Puntos de vida actualizados.")
            else:
                print("¡No quedan pociones!")
                turnoGladiador = False
        
        turnoGladiador = False

    if vidaEnemigo <= 0:
        break

    vidaGladiador -= danoBaseEnemigo
    print(f">> ¡El enemigo te atacó por {danoBaseEnemigo} puntos!")

    if vidaGladiador > 0 and vidaEnemigo > 0:
            print("=== NUEVO TURNO ===")

    turnoGladiador = True

if vidaGladiador > 0:
    print(f"¡VICTORIA! {gladiador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")