

def leer_archivo(nombre_archivo):
    documento = open(nombre_archivo)
    return documento

def contar_correos (documento):
    
    dif_correos = {}
    for line in documento: 
        if line.startswith("From:") :
            palabras = line.split()
            correos= palabras[1] 
            dif_correos[correos] = dif_correos.get (correos, 0) + 1 
        else:
            continue 
    return dif_correos  

def correo_mas_frecuente (correos):
    frecuencia_alta = 0
    correo_frecunente = None  
    for  clave   in correos:
        valor = correos[clave]
        if valor  > frecuencia_alta :
            frecuencia_alta = valor 
            correo_frecunente = clave 
        else:
            continue
    return frecuencia_alta, correo_frecunente 

nombre = input ( "Introduce el nombre del documento: ")
documento = leer_archivo(nombre)
correos =  contar_correos(documento)
frecuencia = correo_mas_frecuente(correos)


print ("Estos son los correos y sus apariciones: \n", correos)
print ("Esta es la frecuencia y el correo más frecuente: \n", frecuencia )
