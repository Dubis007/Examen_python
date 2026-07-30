from helpers.funciones_json import leer_archivo_json

def calcular_promedio_general():

    print("    PROMEDIO GENERAL Y ANÁLISIS DE DESEMPEÑO      ")

    evaluaciones = leer_archivo_json("evaluaciones")

    if not evaluaciones:
        print("No hay evaluaciones registradas en el sistema actualmente.\n")
        print("Datos insuficientes para realizar el cálculo de desempeño.\n")
        return

    total_evaluaciones = len(evaluaciones)
    
    puntaje_total = sum(ev.get("calificacion", 0) for ev in evaluaciones)
    
    estudiantes_unicos = set(ev.get("estudiante") for ev in evaluaciones)
    nro_estudiantes = len(estudiantes_unicos)

    promedio = puntaje_total / total_evaluaciones

    print("REPORTE GENERAL:")
    print(f"Número de estudiantes evaluados : {nro_estudiantes}")
    print(f"Total de evaluaciones realizadas: {total_evaluaciones}")
    print(f"Puntaje total de los estudiantes: {puntaje_total}")
    #:.f2 el promedio para que solo muestre 2 decimales
    print(f"PROMEDIO GENERAL DE CALIFICACIÓN: {promedio:.2f} / 100")
