planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True,
'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15]
}

def val_codigo(codigo):
    codigo = codigo.strip().upper()
    if codigo == "":
        return False
    if codigo in planes:
        return False
    return True

def val_nombre(nombre):
    return nombre.strip() != ""

def val_tipo(tipo):
    return tipo.strip().lower() in ["mensual", "anual", "trimestral"]

def val_tiempo_duracion(duracion):
    if duracion.isdigit():
        return int(duracion) > 0
    return False

def acceso_piscina(opcion):
    return opcion.strip().lower() in ["s", "n"]

def incluir_clase(opcion):
    return opcion.strip().lower() in ["s", "n"]

def val_horario(horario):
    return horario.strip() != ""

def val_precio(precio):
    if precio.isdigit():
        return int(precio) > 0
    
def val_cupos(cupos):
    if cupos.isdigit():
        return int(cupos) >= 0
    return False

def cupos_tipo(tipo):
    tipo_a_buscar = tipo.strip().lower()
    total_cupos = 0
    for codigo, info in planes.items():
        tipo_plan = info[1].lower()
        if tipo_plan == tipo_a_buscar:
            total_cupos += inscripciones[codigo][1]
    print(f"El total de cupos disponibles es: {total_cupos}")

def busqueda_precio(p_min, p_max):
    encontrados = []
    for codigo, informacion in inscripciones.items():
        precio = informacion[0]
        cupos = informacion[1]
        if p_min <= precio <= p_max and cupos > 0:
            nombre_planes = planes[codigo][0] 
            encontrados.append(f"{nombre_planes}, {codigo}")

    if encontrados:
        print(f"Los planes encontrados son: {encontrados}")
    else:
        print("No hay planes en ese rango de precios.")


def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.strip().upper()
    if codigo in inscripciones:
        inscripciones[codigo][0] = nuevo_precio
        return True
    return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
    codigo = codigo.strip().upper()
    if codigo in planes:
        return False
    
    acceso_piscina_booleano = True if acceso_piscina.strip().lower() == "s" else False
    incluye_clases_booleano = True if incluye_clases.strip().lower() == "s" else False
    planes[codigo] = [nombre.strip(), tipo.strip().lower(), duracion.strip(), int(duracion), acceso_piscina_booleano, incluye_clases_booleano]
    inscripciones[codigo] = [int(precio), int(cupos)]
    return True

def eliminar_plan(codigo):
    codigo = codigo.strip().upper()
    if codigo in planes:
        del planes[codigo]
        del inscripciones[codigo]
        return True
    return False

def validar_opc():
    try:
        opc = int(input("ingrese una opcion: "))
        if opc >= 1 and opc <= 6:
            return opc
        else:
            print("Debe seleccionar una opción válida")
    except Exception:
        print("Debe seleccionar una opción válida")
            

def menu():
    while True:
        print("========menu principal=========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("===============================")
        
        opc = validar_opc()

        if opc == 1:
            tipo = input("ingrese el tipo de plan a consultar: ")
            cupos_tipo(tipo)

        elif opc == 2:
            while True:
                p_min_a_validar = input("Ingrese precio mínimo: ")
                if not p_min_a_validar.isdigit():
                    print("Debe ingresar valores enteros")
                    continue

                p_max_a_validar = input("Ingrese precio máximo: ")
                if not p_max_a_validar.isdigit():
                    print("Debe ingresar valores enteros")
                    continue
                
                p_min = int(p_min_a_validar)
                p_max = int(p_max_a_validar)
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max)
                    break
                else:
                    print("El rango ingresado es invalido, el precio minimo no puede ser mayor al precio maximo ingresado")
                    break

        elif opc == 3:
            while True:
                codigo = input("Ingrese código del plan: ")
                precio_ingresado = input("Ingrese nuevo precio: ")

                if precio_ingresado.isdigit() and int(precio_ingresado) > 0:
                    precio_nuevo = precio_ingresado
                    if actualizar_precio(codigo, int(precio_nuevo)):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")

                    continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if continuar != "s":
                        break
                else:
                    print("Debe ingresar valores enteros")

        elif opc == 4:
            while True:
                codigo = input("Ingrese código del plan: ")
                if val_codigo(codigo):
                    break
                print("El código ya existe o esta vacio")

            while True:
                nombre = input("Ingrese el nombre del plan: ")
                if val_nombre(nombre):
                    break
                print("El nombre no puede estar vacio ni compuesto de espacios")
            
            while True:
                tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
                if val_tipo(tipo):
                    break
                print("Los tipos de planes son: Mensual, Trimestral y Anual")

            if tipo.strip().lower() == "mensual":
                while True:
                    duracion = input("Ingrese tipo (mensual/trimestral/anual): ")
                    if val_tiempo_duracion(duracion):
                        break
                    print("Debe ingresar valores enteros")
            
            while True:
                acceso_piscina_ingresado = input("¿Incluye acceso a piscina? (s/n): ")
                if acceso_piscina(acceso_piscina_ingresado):
                    break
                print("Solo se puede ingresar 's' o 'n'")
            
            while True:
                incluir_clase_ingresada = input("¿Incluye clases grupales? (s/n): ")
                if incluir_clase(incluir_clase_ingresada):
                    break
                print("Solo se puede ingresar 's' o 'n'")

            while True:
                horario = input("Ingrese horario: ")
                if val_horario(horario):
                    break
                print("El horario no puede estar vacio ni compuesto de espacios")

            while True:
                precio = input("ngrese precio: ")
                if val_precio(precio):
                    break
                print("Debe ingresar valores enteros")
            
            while True:
                cupos = input("ngrese precio: ")
                if val_cupos(cupos):
                    break
                print("Debe ingresar valores enteros")

            if agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina_ingresado, incluir_clase_ingresada, horario, precio, cupos):
                print("Plan agregado")

        elif opc == 5:
            codigo = input("ingresa el codigo del plan que deseas eliminar")
            if eliminar_plan(codigo):
                print("Podigo eliminado exitosamente")
            else:
                print("No existe un plan con ese código")

        elif opc == 6:
            print("Programa finalizado")
            break
menu()