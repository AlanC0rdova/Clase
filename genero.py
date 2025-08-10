#Alan cordova 250199
#Programa que registra generos 

hombre = 0 
mujer = 0 
usuario = 0
invalidos = 0

edad = 0
edadmala = 0
edadH = 0
edadM = 0
mayorM = float('-inf')
mayorH = float('-inf')

print("ingrese el genero de 5 usuarios (h para hombre y m para mujer)")

while usuario <5:
    genero = input(f"ingrese el genero (H/M) {usuario+1}: ").upper()
   

    if genero == "H":
        hombre += 1
        usuario += 1
        edad = int(input("Ingrese la edad del hombre: "))
        edadH = edadH + edad
        

        if edad > mayorH:
            mayorH = edad
            
        
       
    elif genero == "M":
        mujer += 1
        usuario +=1
        edad = int(input("Ingrese la edad del mujer: "))
        edadM = edadM + edad


        if edad > mayorM:
            mayorM = edad

    else:
        print("Entrada invalida")
        invalidos += 1
print("\nresultados:")
print(f"Total de hombres: {hombre}")
print(f"Total de mujeres: {mujer}")
print(f"Total de usuarios: {usuario}")
print(f"Total de entradas invalidas: {invalidos}")
print(f"la edad promedio general es: {(edadH + edadM) / usuario}")
print(f"el hombre de mayor edad es: {mayorH}")
print(f"la mujer de mayor edad es: {mayorM}")
