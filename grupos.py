
#Alan Adrian Cordova Vazquez 250199
#programa que suma numeros de 17 grupos y se salii se teclea X


#contadotes y acumuladores 
suma = 0
n = ""
grupo = 1 
total_grupos = 17

while grupo <= total_grupos: # se ejecuta hasta completar 17 grupos
    n = input(f"[Grupo {grupo}] Ingrese un número, 's' para terminar grupo, 'x' para salir: ")

    if n.lower() == 'x':  # salir del programa
        print(f"Resultado del grupo {grupo}: {suma}")
        break

    elif n.lower() == 's':  # terminar el grupo actual, 
        print(f"Resultado del grupo {grupo}: {suma}")
        grupo += 1
        suma = 0
        continue

    try: # convertir la entrada a número
        numero = float(n)
        suma += numero
    except ValueError:
        print("Entrada inválida, ingrese un número o 'x' para salir.")

if grupo > total_grupos:
    print("\nSe completaron los 17 grupos.") 
