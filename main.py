'''

Dada una lista: valores = [5, 3, 10, 3, 8, 1, 5]

Idea del Enfoque:

Encontrar el mínimo y máximo de la lista.
Crear un arreglo "contador" donde el índice representa el número.
Rellenarlo contando cuántas veces aparece cada número.
Reconstruir la lista ordenada expandiendo el conteo.
Funciona solo para enteros, pero es eficiente (O(n + k)).

'''

# Ordenar una lista sin usar .sort()

def ordenar_lista(nums: list[int]) -> list[int]:

    # Encontrar rango de valores

    minimo = maximo = nums[0]

    for n in nums:
        if n < minimo:
            minimo = n
        if n > maximo:
            maximo = n
    
    # Crear arreglo de conteo

    rango = maximo - minimo + 1
    conteo = [0] * rango
    
    # Contar ocurrencias

    for n in nums:
        conteo[n - minimo] += 1
    
    # Reconstruir lista ordenada

    resultado = []
    for i in range(rango):
        resultado.extend([i + minimo] * conteo[i])
    
    return resultado

# Utilizando valores de prueba

lista = [17, 23, 57, 33, 11, 22]
print(ordenar_lista(lista))

'''

Resultado Esperado:

Complejidad	O(n + k)
Memoria	O(k)

'''