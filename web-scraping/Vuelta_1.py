

numeros=[]
total= 0

#SE HACE UN BUCLE PARA QUE PIDA NÚMEROS HASTA QUE CAMBIE
while True:
    numero=input ("DIME EL NÚMERO QUE QUIERAS: ")
    try:
        numero = float(numero)
    except:
        print ("ESO NO ES UN NUMERO, ESCTIBE OTRO")
        continue
    numeros.append(numero)
    #SE HACE OTRO BUCLE HASTA QUE LA RESPUESTA DEA "S" O "N"
    while True:
        decision = input("¿QUIERES INTRODUCIR MÁS NÚMEROS? [S/N]: ").upper()
        if decision == "s" or decision== "n" :
            break
        else:
            print("TE HAS EQUIVOCADO")
            continue
    #CUANDO ES "S" O "N" TOMA UN CAMINO DEPENDE DE CUAL SEA
    if decision == "S":
        continue
    elif decision == "N":
        break

for numero in numeros:
    total = total + numero
promedio = total/len(numeros)

print ("HAS DICHO ESTOS NUMEROS", "," .join(map(str, numeros)))
print ("HAS ESCRITO", len(numeros), "NUMEROS.")
print ("EL NUMERO MAS ALTO ES:", max(numeros))
print ("EL NUMERO MAS BAJO ES:", min(numeros))
print ("EL PROMEDIO DE LOS NUMEROS ES:", promedio)