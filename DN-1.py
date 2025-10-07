''' Desafio 1 - Nivel 1'''

arr_original = [1, 2, 3, 4, 5, 6, 7, 8, 9, 3, 6, 9, 10]
arr_final = []

''' Ciclo que limpia la lista de elementos duplicados '''
for elemento in arr_original:
    if elemento not in arr_final:
        arr_final.append(elemento)

print("Array sin duplicados:", arr_final)