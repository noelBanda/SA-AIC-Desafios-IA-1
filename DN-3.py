
'''Funcion que permite saber el maximo y minimo de una lista'''
def selectionSort(Lista):
        elem_minimo = 0
        elem_maximo = 0
        for k in range(1,len(Lista)):
            if Lista[k] < Lista[elem_minimo]:
                elem_minimo = k
            if Lista[k] > Lista[elem_maximo]:
                elem_maximo = k
        print("El elemento minimo de la lista es: ", Lista[elem_minimo])
        print("El elemento maximo de la lista es: ", Lista[elem_maximo])

arr_original = [10,5,9,12,55,100,8,101]
selectionSort(arr_original)

''' Funcion que cuenta los elementos de la cadena'''
def contador_cadena(cadena):
    contador = 0
    for i in cadena:
        contador += 1
    return contador

cadena = "anita lava la tina"
print("La longitud de la cadena es de: ", contador_cadena(cadena))