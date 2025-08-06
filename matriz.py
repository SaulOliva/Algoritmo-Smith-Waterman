#Saul Oliva
#------------------------------------

Matriz = []

long_secuencia1 = input("Introduce tu primera secuencia (en mayusculas): ")
long_secuencia2 = input("Introduce tu segunda secuencia (en mayusculas): ")

Coincidencia = +1
Desajuste = -1
Gaps_pen = -1

for filas in range(len(long_secuencia1)+1):                
    f=[]
    for columnas in range(len(long_secuencia2)+1):         
        f.append(0)
    Matriz.append(f)


for i in range(1, len(Matriz)):                         
    for j in range(1, len(Matriz[i])):                  
      
        izquierda = Matriz[i][j-1] + Gaps_pen
        arriba = Matriz[i-1][j] + Gaps_pen                                        
                                                                        
        if long_secuencia1[i-1] == long_secuencia2[j-1]:                    
            Diagonal = Matriz[i-1][j-1] + Coincidencia
        else:
            Diagonal = Matriz[i-1][j-1] + Desajuste
        
        Matriz[i][j] = max(izquierda, arriba, Diagonal)

for fila in Matriz:
    print(fila)



alineamiento1 = ""
alineamiento2 = ""

i = len(long_secuencia1)
j = len(long_secuencia2)


while i > 0 and j > 0:
    
    Valor_actual = Matriz[i][j]

    Diagonal = Matriz[i-1][j-1]
    izquierda = Matriz[i][j-1]
    arriba = Matriz[i-1][j]

    if long_secuencia1[i-1] == long_secuencia2[j-1]: 
        Valor_Diagonal = Diagonal + Coincidencia
    else:
        Valor_Diagonal = Diagonal + Desajuste


    if Valor_actual == Valor_Diagonal:
        alineamiento1 += long_secuencia1[i-1] 
        alineamiento2 += long_secuencia2[j-1]

        i -= 1
        j -= 1

    elif Valor_actual == izquierda + Gaps_pen:
        alineamiento1 = "-" + alineamiento1
        alineamiento2 += long_secuencia2[j-1] 
        j -= 1

    elif Valor_actual == arriba + Gaps_pen:
        alineamiento1 += long_secuencia1[i-1] 
        alineamiento2 += "-" 
        i -= 1

    else:
        break


while i > 0:
    alineamiento1 += long_secuencia1[i-1]
    alineamiento2 += "-"

    i -= 1

while j > 0:
    alineamiento1 += "-"
    alineamiento2 += long_secuencia2[j-1]


print(f"El alineamiento 1 es:{alineamiento1}")
print(f"El alineamiento 2 es: {alineamiento2}")







