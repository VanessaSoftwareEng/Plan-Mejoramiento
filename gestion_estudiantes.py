estudiantes = {}  # Diccionario para guardar los estudiantes
flag = True  # Bandera principal para el ciclo del menú
flag1 = True  # Bandera usada en ciclos internos

while flag:
    print("\nMENÚ ESTUDIANTES")
    print("1. Registrar estudiante")
    print("2. Consultar estudiante")
    print("3. Actualizar notas")
    print("4. Eliminar estudiante")
    print("5. Ver todos los estudiantes")
    print("6. Salir")

    opcion = input("Seleccione una opción (1-6): ")

    # Opción 1: Registrar estudiante
    if opcion == '1':
        while flag1:
            try: # Validacion
                ID = int(input("Digite el ID del estudiante: "))
                break  # Salir del ciclo si no hay error
            except Exception as e: # Variable temporal para mostrar error en consola
                print("Error:", e)

        if ID in estudiantes:
            print("El estudiante ya existe")
            continue  # Vuelve al menú

        nombre = input("Digite el nombre del estudiante: ")

        while flag1:
            try:
                edad = int(input("Digite la edad del estudiante: "))
                if edad > 0:
                    break
                else:
                    print("La edad debe ser mayor que 0")
            except Exception as i: # Variable temporal para mostrar error en consola
                print("Error:", i)

        while flag1:
            try:
                numnotas = int(input("¿Cuántas notas desea ingresar? (mínimo 3): "))
                if numnotas >= 3:
                    notas = []  # Lista para guardar las notas
                    for i in range(numnotas):
                        while flag1:
                            try:
                                nota = float(input(f"Ingrese la nota #{i+1}: "))
                                notas.append(nota)  # Agrega la nota a la lista
                                break
                            except:
                                print("Ingrese una nota válida")
                    break  # Sale del ciclo si todo es correcto
                else:
                    print("Debe ingresar mínimo 3 notas.")
            except:
                print("Ingrese un número válido")

        estudiantes[ID] = {
            'nombre': nombre,
            'edad': edad,
            'notas': notas
        }

        print("Estudiante registrado correctamente.")
        print(f"Notas del estudiante registrado {notas}")

    # Opción 2: Consultar estudiante
    elif opcion == '2':
        try:
            ID = int(input("Ingrese el ID del estudiante: "))
            if ID in estudiantes:
                estudiante = estudiantes[ID]
                promedio = sum(estudiante['notas']) / len(estudiante['notas'])  # Calcula el promedio
                print(f"Nombre: {estudiante['nombre']}")
                print(f"Edad: {estudiante['edad']}")
                print(f"Notas: {estudiante['notas']}")
                print(f"Promedio: {promedio:.2f}")
            else:
                print("El estudiante no existe.")
        except:
            print("ID inválido.")

    # Opción 3: Actualizar notas
    elif opcion == '3':
        try:
            ID = int(input("Ingrese el ID del estudiante: "))
            if ID in estudiantes:
                nuevas_notas = []
                # Pide una nueva nota para cada una anterior
                for i in range(len(estudiantes[ID]['notas'])):
                    while flag1:
                        try: # Variable temporal para mostrar error en consola
                            nota = float(input(f"Ingrese la nueva nota #{i+1}: "))
                            nuevas_notas.append(nota)
                            break
                        except:
                            print("Ingrese una nota válida")
                estudiantes[ID]['notas'] = nuevas_notas
                print("Notas actualizadas correctamente.")
            else:
                print("No se encontró el estudiante.")
        except:
            print("ID inválido.")

    # Opción 4: Eliminar estudiante
    elif opcion == '4':
        try:
            ID = int(input("Ingrese el ID del estudiante a eliminar: "))
            if ID in estudiantes:
                del estudiantes[ID] 
                print("Estudiante eliminado correctamente.")
            else:
                print("No se encontró el estudiante.")
        except:
            print("ID inválido.")

    # Opción 5: Ver todos los estudiantes
    elif opcion == '5':
        if estudiantes:
            for ID, datos in estudiantes.items():
                promedio = sum(datos['notas']) / len(datos['notas'])
                print(f"ID: {ID} | Nombre: {datos['nombre']} | Edad: {datos['edad']} | Promedio: {promedio:.2f}")
        else:
            print("No hay estudiantes registrados.")

    # Opción 6: Salir
    elif opcion == '6':
        print("Saliendo del programa...")
        flag = False  # Rompe el ciclo principal

    # Si la opción no es válida
    else:
        print("Opción no válida. Intente nuevamente.")