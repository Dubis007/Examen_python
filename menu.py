from interfaces.registrarEvaluación import registrar_nueva_evaluacion
from interfaces.consultarEvaluaciones import consultar_evaluaciones_estudiante
from interfaces.promedioGeneral import calcular_promedio_general

print("\nBienvenido al programa SISTEMA DE EVALUACIONES DRIVESAFE \n")
print("A continuación se va a desplegar un menú que funciona con números. \n")
print("Si ingresa una opción incorrecta, el menú se desplegará nuevamente.\n")

while True: 
    try:
        print("\n=== SISTEMA DE EVALUACIONES DRIVESAFE ===\n")
        print("\n--- Menú Principal ---\n")
        print("1. Registrar nueva evaluación")
        print("2. Consultar evaluaciones por estudiante")
        print("3. Calcular promedio general")
        print("4. Ingrese 4 para salir\n")
        
        opcion = int(input("Ingrese la opción: \n"))    
        
    except ValueError:
        print("\nSe ha ingresado una opción no válida. Por favor ingrese un número entero.\n")
    except TypeError as e:
        print(f"\nSe ha ingresado una opción no válida: {e}\n")
    except Exception as err: 
        print(f"\nSe ha presentado un error inesperado: {err}\n")
    else:
        if opcion == 1: 
            print("\n--- 1. Registrar nueva evaluación ---")
            registrar_nueva_evaluacion()
        elif opcion == 2:
            print("\n--- 2. Consultar evaluaciones por estudiante ---")
            consultar_evaluaciones_estudiante()
        elif opcion == 3:
            print("\n--- 3. Calcular promedio general ---")
            calcular_promedio_general()
        elif opcion == 4:
            print("\nSaliendo del programa, vuelva pronto... \n")
            break
        else:
            print("\nSe ha ingresado una opción no válida. Por favor ingrese un número del 1 al 4.\n")