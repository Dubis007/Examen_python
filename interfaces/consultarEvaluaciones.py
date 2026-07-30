from helpers.funciones_json import leer_archivo_json, calcular_tamaño

def consultar_evaluaciones_estudiante():
    print("      CONSULTA DE EVALUACIONES POR ESTUDIANTE    ")
    
    evaluaciones = leer_archivo_json("evaluaciones")
    
    if not evaluaciones:
        print("No existen registros de evaluaciones guardados en el sistema.\n")
        return

    while True:
        try:
            nombre_buscar = input("Ingrese el nombre y apellido del estudiante a consultar: \n").strip()
            
            if not nombre_buscar:
                print("El nombre no puede estar vacío. Intente de nuevo.\n")
                continue

            sin_espacios = nombre_buscar.replace(" ", "")
            if sin_espacios.isalpha():
                tamano = calcular_tamaño(nombre_buscar)
                if 6 <= tamano <= 50:
                    nombre_buscar = nombre_buscar.upper()
                    break
                else:
                    print(f"Longitud inválida ({tamano}). Debe tener entre 6 y 50 caracteres sin contar espacios.\n")
            else:
                print("Nombre inválido. Solo debe contener letras del alfabeto.\n")
        except Exception as e:
            print(f"Error inesperado al ingresar el nombre: {e}. Reintentando...\n")

    evaluaciones_encontradas = [
        ev for ev in evaluaciones if ev.get("estudiante") == nombre_buscar
    ]

    print(f"Evaluaciones de '{nombre_buscar}':")

    if not evaluaciones_encontradas:
        print(f"No se encontraron evaluaciones registradas para {nombre_buscar}.\n")
    else:
        for idx, ev in enumerate(evaluaciones_encontradas, 1):
            fecha_str = ev.get("fecha", "")
            anio = fecha_str.split("-")[0] if "-" in fecha_str else fecha_str
            
            instructor = ev.get("instructor", "N/A")
            calificacion = ev.get("calificacion", 0)

            print(f"{idx}. Año: {anio} | Instructor: {instructor} | Calificación: {calificacion}")
