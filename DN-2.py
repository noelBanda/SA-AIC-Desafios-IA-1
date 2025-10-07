'''Desafio 2 - Nivel 1'''

''' Función que valida el palindromo '''
def valida_palindrom(cadena):
    cadena = cadena.replace(" ", "").lower()
    return cadena == cadena[::-1]

''' Se define una cadena principal que llevara el texto original'''
cadena_principal = "AnitA lava lA tina"

'''Se valida si ambas cadenas son iguales'''
if valida_palindrom(cadena_principal):
    print("Es palindormo")
else:
    print("No es palindromo")
