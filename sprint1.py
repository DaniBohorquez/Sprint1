estudiantes = []

def calcular_promedio(nota1, nota2, nota3):
    return (nota1+nota2+nota3)/3

def evaluar_estado(promedio):
    if promedio >= 4:
        return "Aprobado"
    elif promedio >= 3:
        return "En recuperación"
    else:
        return "Reprobado"
    
def registrar_estudiante():
    

    while True:
        nombre = input("Digite su nombre: ")
        if nombre.isalpha():  
            break 
        else:
            print("Por favor, ingrese solo cadena de texto, valor invalido ")

    while True:
        edad = int(input("Digite su edad: "))
        if edad > 0:
            break 
        else:
            print("La edad debe ser mayor que 0")

    while True:                   
        nota1 = float(input("Ingrese la nota #1: "))
        if 0 <= nota1 <= 5:
            break

    while True:
        nota2 = float(input("Ingrese la nota #2: "))
        if 0 <= nota2 <= 5:
            break

    while True:
        nota3 = float(input("Ingrese la nota #3: "))
        if 0 <= nota3 <= 5:
            break


    promedio = calcular_promedio(nota1, nota2, nota3)
    estado = evaluar_estado(promedio)


    estudiantes.append({
        "nombre": nombre,
        "edad": edad,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "promedio": promedio,
        "estado": estado
    })

    
    print("Estudiante:", nombre)
    print("Promedio:", promedio)
    print("Estado académico:", estado)       
    
def promedio_general():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    
    suma = 0
    for estudiante in estudiantes:
        suma += estudiante["promedio"]
    
    promedio_curso = suma / len(estudiantes)
    print("El promedio general del curso es:", promedio_curso)            

def mostrar_estudiantes():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
        return

    print("===== LISTA DE ESTUDIANTES =====")

    for estudiante in estudiantes:
        print("Nombre:", estudiante["nombre"])
        print("Edad:", estudiante["edad"])
        print("Nota 1:", estudiante["nota1"])
        print("Nota 2:", estudiante["nota2"])
        print("Nota 3:", estudiante["nota3"])
        print("Promedio:", estudiante["promedio"])
        print("Estado:", estudiante["estado"])
        print("---------------------------")                    
                                
def menu():
    while True:
        print("===== SISTEMA DE ESTUDIANTES =====")
        print("1. Registrar estudiante")
        print("2. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_estudiante()
        elif opcion == "2":
            promedio_general()    
        elif opcion == "3":
            mostrar_estudiantes()
        elif opcion == "4":
            print("Gracias por visitarnos, vuelve pronto. te queremos")
            break
        else:
            print("Opción inválida, por favor seleccione 1 o 2")
            


print(menu())
