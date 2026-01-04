def mostrar_matriz(nombre, matriz):
    print(f"\nMatriz {nombre}:")
    for fila in matriz:
        print(" ".join(str(x) for x in fila))


filas = int(input("Número de filas: "))
columnas = int(input("Número de columnas: "))


print("\nIngresa los valores de la matriz A:")
matriz_A = []
for i in range(1,filas+1):
    fila_A = []
    for j in range(1,columnas+1):
        valor = int(input(f"A[{i}][{j}]: "))
        fila_A.append(valor)
    matriz_A.append(fila_A) 

print("\nIngresa los valores de la matriz B:")
matriz_B = []
for i in range(1,filas +1):
    fila_B = []
    for j in range(1,columnas + 1):
        valor = int(input(f"B[{i}][{j}]: "))
        fila_B.append(valor)
    matriz_B.append(fila_B)

while True:

    print("\n  Calculadora de Matrices \n " \
    "1. Ver Matrices \n" \
    "2. Sumar Matrices\n" \
    "3. Restar Matrices\n" \
    "4. Multiplicar Matrices")

    menu = int(input(":"))
    if menu == 1:

        mostrar_matriz("A", matriz_A)
        mostrar_matriz("B", matriz_B)

    elif menu == 2:
    # Sumar las matrices
        matriz_suma = []
        for i in range(filas):
            fila_suma = []
            for j in range(columnas):
                fila_suma.append(matriz_A[i][j] + matriz_B[i][j])
            matriz_suma.append(fila_suma)
        print("\nLa suma de A y B es:")
        mostrar_matriz("Suma",matriz_suma)

    elif menu == 3:
        matriz_resta = []
        for i in range (filas):
            fila_resta = []
            for j in range(columnas):
                
                fila_resta.append(matriz_A[i][j] - matriz_B[i][j])
            matriz_resta.append(fila_resta)
        print("La resta de A y B es:")
        mostrar_matriz("resta",matriz_resta)   

    elif menu == 4 : 
        matriz_producto = []
        for i in range(len(matriz_A)):             # filas de A
            fila = []
            for j in range(len(matriz_B[0])):      # columnas de B
                suma = 0
                for k in range(len(matriz_B)):     
                    suma += matriz_A[i][k] * matriz_B[k][j]
                fila.append(suma)
            matriz_producto.append(fila)
            
    elif menu == 5 : 
        print("Saliendo del programa !!!!")
        break