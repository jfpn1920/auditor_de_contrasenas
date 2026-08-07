ids = []
servicios = []
usuarios = []
contrasenas = []
longitudes = []
niveles = []
estados = []
fechas = []
observaciones = []
#-------------------------------------------#
#--|menu_principal_auditor_de_contraseñas|--#
#-------------------------------------------#
while True:
    print("menu principal auditor de contraseñas")
    print("1) registrar contraseña")
    print("2) editar contraseña")
    print("3) eliminar contraseña")
    print("4) buscar contraseña")
    print("5) lista de datos")
    print("6) salir")
    opcion = input("seleccione una opción: ")
    #--------------------------#
    #--|registrar_contrasena|--#
    #--------------------------#
    if opcion == "1":
        if len(ids) == 0:
            id_contrasena = 1
        else:
            id_contrasena = ids[-1] + 1
        servicio = input("servicio: ")
        usuario = input("usuario: ")
        contrasena = input("contraseña: ")
        fecha = input("fecha de auditoría: ")
        observacion = input("observación: ")
        longitud = len(contrasena)
        tiene_mayuscula = False
        tiene_minuscula = False
        tiene_numero = False
        tiene_especial = False
        caracteres_especiales = "!@#$%^&*()-_=+[]{};:,.?/"
        for caracter in contrasena:
            if caracter.isupper():
                tiene_mayuscula = True
            if caracter.islower():
                tiene_minuscula = True
            if caracter.isdigit():
                tiene_numero = True
            if caracter in caracteres_especiales:
                tiene_especial = True
        criterios = 0
        if longitud >= 8:
            criterios += 1
        if tiene_mayuscula:
            criterios += 1
        if tiene_minuscula:
            criterios += 1
        if tiene_numero:
            criterios += 1
        if tiene_especial:
            criterios += 1
        if criterios <= 2:
            nivel = "débil"
            estado = "requiere revisión"
        elif criterios == 3 or criterios == 4:
            nivel = "media"
            estado = "pendiente"
        else:
            nivel = "fuerte"
            estado = "aprobada"
        ids.append(id_contrasena)
        servicios.append(servicio)
        usuarios.append(usuario)
        contrasenas.append(contrasena)
        longitudes.append(longitud)
        niveles.append(nivel)
        estados.append(estado)
        fechas.append(fecha)
        observaciones.append(observacion)
        print("contraseña registrada correctamente.")
        print("id:", id_contrasena)
        print("longitud:", longitud)
        print("nivel de seguridad:", nivel)
        print("estado:", estado)
    #-----------------------#
    #--|editar_contrasena|--#
    #-----------------------#
    elif opcion == "2":
        if len(ids) == 0:
            print("no existen contraseñas registradas.")
        else:
            print("editar contraseña")
            for i in range(len(ids)):
                print(
                    f"{ids[i]} | {servicios[i]} | "
                    f"{usuarios[i]} | {longitudes[i]} caracteres | "
                    f"{niveles[i]} | {estados[i]}"
                )
            id_buscar = int(
                input("ingrese la id de la contraseña: ")
            )
            if id_buscar in ids:
                posicion = ids.index(id_buscar)
                print("datos actuales")
                print("id:", ids[posicion])
                print("servicio:", servicios[posicion])
                print("usuario:", usuarios[posicion])
                print("contraseña: ********")
                print("longitud:", longitudes[posicion])
                print("nivel:", niveles[posicion])
                print("estado:", estados[posicion])
                servicios[posicion] = input("nuevo servicio: ")
                usuarios[posicion] = input("nuevo usuario: ")
                contrasenas[posicion] = input("nueva contraseña: ")
                fechas[posicion] = input(
                    "nueva fecha de auditoría: "
                )
                observaciones[posicion] = input(
                    "nueva observación: "
                )
                longitud = len(contrasenas[posicion])
                tiene_mayuscula = False
                tiene_minuscula = False
                tiene_numero = False
                tiene_especial = False
                caracteres_especiales = "!@#$%^&*()-_=+[]{};:,.?/"
                for caracter in contrasenas[posicion]:
                    if caracter.isupper():
                        tiene_mayuscula = True
                    if caracter.islower():
                        tiene_minuscula = True
                    if caracter.isdigit():
                        tiene_numero = True
                    if caracter in caracteres_especiales:
                        tiene_especial = True
                criterios = 0
                if longitud >= 8:
                    criterios += 1
                if tiene_mayuscula:
                    criterios += 1
                if tiene_minuscula:
                    criterios += 1
                if tiene_numero:
                    criterios += 1
                if tiene_especial:
                    criterios += 1
                if criterios <= 2:
                    niveles[posicion] = "débil"
                    estados[posicion] = "requiere revisión"
                elif criterios == 3 or criterios == 4:
                    niveles[posicion] = "media"
                    estados[posicion] = "pendiente"
                else:
                    niveles[posicion] = "fuerte"
                    estados[posicion] = "aprobada"
                longitudes[posicion] = longitud
                print("contraseña actualizada correctamente.")
                print("nuevo nivel:", niveles[posicion])
                print("nuevo estado:", estados[posicion])
            else:
                print("id no encontrada.")
    #-------------------------#
    #--|eliminar_contrasena|--#
    #-------------------------#
    elif opcion == "3":
        if len(ids) == 0:
            print("no existen contraseñas registradas.")
        else:
            print("eliminar contraseña")
            for i in range(len(ids)):
                print(
                    f"{ids[i]} | {servicios[i]} | "
                    f"{usuarios[i]} | {niveles[i]}"
                )
            id_buscar = int(
                input("ingrese la id de la contraseña: ")
            )
            if id_buscar in ids:
                posicion = ids.index(id_buscar)
                print("id:", ids[posicion])
                print("servicio:", servicios[posicion])
                print("usuario:", usuarios[posicion])
                print("nivel:", niveles[posicion])
                confirmacion = input(
                    "¿desea eliminar este registro? (s/n): "
                )
                if confirmacion.upper() == "S":
                    ids.pop(posicion)
                    servicios.pop(posicion)
                    usuarios.pop(posicion)
                    contrasenas.pop(posicion)
                    longitudes.pop(posicion)
                    niveles.pop(posicion)
                    estados.pop(posicion)
                    fechas.pop(posicion)
                    observaciones.pop(posicion)
                    print("registro eliminado correctamente.")
                else:
                    print("el registro no fue eliminado.")
            else:
                print("id no encontrada.")
    #-----------------------#
    #--|buscar_contrasena|--#
    #-----------------------#
    elif opcion == "4":
        if len(ids) == 0:
            print("no existen contraseñas registradas.")
        else:
            print("buscar contraseña")
            id_buscar = int(
                input("ingrese la id de la contraseña: ")
            )
            if id_buscar in ids:
                posicion = ids.index(id_buscar)
                print("id:", ids[posicion])
                print("servicio:", servicios[posicion])
                print("usuario:", usuarios[posicion])
                print("contraseña: ********")
                print("longitud:", longitudes[posicion])
                print("nivel de seguridad:", niveles[posicion])
                print("estado:", estados[posicion])
                print("fecha de auditoría:", fechas[posicion])
                print("observación:", observaciones[posicion])
            else:
                print("id no encontrada.")
    #--------------------#
    #--|lista_de_datos|--#
    #--------------------#
    elif opcion == "5":
        if len(ids) == 0:
            print("no existen contraseñas registradas.")
        else:
            fuertes = 0
            medias = 0
            debiles = 0
            aprobadas = 0
            pendientes = 0
            requieren_revision = 0
            print("lista de datos")
            for i in range(len(ids)):
                print(
                    f"{ids[i]} | {servicios[i]} | "
                    f"{usuarios[i]} | "
                    f"{longitudes[i]} caracteres | "
                    f"{niveles[i]} | {estados[i]}"
                )
                if niveles[i].lower() == "fuerte":
                    fuertes += 1
                elif niveles[i].lower() == "media":
                    medias += 1
                elif niveles[i].lower() == "débil":
                    debiles += 1
                if estados[i].lower() == "aprobada":
                    aprobadas += 1
                elif estados[i].lower() == "pendiente":
                    pendientes += 1
                elif estados[i].lower() == "requiere revisión":
                    requieren_revision += 1
            print("estadísticas auditor de contraseñas")
            print("cantidad de registros:", len(ids))
            print("contraseñas fuertes:", fuertes)
            print("contraseñas medias:", medias)
            print("contraseñas débiles:", debiles)
            print("aprobadas:", aprobadas)
            print("pendientes:", pendientes)
            print("requieren revisión:", requieren_revision)
            #-----------------------------#
            #--|auditoria_de_contrasena|--#
            #-----------------------------#
            print("auditoría de contraseña")
            id_auditoria = int(
                input("ingrese la id de la contraseña: ")
            )
            if id_auditoria in ids:
                posicion = ids.index(id_auditoria)
                contrasena = contrasenas[posicion]
                tiene_mayuscula = False
                tiene_minuscula = False
                tiene_numero = False
                tiene_especial = False
                caracteres_especiales = "!@#$%^&*()-_=+[]{};:,.?/"
                for caracter in contrasena:
                    if caracter.isupper():
                        tiene_mayuscula = True
                    if caracter.islower():
                        tiene_minuscula = True
                    if caracter.isdigit():
                        tiene_numero = True
                    if caracter in caracteres_especiales:
                        tiene_especial = True
                criterios = 0
                print("resultado de auditoría")
                if len(contrasena) >= 8:
                    print("✓ longitud suficiente")
                    criterios += 1
                else:
                    print("✗ longitud insuficiente")
                if tiene_mayuscula:
                    print("✓ contiene mayúsculas")
                    criterios += 1
                else:
                    print("✗ no contiene mayúsculas")
                if tiene_minuscula:
                    print("✓ contiene minúsculas")
                    criterios += 1
                else:
                    print("✗ no contiene minúsculas")
                if tiene_numero:
                    print("✓ contiene números")
                    criterios += 1
                else:
                    print("✗ no contiene números")
                if tiene_especial:
                    print("✓ contiene caracteres especiales")
                    criterios += 1
                else:
                    print("✗ no contiene caracteres especiales")
                if criterios <= 2:
                    niveles[posicion] = "débil"
                    estados[posicion] = "requiere revisión"
                elif criterios == 3 or criterios == 4:
                    niveles[posicion] = "media"
                    estados[posicion] = "pendiente"
                else:
                    niveles[posicion] = "fuerte"
                    estados[posicion] = "aprobada"
                longitudes[posicion] = len(contrasena)
                print("nivel de seguridad:", niveles[posicion])
                print("estado:", estados[posicion])
            else:
                print("id no encontrada.")
    #------------------------------#
    #--|salir_del_menu_principal|--#
    #------------------------------#
    elif opcion == "6":
        print("gracias por utilizar el auditor de contraseñas.")
        break
    else:
        print("opción no válida.")