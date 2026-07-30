from datetime import datetime
from helpers.funciones_json import guardar_en_json, calcular_tamaño

def registrar_nueva_evaluacion():
    print(" Bienvenido al sistema de registro de evaluaciones")
    print("Por favor, ingrese los siguientes datos en el formulario:\n")
    
    try:
        while True:
            try:
                nombreEst = input("Ingrese el primer nombre y primer apellido del estudiante: \n").strip()
                if not nombreEst:
                    print("El campo no puede estar vacío. Intente de nuevo.\n")
                    continue

                sin_espacios = nombreEst.replace(" ", "")
                if sin_espacios.isalpha():
                    tamano = calcular_tamaño(nombreEst)
                    if 6 <= tamano <= 50:
                        nombreEst = nombreEst.upper()
                        print(f"Estudiante válido: {nombreEst}\n")
                        break
                    else:
                        print(f"Longitud inválida ({tamano}). Debe tener entre 6 y 50 caracteres sin contar espacios.\n")
                else:
                    print("Nombre inválido. Solo debe contener letras, sin números ni símbolos.\n")
            except Exception as e:
                print(f"Error inesperado con el nombre del estudiante: {e}. Reintentando...\n")

        while True:
            try:
                nombreInst = input("Ingrese el primer nombre y primer apellido del instructor: \n").strip()
                if not nombreInst:
                    print("El campo no puede estar vacío. Intente de nuevo.\n")
                    continue

                sin_espacios = nombreInst.replace(" ", "")
                if sin_espacios.isalpha():
                    tamano = calcular_tamaño(nombreInst)
                    if 6 <= tamano <= 50:
                        nombreInst = nombreInst.upper()
                        print(f"Instructor válido: {nombreInst}\n")
                        break
                    else:
                        print(f"Longitud inválida ({tamano}). Debe tener entre 6 y 50 caracteres sin contar espacios.\n")
                else:
                    print("Nombre inválido. Solo debe contener letras, sin números ni símbolos.\n")
            except Exception as e:
                print(f"Error inesperado procesando el nombre del instructor: {e}. Reintentando...\n")

        while True:
            try:
                fecha_insertada = input("Ingrese la fecha de la calificación formato (YYYY-MM-DD): \n").strip()
                fecha_usuario_obj = datetime.strptime(fecha_insertada, "%Y-%m-%d")
                fecha_actual_obj = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
                
                if fecha_usuario_obj < fecha_actual_obj:
                    print("La fecha ingresada es en el pasado. Ingrese una fecha válida (hoy o futura).\n")
                    continue
                else:
                    fecha_f = fecha_usuario_obj.strftime("%Y-%m-%d")
                    print(f"Fecha válida: {fecha_f}\n")
                    break
            except ValueError:
                print("Formato de fecha incorrecto. Debe usar el patrón exacto YYYY-MM-DD (ej: 2026-07-30).\n")
            except Exception as e:
                print(f"Error al procesar la fecha: {e}. Reintentando...\n")

        while True:
            try:
                calificacion_str = input("Ingresar calificación de 0 a 100 (número entero sin espacios ni puntos): \n").strip()
                sin_espacios = calificacion_str.replace(" ", "")

                if sin_espacios.isdigit():
                    calificacion_num = int(sin_espacios)
                    if 0 <= calificacion_num <= 100:
                        print(f"Calificación válida: {calificacion_num}\n")
                        break
                    else:
                        print(f"Valor fuera de rango ({calificacion_num}). La calificación debe estar entre 0 y 100.\n")
                else:
                    print("Entrada no válida. Ingrese únicamente números enteros sin letras ni decimales.\n")
            except Exception as e:
                print(f"Error procesando la calificación: {e}. Reintentando...\n")

        evaluacion_nueva = {
            "estudiante": nombreEst,
            "instructor": nombreInst,
            "fecha": fecha_f,
            "calificacion": calificacion_num
        }

        guardar_en_json("evaluaciones", evaluacion_nueva)

    except Exception as e:
        print(f"Ocurrió un error inesperado durante el registro: {e}")