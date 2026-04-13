# Ejercicio 1:
# Función que cuenta cuántas veces aparece cada letra en un texto
# sin tener en cuenta los espacios.

def frecuencia_letras(texto):
    """Cuenta cuántas veces aparece cada letra en un texto.

    Args:
        texto (str): El texto a analizar.

    Returns:
        dict: Un diccionario con las frecuencias de cada letra.
    """
    frecuencias = {}
    
    # Recorremos cada carácter del texto
    for letra in texto:
        # Ignoramos los espacios
        if letra != " ":
            # Pasamos la letra a minúscula para no separar 'A' de 'a'
            letra = letra.lower()
            
            # Si la letra ya está en el diccionario, sumamos 1
            if letra in frecuencias:
                frecuencias[letra] += 1
            else:
                # Si no está, la añadimos con valor 1
                frecuencias[letra] = 1
    
    return frecuencias

texto = "Hola mundo"
resultado = frecuencia_letras(texto)
print(resultado)



# Ejercicio 2:
# Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map().
# Una opcion de generarlo es creando una función que duplique el valor y luego usar map() para aplicarla a cada elemento de la lista.
# Sin embargo, también puedes usar una función lambda directamente dentro de map() para lograr lo mismo sin necesidad de definir una función adicional.
#
#def doblar(numero):
#    return numero * 2
#
#def duplicar_valores(lista):
#    return list(map(doblar, lista))
#
#print(duplicar_valores([1, 2, 3, 4]))

def duplicar_valores(lista):
    """Función que duplica el valor de la lista usando map()

    Args:
        lista (list): La lista de números a duplicar.

    Returns:
        list: Una nueva lista con el doble de cada valor.
    """
    return list(map(lambda numero: numero * 2, lista))


# Ejemplo de prueba
print(duplicar_valores([1, 2, 3, 4]))



# Ejercicio 3:
# Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras
# de la lista original que contengan la palabra objetivo.

def buscar_palabras(lista_palabras, palabra_objetivo):
    """_summary_

    Args:
        lista_palabras (list): lista de palabras a buscar
        palabra_objetivo (str): palabra objetivo a buscar

    Returns:
        list: lista de palabras que contienen el objetivo
    """
    resultado = []
    
    for palabra in lista_palabras:
        # Compruebo si el texto buscado está dentro de cada palabra
        if palabra_objetivo.lower() in palabra.lower():
            resultado.append(palabra)
    
    return resultado


# Ejemplo de prueba
print(buscar_palabras(["Casa", "caseta", "Perro", "casualidad", "gato"], "cas"))


# Ejercicio 4:
# Genera una función que calcule la diferencia entre los valores de dos listas.
# Usa la función map().

def diferencia_listas(lista1, lista2):
    """ Funcion que calcula la diferencia de valores entre 2 listas y revisa la longitud de las mismas

    Args:
        lista1 (list): Primera lista de números a comparar
        lista2 (list): Segunda lista de números a comparar

    Raises:
        ValueError: Si las dos listas no tienen la misma longitud

    Returns:
        list: Una nueva lista con la diferencia de cada par de elementos
    """
    # Compruebo que ambas listas tengan la misma longitud
    # para poder restar elemento a elemento correctamente.
    if len(lista1) != len(lista2):
        # Si las listas no tienen la misma longitud, lanzo un error.
        raise ValueError("Las dos listas deben tener la misma longitud")
    # Si las listas tienen la misma longitud, procedo a calcular la diferencia.
    return list(map(lambda x, y: x - y, lista1, lista2))


# Ejemplo de prueba
print(diferencia_listas([10, 20, 30], [1, 2, 3]))


# Ejercicio 5:
# Escribe una función que tome una lista de números como parámetro
# y un valor opcional nota_aprobado, que por defecto es 5.
# La función debe calcular la media de los números en la lista y determinar
# si la media es mayor o igual que nota_aprobado.
# Debe devolver una tupla con la media y el estado.

def calcular_media_estado(notas, nota_aprobado=5):
    """Función que calcula la media de una lista

    Args:
        notas (list): Lista de números
        nota_aprobado (int, optional): Nota mínima para aprobar. Defaults to 5.

    Raises:
        ValueError: Si la lista de notas está vacía

    Returns:
        tuple: Una tupla con la media y el estado
    """
    # Compruebo que la lista no esté vacía para evitar error al dividir entre 0
    if len(notas) == 0:
        raise ValueError("La lista de notas no puede estar vacía")
    
    media = sum(notas) / len(notas)
    
    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"
    
    return (media, estado)


# Ejemplo de prueba
print(calcular_media_estado([4, 3, 5]))
print(calcular_media_estado([5, 7, 8], nota_aprobado=7))


# Ejercicio 6:
# Escribe una función que calcule el factorial de un número de manera recursiva.

def factorial(numero):
    """función que calcula el numero factorial de manera recursiva

    Args:
        numero (int): numero a calcular el factorial

    Raises:
        ValueError: si el número es negativo

    Returns:
        int: el factorial del número
    """
    # Compruebo que el valor sea un entero para evitar errores al intentar calcular el factorial de un número no entero.
    if not isinstance(numero, int):
        raise ValueError("El factorial solo se puede calcular con números enteros")
    
    # Compruebo que no sea negativo para evitar errores al intentar calcular el factorial de un número negativo.
    if numero < 0:
        raise ValueError("El factorial no se puede calcular con números negativos")
    
    # Caso base
    if numero == 0 or numero == 1:
        return 1
    
    # Caso recursivo
    return numero * factorial(numero - 1)


# Ejemplo de prueba
print(factorial(5))
#print(factorial(5.5)) # Esto debería generar un error porque el factorial no se define para números no enteros
#print(factorial(-5))  # Esto debería generar un error porque el factorial no se puede calcular con números negativos


# Ejercicio 7:
# Genera una función que convierta una lista de tuplas a una lista de strings.
# Usa la función map().

def tuplas_a_strings(lista_tuplas):
    """Convierte una lista de tuplas en una lista de strings

    Args:
        lista_tuplas (list): lista de tuplas a convertir

    Returns:
        list: lista de strings
    """
    # Recorro cada tupla de la lista con map.
    # Dentro de cada tupla convierto todos los elementos a string
    # y luego los uno en un único texto separado por espacios.
    return list(map(lambda tupla: " ".join(map(str, tupla)), lista_tuplas))


# Ejemplo de prueba
print(tuplas_a_strings([("Hola", "mundo"), ("Python", "me", "gusta"), ("Ejercicio", 7)]))


# Ejercicio 8:
# Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero,
# maneja esas excepciones de manera adecuada.
# Asegúrate de mostrar un mensaje indicando si la división fue exitosa o no.


    #Programa que pide al usuario dos números e intenta dividirlos.
try:
    numero1 = float(input("Introduce el primer número: "))
    numero2 = float(input("Introduce el segundo número: "))

    resultado = numero1 / numero2
    # En caso de dar valores no numéricos o intentar dividir por cero, se lanzarán excepciones que manejaremos a continuación.
except ValueError:
    print("La división no fue exitosa.")
    print("Error: debes introducir valores numéricos.")

except ZeroDivisionError:
    print("La división no fue exitosa.")
    print("Error: no se puede dividir entre cero.")
# Si no se lanza ninguna excepción, la división fue exitosa y mostramos el resultado.
else:
    print("La división fue exitosa.")
    print("El resultado es:", resultado)


    # Ejercicio 9:
# Escribe una función que tome una lista de nombres de mascotas como parámetro
# y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España.
# La lista de mascotas a excluir es:
# ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"].
# Usa la función filter().

def filtrar_mascotas(lista_mascotas):
    """Filtra una lista de mascotas excluyendo las prohibidas en España.

    Args:
        lista_mascotas (list): Lista de nombres de mascotas.

    Returns:
        list: Lista de mascotas filtrada.
    """
    # Lista de mascotas prohibidas
    mascotas_prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    
    # filter deja pasar solo las mascotas que no estén en la lista prohibida
    return list(filter(lambda mascota: mascota not in mascotas_prohibidas, lista_mascotas))


# Ejemplo de prueba
print(filtrar_mascotas(["Perro", "Gato", "Mapache", "Loro", "Oso"]))


# Ejercicio 10:
# Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.

class ListaVaciaError(Exception):
    # Esta excepción se usará cuando la lista no tenga elementos
    pass


def calcular_promedio(lista):
    """función que calcula el promedio de una lista de números, también lanza una excepción personalizada si la lista está vacía

    Args:
        lista (list): Lista de números.

    Raises:
        ListaVaciaError: Si la lista está vacía.

    Returns:
        float: El promedio de los números en la lista.
    """
    # Compruebo si la lista está vacía para evitar dividir entre 0
    if len(lista) == 0:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacía.")
    
    return sum(lista) / len(lista)


# Pruebo la función con una lista con datos
try:
    print("Promedio:", calcular_promedio([3, 7, 27]))
except ListaVaciaError as error:
    print("Error:", error)


# Pruebo la función con una lista vacía
try:
    print("Promedio:", calcular_promedio([]))
except ListaVaciaError as error:
    print("Error:", error)



# Ejercicio 12:
# Genera una función que al recibir una frase devuelva una lista
# con la longitud de cada palabra. Usa la función map().

def longitud_palabras(frase):
    """Devuelve una lista con la longitud de cada palabra en una frase.

    Args:
        frase (string): La frase de entrada.

    Returns:
        list: Una lista con la longitud de cada palabra.
    """
    # Primero separo la frase en palabras usando split(), quitando espacios.
    palabras = frase.split()
    
    # Después aplico len() a cada palabra con map()
    return list(map(len, palabras))


# Ejemplo de prueba
print(longitud_palabras("Es interesante el uso de map en Python"))


# Ejercicio 13:
# Genera una función la cual, para un conjunto de caracteres,
# devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas.
# Las letras no pueden estar repetidas. Usa la función map().

def letras_mayus_minus(caracteres):
    """Devuelve una lista de tuplas con cada letra en mayúsculas y minúsculas.

    Args:
        caracteres (string): La cadena de caracteres de entrada.

    Returns:
        list: Una lista de tuplas con cada letra en mayúsculas y minúsculas.
    """
    # Elimino caracteres repetidos manteniendo el orden original
    caracteres_unicos = list(dict.fromkeys(caracteres))
    
    # Con map creo una tupla con cada letra en mayúscula y minúscula
    return list(map(lambda letra: (letra.upper(), letra.lower()), caracteres_unicos))


# Ejemplo de prueba
print(letras_mayus_minus("hola mundo python"))


# Ejercicio 14:
# Crea una función que retorne las palabras de una lista de palabras
# que comiencen con una letra en específico. Usa la función filter().

def filtrar_por_letra(lista_palabras, letra):
    """función que devuelve las palabras de una lista que comienzan con una letra específicada.

    Args:
        lista_palabras (list): Lista de palabras.
        letra (str): Letra con la que deben comenzar las palabras.

    Returns:
        list: Lista de palabras que comienzan con la letra especificada.
    """
    # Uso lower() para que no importe si hay mayúsculas o minúsculas
    return list(filter(lambda palabra: palabra.lower().startswith(letra.lower()), lista_palabras))


# Ejemplo de prueba
print(filtrar_por_letra(["gato", "perro", "gallina", "conejo", "Gorro"], "g"))
print(filtrar_por_letra(["mesa", "silla", "puerta"], "z"))


# Ejercicio 15:
# Crea una función lambda que sume 3 a cada número de una lista dada.

def sumar_tres(lista):
    """funcion que suma 3 a cada registro de la lista

    Args:
        lista (list): Lista de números.

    Raises:
        ValueError: Si el argumento no es una lista.
        ValueError: Si la lista contiene elementos que no son números.


    Returns:
        list: Lista con cada número sumado 3.
    """
    # Compruebo que el argumento recibido sea una lista
    if not isinstance(lista, list):
        raise ValueError("El argumento debe ser una lista.")

    # Compruebo que todos los elementos de la lista sean números
    for elemento in lista:
        if not isinstance(elemento, (int, float)):
            raise ValueError("Todos los elementos de la lista deben ser números.")

    sumar = lambda numero: numero + 3
    return list(map(sumar, lista))


# Ejemplos de prueba
print(sumar_tres([1, 2, 3, 4]))
print(sumar_tres([1.5, 2, 3.2]))


# Ejercicio 16:
# Escribe una función que tome una cadena de texto y un número entero n
# como parámetros y devuelva una lista de todas las palabras que sean
# más largas que n. Usa la función filter().

def palabras_mas_largas(frase, n):
    """ Devuelve una lista de todas las palabras que sean más largas que el número que le pasemos.

    Args:
        frase (string): Cadena de texto.
        n (int): Número entero.

    Raises:
        ValueError: Si la frase no es una cadena de texto.
        ValueError: Si n no es un número entero.
        ValueError: Si n es un número negativo.

    Returns:
        list: Lista de palabras que son más largas que n.
    """
    if not isinstance(frase, str):
        raise ValueError("La frase debe ser una cadena de texto.")
    
    if not isinstance(n, int):
        raise ValueError("n debe ser un número entero.")
    
    if n < 0:
        raise ValueError("n no puede ser negativo.")
    
    # Separo la frase en palabras y filtro solo las que tienen
    # una longitud mayor que n
    palabras = frase.split()
    return list(filter(lambda palabra: len(palabra) > n, palabras))


# Ejemplo de prueba
print(palabras_mas_largas("¿ Podemos alargarlo infinitamente si lo haces asi, verdad ?", 3))



# Ejercicio 17:
# Crea una función que tome una lista de dígitos y devuelva el número correspondiente.
# Por ejemplo, [5, 7, 2] corresponde al número 572. Usa la función reduce().

from functools import reduce

def lista_a_numero(lista_digitos):
    """ Convierte una lista de dígitos en un número entero.

    Args:
        lista_digitos (list): Lista de dígitos.

    Raises:
        ValueError: Si la lista no es una lista.
        ValueError: Si la lista está vacía.
        ValueError: Si algún elemento no es un número entero.
        ValueError: Si algún elemento no es un dígito válido.

    Returns:
        int: Número correspondiente a la lista de dígitos.
    """
        # Compruebo que el argumento recibido sea una lista
    if not isinstance(lista_digitos, list):
        raise ValueError("El argumento debe ser una lista.")
        # Compruebo que la lista no esté vacía para evitar errores al intentar construir un número sin dígitos.
    if len(lista_digitos) == 0:
        raise ValueError("La lista no puede estar vacía.")
    
    # Compruebo que cada elemento sea un dígito entero válido
    for digito in lista_digitos:
        if not isinstance(digito, int) or isinstance(digito, bool):
            raise ValueError("Todos los elementos deben ser números enteros.")
        
        if digito < 0 or digito > 9:
            raise ValueError("Todos los elementos deben ser dígitos entre 0 y 9.")
    
    # Con reduce construyo el numero a partir de la lista de dígitos, multiplicando el acumulado por 10 y sumando el siguiente dígito.
    return reduce(lambda acumulado, digito: acumulado * 10 + digito, lista_digitos)


# Ejemplo de prueba
print(lista_a_numero([5, 7, 2]))
print(lista_a_numero([1, 8, 9, 0, 1]))



# Ejercicio 18:
# Escribe un programa en Python que cree una lista de diccionarios
# que contenga información de estudiantes (nombre, edad, calificación)
# y use la función filter para extraer a los estudiantes con
# una calificación mayor o igual a 90.

def filtrar_estudiantes_destacados(estudiantes):
    """_summary_

    Args:
        estudiantes (list): Lista de diccionarios con información de estudiantes.

    Raises:
        ValueError: Si el argumento no es una lista.
        ValueError: Si algún estudiante no es un diccionario.
        ValueError: Si algún diccionario no contiene las claves obligatorias.

    Returns:
        list: Lista de estudiantes con calificación mayor o igual a 90.
    """
        # Compruebo que el argumento recibido sea una lista
    if not isinstance(estudiantes, list):
        raise ValueError("El argumento debe ser una lista.")
        # Compruebo que cada estudiante esté representado por un diccionario y que contenga las claves obligatorias.
    for estudiante in estudiantes:
        if not isinstance(estudiante, dict):
            raise ValueError("Cada estudiante debe estar representado por un diccionario.")

        claves_obligatorias = {"nombre", "edad", "calificacion"}
        # Compruebo que el diccionario del estudiante contenga las claves obligatorias para evitar errores al intentar acceder a ellas.
        if not claves_obligatorias.issubset(estudiante.keys()):
            raise ValueError("Cada diccionario debe contener nombre, edad y calificacion.")

    # Uso filter para quedarme solo con los estudiantes cuya calificación sea 90 o superior
    return list(filter(lambda estudiante: estudiante["calificacion"] >= 90, estudiantes))

# Creo una lista de diccionarios con información de estudiantes para probar la función
estudiantes = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 82},
    {"nombre": "Marta", "edad": 21, "calificacion": 91},
    {"nombre": "Pedro", "edad": 23, "calificacion": 88}
]
# Ejemplo de prueba
print(filtrar_estudiantes_destacados(estudiantes))



# Ejercicio 19:
# Crea una función lambda que filtre los números impares de una lista dada.

def filtrar_impares(lista):
    """ Función que filtra los impares de una lista

    Args:
        lista (list): Lista de números enteros.

    Raises:
        ValueError: Si el argumento no es una lista.
        ValueError: Si algún elemento de la lista no es un número entero.

    Returns:
        list: Lista de números impares.
    """
    # Compruebo que el argumento recibido sea una lista
    if not isinstance(lista, list):
        raise ValueError("El argumento debe ser una lista.")
    
    # Compruebo que todos los elementos sean enteros, ya que el concepto
    # de número impar se aplica de forma clara sobre enteros.
    for elemento in lista:
        if not isinstance(elemento, int) or isinstance(elemento, bool):
            raise ValueError("Todos los elementos de la lista deben ser números enteros.")
    
    es_impar = lambda numero: numero % 2 != 0
    return list(filter(es_impar, lista))


# Ejemplo de prueba
print(filtrar_impares([1, 2, 3, 4, 5, 6, 7]))



# Ejercicio 20:
# Para una lista con elementos tipo integer y string,
# obtén una nueva lista solo con los valores int. Usa la función filter().

def filtrar_enteros(lista):
    """Función que filtra solo los numericos tipo int

    Args:
        lista (list): Lista con elementos de tipo integer y string.

    Raises:
        ValueError: Si el argumento no es una lista.

    Returns:
        list: Lista con solo los valores enteros.
    """
    # Compruebo que el argumento recibido sea una lista
    if not isinstance(lista, list):
        raise ValueError("El argumento debe ser una lista.")
    
    # Uso filter para quedarme solo con los elementos de tipo int.
    # Excluyo bool porque en Python también se considera subtipo de int.
    return list(filter(lambda elemento: isinstance(elemento, int) and not isinstance(elemento, bool), lista))


# Ejemplo de prueba
print(filtrar_enteros([1, "hola", 3, "que tal?", 7, "adiós"]))



# Ejercicio 21:
# Crea una función que calcule el cubo de un número dado mediante una función lambda.

def calcular_cubo(numero):
    """ Función que calcula el cubo de un número dado mediante una función lambda.

    Args:
        numero (int, float): Número del cual se desea calcular el cubo.

    Raises:
        ValueError: Si el valor introducido no es un número.

    Returns:
        int, float: El cubo del número dado.
    """
    # Compruebo que el valor introducido sea numérico
    if not isinstance(numero, (int, float)) or isinstance(numero, bool):
        raise ValueError("El valor debe ser un número.")

    # La lambda recibe un número y devuelve su cubo
    cubo = lambda x: x ** 3
    return cubo(numero)


# Ejemplo de prueba
print(calcular_cubo(5))



# Ejercicio 22:
# Dada una lista numérica, obtén el producto total de los valores de dicha lista.
# Usa la función reduce().

from functools import reduce

def producto_total(lista):
    """ Función que calcula el producto total de los valores de una lista numérica usando reduce().

    Args:
        lista (list): Lista de números.

    Raises:
        ValueError: Si el argumento no es una lista.
        ValueError: Si la lista está vacía.
        ValueError: Si algún elemento de la lista no es un número.

    Returns:
        int, float: El producto total de los valores de la lista.
    """
    # Compruebo que el argumento recibido sea una lista
    if not isinstance(lista, list):
        raise ValueError("El argumento debe ser una lista.")
    
    # Compruebo que la lista no esté vacía para evitar errores al intentar calcular el producto de una lista sin elementos.
    if len(lista) == 0:
        raise ValueError("La lista no puede estar vacía.")
    
    # Compruebo que todos los elementos sean numéricos
    for elemento in lista:
        if not isinstance(elemento, (int, float)) or isinstance(elemento, bool):
            raise ValueError("Todos los elementos de la lista deben ser números.")
    
    # Con reduce voy multiplicando todos los elementos hasta obtener un único resultado
    return reduce(lambda acumulado, numero: acumulado * numero, lista)


# Ejemplo de prueba
print(producto_total([2, 3, 4]))




# Ejercicio 23:
# Concatena una lista de palabras. Usa la función reduce().

from functools import reduce

def concatenar_palabras(lista_palabras):
    """ Función que concatena una lista de palabras usando reduce().

    Args:
        lista_palabras (list): Lista de cadenas de texto.

    Raises:
        ValueError: Si el argumento no es una lista.
        ValueError: Si la lista está vacía.
        ValueError: Si algún elemento de la lista no es una cadena de texto.

    Returns:
        str: La cadena resultante de la concatenación.
    """
    # Compruebo que el argumento recibido sea una lista
    if not isinstance(lista_palabras, list):
        raise ValueError("El argumento debe ser una lista.")
    #  Compruebo que la lista no esté vacía para evitar errores al intentar concatenar una lista sin elementos.
    if len(lista_palabras) == 0:
        raise ValueError("La lista no puede estar vacía.")
    
    # Compruebo que todos los elementos sean texto
    for palabra in lista_palabras:
        if not isinstance(palabra, str):
            raise ValueError("Todos los elementos de la lista deben ser cadenas de texto.")
    
    # Uso reduce para unir todas las palabras en un único string
    return reduce(lambda acumulado, palabra: acumulado + " " + palabra, lista_palabras)


# Ejemplo de prueba
print(concatenar_palabras(["Concatena", "palabras", "simplemente"]))



# Ejercicio 25:
# Crea una función que cuente el número de caracteres en una cadena de texto dada.

def contar_caracteres(texto):
    """ Función que cuenta el numero de caracteres de una cadena de texto

    Args:
        texto (string): Cadena de texto de la cual se desea contar los caracteres.

    Raises:
        ValueError: Si el valor introducido no es una cadena de texto.

    Returns:
        int: El número total de caracteres en la cadena de texto.
    """
    # Uso len() para obtener el número total de caracteres del texto
    if not isinstance(texto, str):
        raise ValueError("El valor introducido debe ser una cadena de texto.")
    
    return len(texto)


# Ejemplo de prueba
print(contar_caracteres("Conteo de caracteres en esta frase."))




# Ejercicio 26:
# Crea una función lambda que calcule el resto de la división entre dos números dados.

def calcular_resto(numero1, numero2):
    """ Función que calcula el resto de una división

    Args:
        numero1 (int, float): Dividendo.
        numero2 (int, float): Divisor.

    Raises:
        ValueError: Si el primer valor no es un número.
        ValueError: Si el segundo valor no es un número.
        ValueError: Si el segundo valor es cero.

    Returns:
        int, float: El resto de la división.
    """
    # Compruebo que ambos valores sean numéricos para evitar errores al intentar calcular el resto con valores no numéricos.
    if not isinstance(numero1, (int, float)) or isinstance(numero1, bool):
        raise ValueError("El primer valor debe ser un número.")
    
    if not isinstance(numero2, (int, float)) or isinstance(numero2, bool):
        raise ValueError("El segundo valor debe ser un número.")
    
    # Compruebo que el divisor no sea 0
    if numero2 == 0:
        raise ValueError("No se puede dividir entre cero.")
    
    resto = lambda a, b: a % b
    return resto(numero1, numero2)


# Ejemplo de prueba
print(calcular_resto(25, 10))




# Ejercicio 27:
# Crea una función que calcule el promedio de una lista de números.

def calcular_promedio(lista):
    """ Función que calcula el promedio de una lista de números

    Args:
        lista (list): Lista de números de la cual se desea calcular el promedio.

    Raises:
        ValueError: Si el argumento no es una lista.
        ValueError: Si la lista está vacía.
        ValueError: Si algún elemento de la lista no es un número.

    Returns:
        int, float: El promedio de los números en la lista.
    """
    #  Compruebo que el argumento recibido sea una lista

    if not isinstance(lista, list):
        raise ValueError("El argumento debe ser una lista.")
    
    # Compruebo que la lista no esté vacía para evitar errores al intentar calcular el promedio de una lista sin elementos.
    if len(lista) == 0:
        raise ValueError("La lista no puede estar vacía.")
    
    # Compruebo que todos los elementos sean numéricos
    for elemento in lista:
        if not isinstance(elemento, (int, float)) or isinstance(elemento, bool):
            raise ValueError("Todos los elementos de la lista deben ser números.")
    
    # El promedio se calcula dividiendo la suma total entre el número de elementos
    return sum(lista) / len(lista)


# Ejemplo de prueba
print(calcular_promedio([4, 6, 8]))




# Ejercicio 28:
# Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.

def primer_duplicado(lista):
    """ Función que busca y devuelve el primer elemento duplicado en una lista dada

    Args:
        lista (list): Lista en la cual se desea buscar duplicados.

    Raises:
        ValueError: Si el argumento no es una lista.
        ValueError: Si la lista está vacía.
        ValueError: Si algún elemento de la lista no es un número.

    Returns:
        _type_: El primer elemento duplicado en la lista, o None si no hay duplicados.
    """
    # Compruebo que el argumento recibido sea una lista
    if not isinstance(lista, list):
        raise ValueError("El argumento debe ser una lista.")
    
    # Compruebo que la lista no esté vacía
    if len(lista) == 0:
        raise ValueError("La lista no puede estar vacía.")
    
    # Uso un set para guardar los elementos que ya han aparecido
    vistos = set()
    
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    
    # Si no hay duplicados, devuelvo None
    return None


# Ejemplo de prueba
print(primer_duplicado([3, 7, 2, 7, 5 , 3]))
print(primer_duplicado(["en", "la", "lista", "no", "hay", "duplicados" ,"en"]))



# Ejercicio 29:
# Crea una función que convierta una variable en una cadena de texto
# y enmascare todos los caracteres con el carácter '#', excepto los últimos cuatro.

def enmascarar_variable(valor):
    """Función que enmascara una variable convirtiéndola a texto y reemplazando todos los caracteres por '#' excepto los últimos cuatro.

    Args:
        valor (cualquiera): puede ser cualquier tipo de dato, se convertirá a texto para su procesamiento.

    Returns:
        string: La cadena de texto enmascarada.
    """
    # Primero convierto el valor a texto para poder trabajar siempre igual
    texto = str(valor)
    
    # Si la longitud es menor o igual a 4, no enmascaro nada
    if len(texto) <= 4:
        return texto
    
    # Enmascaro todos los caracteres excepto los últimos 4
    return "#" * (len(texto) - 4) + texto[-4:]


# Ejemplo de prueba
print(enmascarar_variable("12345678"))



# Ejercicio 30:
# Crea una función que determine si dos palabras son anagramas,
# es decir, si están formadas por las mismas letras pero en diferente orden.

def son_anagramas(palabra1, palabra2):
    """ Funcion que determina si son anagramas

    Args:
        palabra1 (string): Primera palabra a comparar.
        palabra2 (string): Segunda palabra a comparar.

    Raises:
        ValueError: Si alguno de los argumentos no es una cadena de texto.

    Returns:
        bool: True si las palabras son anagramas, False en caso contrario.
    """
    # Compruebo que ambos argumentos sean cadenas de texto para evitar errores al intentar procesar valores no textuales.
    if not isinstance(palabra1, str) or not isinstance(palabra2, str):
        raise ValueError("Ambos valores deben ser cadenas de texto.")
    
    # Paso ambas palabras a minúsculas para que la comparación no dependa
    # de si el usuario escribe mayúsculas o minúsculas
    palabra1 = palabra1.lower().strip()
    palabra2 = palabra2.lower().strip()
    
    # Si son exactamente iguales, no las considero anagramas
    if palabra1 == palabra2:
        return False
    
    # Si las letras ordenadas coinciden, entonces son anagramas
    return sorted(palabra1) == sorted(palabra2)


# Ejemplo de prueba
print(son_anagramas("roma", "amor"))
print(son_anagramas("pizza", "queso"))



# Ejercicio 31:
# Crea una función que solicite al usuario ingresar una lista de nombres
# y luego solicite un nombre para buscar en esa lista.
# Si el nombre está en la lista, se imprime un mensaje indicando que fue encontrado,
# de lo contrario, se lanza una excepción.


# Defino una excepción personalizada para el caso de que el nombre no se encuentre en la lista
class NombreNoEncontradoError(Exception):
    pass


def buscar_nombre():
    """ Funcion que busca el nombre en la lista introducida por el usuario

    Raises:
        ValueError: Si alguno de los argumentos no es una cadena de texto.
        NombreNoEncontradoError: Si el nombre no se encuentra en la lista.
    """
    # Solicito al usuario que introduzca una lista de nombres separados por comas
    entrada = input("Introduce una lista de nombres separados por comas: ")
    
    # Separo los nombres por comas y elimino espacios sobrantes
    lista_nombres = [nombre.strip() for nombre in entrada.split(",") if nombre.strip() != ""]
    
    # Compruebo que se haya introducido al menos un nombre para evitar errores al intentar buscar en una lista vacía.
    if len(lista_nombres) == 0:
        raise ValueError("Debes introducir al menos un nombre.")
    
    # Solicito al usuario que introduzca el nombre que desea buscar y elimino espacios sobrantes
    nombre_buscado = input("Introduce el nombre que quieres buscar: ").strip()
    
    # Compruebo que se haya introducido un nombre para buscar para evitar errores al intentar buscar un nombre vacío.
    if nombre_buscado == "":
        raise ValueError("Debes introducir un nombre para buscar.")
    
    # Busco el nombre en la lista y manejo el caso de que no se encuentre lanzando una excepción.
    if nombre_buscado in lista_nombres:
        print(f"El nombre '{nombre_buscado}' fue encontrado en la lista.")
    else:
        raise NombreNoEncontradoError(f"El nombre '{nombre_buscado}' no se encuentra en la lista.")


try:
    buscar_nombre()
except NombreNoEncontradoError as error:
    print("Error:", error)
except ValueError as error:
    print("Error:", error)



# Ejercicio 32:
# Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre completo en la lista y devuelva el puesto del empleado
# si está en la lista, de lo contrario, devuelve un mensaje indicando
# que la persona no trabaja aquí.

def buscar_puesto(nombre_completo, empleados):
    """Función que busca el puesto de un empleado por su nombre completo.

    Args:
        nombre_completo (str): El nombre completo del empleado a buscar.
        empleados (list): La lista de empleados.

    Raises:
        ValueError: Si el nombre completo no es una cadena de texto.
        ValueError: Si la lista de empleados no es una lista.
        ValueError: Si un empleado no es un diccionario.
        ValueError: Si un empleado no tiene las claves 'nombre' o 'puesto'.

    Returns:
        str: El puesto del empleado si se encuentra, de lo contrario un mensaje indicando que no trabaja aquí.
    """
    # Compruebo que el nombre completo sea una cadena de texto para evitar errores al intentar procesar un valor no textual.
    if not isinstance(nombre_completo, str):
        raise ValueError("El nombre completo debe ser una cadena de texto.")
    # Compruebo que el segundo argumento sea una lista para evitar errores al intentar iterar sobre un valor no iterable.
    if not isinstance(empleados, list):
        raise ValueError("El segundo argumento debe ser una lista de empleados.")
    
    # Normalizo el nombre para que la comparación no dependa de mayúsculas
    # o espacios sobrantes
    nombre_completo = nombre_completo.strip().lower()
    
    for empleado in empleados:
        if not isinstance(empleado, dict):
            raise ValueError("Cada empleado debe estar representado por un diccionario.")
        
        if "nombre" not in empleado or "puesto" not in empleado:
            raise ValueError("Cada empleado debe tener las claves 'nombre' y 'puesto'.")
        
        if empleado["nombre"].strip().lower() == nombre_completo:
            return empleado["puesto"]
    
    return "La persona no trabaja aquí."


empleados = [
    {"nombre": "Ana López", "puesto": "Analista"},
    {"nombre": "Luis Pérez", "puesto": "Desarrollador"},
    {"nombre": "Marta Gómez", "puesto": "Diseñadora"}
]

print(buscar_puesto("Luis Pérez", empleados))
print(buscar_puesto("Carlos Ruiz", empleados))




# Ejercicio 33:
# Crea una función lambda que sume elementos correspondientes de dos listas dadas.

def sumar_listas(lista1, lista2):
    """Suma elementos correspondientes de dos listas dadas.

    Args:
        lista1 (list): La primera lista de números.
        lista2 (list): La segunda lista de números.

    Raises:
        ValueError: Si alguno de los argumentos no es una lista.
        ValueError: Si las listas tienen longitudes diferentes.
        ValueError: Si algún elemento no es un número.

    Returns:
        list: La lista con la suma de los elementos correspondientes.
    """
    # Compruebo que ambos argumentos sean listas para evitar errores al intentar iterar sobre valores no iterables.
    if not isinstance(lista1, list) or not isinstance(lista2, list):
        raise ValueError("Ambos argumentos deben ser listas.")
    # Compruebo que las listas tengan la misma longitud para evitar errores / que se corten las listas al hacer los sumatorios.
    if len(lista1) != len(lista2):
        raise ValueError("Las dos listas deben tener la misma longitud.")
    
    # Compruebo que todos los valores puedan sumarse
    for elemento in lista1 + lista2:
        if not isinstance(elemento, (int, float)) or isinstance(elemento, bool):
            raise ValueError("Todos los elementos de ambas listas deben ser números.")
    
    # La lambda suma los elementos correspondientes de ambas listas
    suma = lambda a, b: a + b
    return list(map(suma, lista1, lista2))


# Ejemplo de prueba
print(sumar_listas([1, 2, 3], [4, 5, 6]))




# Ejercicio 34:
# Crea la clase Arbol, define un árbol genérico con un tronco y ramas como atributos.
# Los métodos disponibles son:
# crecer_tronco, nueva_rama, crecer_ramas, quitar_rama e info_arbol.

class Arbol:
    def __init__(self):
        # Inicializo el árbol con un tronco de longitud 1
        # y una lista vacía de ramas
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        # Funcion de aumento la longitud del tronco en 1
        self.tronco += 1

    def nueva_rama(self):
        # Agrego una nueva rama con longitud inicial de 1 a la lista de ramas
        self.ramas.append(1)

    def crecer_ramas(self):
        # Recorro todas las ramas y aumento su longitud en 1
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        # Verifico que la posición sea un número entero para evitar errores al intentar usar un índice no numérico.
        if not isinstance(posicion, int):
            raise ValueError("La posición debe ser un número entero.")
        
        # Verifico que la posición esté dentro del rango de la lista de ramas para evitar errores al intentar acceder a una posición inexistente.
        if posicion < 0 or posicion >= len(self.ramas):
            raise ValueError("La posición indicada no existe en la lista de ramas.")
        
        # Quito la rama en la posición indicada de la lista de ramas
        self.ramas.pop(posicion)

    def info_arbol(self):
        # Devuelvo un diccionario con la información del árbol, incluyendo la longitud del tronco, el número de ramas y la longitud de cada rama.
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas
        }

# Ejemplo de prueba
# Creo un árbol, hago crecer el tronco, agrego ramas, hago crecer las ramas, quito una rama y muestro la información del árbol.
arbol = Arbol()
arbol.crecer_tronco()
arbol.nueva_rama()
arbol.nueva_rama()
arbol.nueva_rama()
arbol.crecer_ramas()
arbol.quitar_rama(2)

print(arbol.info_arbol())




# Ejercicio 36:
# Crea la clase UsuarioBanco, representa a un usuario de un banco con su nombre,
# saldo y si tiene o no cuenta corriente.
# Proporciona métodos para realizar operaciones como retirar dinero,
# transferir dinero desde otro usuario y agregar dinero al saldo.

class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        # Verifico que el nombre sea una cadena de texto no vacía para evitar errores al intentar procesar un valor no textual o vacío.
        if not isinstance(nombre, str) or nombre.strip() == "":
            raise ValueError("El nombre debe ser una cadena de texto no vacía.")
        
        # Verifico que el saldo sea un número para evitar errores al intentar realizar operaciones con un valor no numérico.
        if not isinstance(saldo, (int, float)) or isinstance(saldo, bool):
            raise ValueError("El saldo debe ser un número.")
        
        # Verifico que el valor de cuenta_corriente sea un booleano para evitar errores al intentar procesar un valor no booleano.
        if not isinstance(cuenta_corriente, bool):
            raise ValueError("El valor de cuenta_corriente debe ser True o False.")
        
        # Inicializo el usuario con su nombre, saldo y estado de cuenta corriente
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        # Verifico que la cantidad a retirar sea un número para evitar errores al intentar realizar operaciones con un valor no numérico.
        if not isinstance(cantidad, (int, float)) or isinstance(cantidad, bool):
            raise ValueError("La cantidad a retirar debe ser numérica.")
        
        # Verifico que la cantidad a retirar sea mayor que 0 para evitar errores al intentar realizar operaciones con cantidades no positivas.
        if cantidad <= 0:
            raise ValueError("La cantidad a retirar debe ser mayor que 0.")
        
        # Verifico que el usuario tenga saldo suficiente para retirar la cantidad indicada para evitar que el saldo quede negativo.
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene saldo suficiente para retirar esa cantidad.")
        
        # Resto la cantidad indicada al saldo del usuario
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        # Verifico que el destinatario de la transferencia sea una instancia de UsuarioBanco para evitar errores al intentar transferir a un destinatario no válido.
        if not isinstance(otro_usuario, UsuarioBanco):
            raise ValueError("El destinatario debe ser un usuario del banco.")
        
        # Verifico que la cantidad a transferir sea un número para evitar errores al intentar realizar operaciones con un valor no numérico.
        if not isinstance(cantidad, (int, float)) or isinstance(cantidad, bool):
            raise ValueError("La cantidad a transferir debe ser numérica.")
        
        # Verifico que la cantidad a transferir sea mayor que 0 para evitar errores al intentar realizar operaciones con cantidades no positivas.
        if cantidad <= 0:
            raise ValueError("La cantidad a transferir debe ser mayor que 0.")
        
        # Verifico que el usuario tenga saldo suficiente para transferir la cantidad indicada para evitar que el saldo quede negativo.
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene saldo suficiente para transferir esa cantidad.")
        
        # Resto el dinero al usuario actual y se lo sumo al otro usuario
        self.saldo -= cantidad
        otro_usuario.saldo += cantidad

    def agregar_dinero(self, cantidad):
        # Verifico que la cantidad a agregar sea un número para evitar errores al intentar realizar operaciones con un valor no numérico.
        if not isinstance(cantidad, (int, float)) or isinstance(cantidad, bool):
            raise ValueError("La cantidad a agregar debe ser numérica.")
        
        # Verifico que la cantidad a agregar sea mayor que 0 para evitar errores al intentar realizar operaciones con cantidades no positivas.
        if cantidad <= 0:
            raise ValueError("La cantidad a agregar debe ser mayor que 0.")
        
        # Sumo la cantidad indicada al saldo del usuario
        self.saldo += cantidad

# Ejemplo de prueba
# Creo dos usuarios, realizo operaciones de agregar dinero, transferir dinero y retirar dinero, y muestro el saldo de ambos usuarios.
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

alicia.agregar_dinero(20)
alicia.transferir_dinero(bob, 50)
bob.retirar_dinero(50)

print("Saldo de Alicia:", alicia.saldo)
print("Saldo de Bob:", bob.saldo)




# Ejercicio 37:
# Crea una función llamada procesar_texto que procesa un texto según la opción especificada:
# contar_palabras, reemplazar_palabras, eliminar_palabra.

def contar_palabras(texto):
    """ Función que cuenta cuántas veces aparece cada palabra en un texto dado.

    Args:
        texto (string): El texto a procesar.

    Raises:
        ValueError: Si el texto no es una cadena de texto.

    Returns:
        dict: Un diccionario con las palabras como claves y sus frecuencias como valores.
    """
    # Verifico que el argumento sea una cadena de texto para evitar errores al intentar procesar un valor no textual.
    if not isinstance(texto, str):
        raise ValueError("El texto debe ser una cadena de texto.")
    
    palabras = texto.split()
    resultado = {}
    
    # Recorro cada palabra y cuento cuántas veces aparece
    for palabra in palabras:
        palabra = palabra.lower()
        
        if palabra in resultado:
            resultado[palabra] += 1
        else:
            resultado[palabra] = 1
    
    return resultado


def reemplazar_palabras(texto, palabra_original, palabra_nueva):

    """ Función que reemplaza una palabra por otra en un texto dado.

    Args:
        texto (string): El texto a procesar.
        palabra_original (string): La palabra a reemplazar.
        palabra_nueva (string): La palabra con la que reemplazar.

    Raises:
        ValueError: Si el texto no es una cadena de texto.
        ValueError: Si las palabras no son cadenas de texto.

    Returns:
        string: El texto con la palabra reemplazada.
    """
    if not isinstance(texto, str):
        raise ValueError("El texto debe ser una cadena de texto.")
    
    if not isinstance(palabra_original, str) or not isinstance(palabra_nueva, str):
        raise ValueError("Las palabras a reemplazar deben ser cadenas de texto.")
    
    return texto.replace(palabra_original, palabra_nueva)


def eliminar_palabra(texto, palabra):
    """ Función que elimina una palabra de un texto dado.

    Args:
        texto (string): El texto a procesar.
        palabra (string): La palabra a eliminar.

    Raises:
        ValueError: Si el texto no es una cadena de texto.
        ValueError: Si la palabra no es una cadena de texto.

    Returns:
        string: El texto con la palabra eliminada.
    """
    if not isinstance(texto, str):
        raise ValueError("El texto debe ser una cadena de texto.")
    
    if not isinstance(palabra, str):
        raise ValueError("La palabra a eliminar debe ser una cadena de texto.")
    
    palabras = texto.split()
    
    # Creo una nueva lista sin la palabra que quiero eliminar
    palabras_filtradas = [p for p in palabras if p != palabra]
    
    return " ".join(palabras_filtradas)


def procesar_texto(texto, opcion, *args):

    """función que procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras, eliminar_palabra.

    Raises:
        ValueError: Si el texto no es una cadena de texto.
        ValueError: Si la opción no es una cadena de texto.
        ValueError: Si la opción no es válida.
        ValueError: Si los argumentos para reemplazar o eliminar no son válidos.

    Returns:
        _type_: El resultado del procesamiento del texto.
    """
    if not isinstance(texto, str):
        raise ValueError("El texto debe ser una cadena de texto.")
    
    if not isinstance(opcion, str):
        raise ValueError("La opción debe ser una cadena de texto.")
    
    # Dependiendo de la opción elegida, llamo a la función correspondiente para procesar el texto.
    if opcion == "contar":
        return contar_palabras(texto)
    
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("Para reemplazar debes indicar palabra_original y palabra_nueva.")
        
        return reemplazar_palabras(texto, args[0], args[1])
    
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("Para eliminar debes indicar una palabra.")
        
        return eliminar_palabra(texto, args[0])
    
    else:
        raise ValueError("La opción debe ser 'contar', 'reemplazar' o 'eliminar'.")
    
# Ejemplo de prueba
# Defino un texto de prueba y aplico las tres opciones de procesamiento para contar palabras, reemplazar una palabra y eliminar una palabra.

texto = "Python es un lenguaje de programación. Python es fácil de aprender y muy versátil."

print(procesar_texto(texto, "contar"))
print(procesar_texto(texto, "reemplazar", "Python", "Java"))
print(procesar_texto(texto, "eliminar", "es"))



# Ejercicio 38:
# Genera un programa que nos diga si es de noche, de día o tarde
# según la hora proporcionada por el usuario.

# Para determinar si es de noche, día o tarde, se puede usar la función input() para solicitar al usuario que ingrese la hora en formato de 0 a 23.
#  Luego, se pueden usar condicionales para clasificar la hora en las categorías correspondientes.
try:
    hora = int(input("Introduce la hora en formato de 0 a 23: "))

    # Compruebo que la hora esté dentro de un rango válido
    if hora < 0 or hora > 23:
        raise ValueError("La hora debe estar entre 0 y 23.")
    # Clasifico la hora en noche, día o tarde según el rango en el que se encuentre.
    if 0 <= hora <= 5 or 21 <= hora <= 23:
        print("Es de noche.")
    elif 6 <= hora <= 11:
        print("Es de día.")
    else:
        print("Es de tarde.")

except ValueError as error:
    print("Error:", error)




# Ejercicio 39:
# Escribe un programa que determine qué calificación en texto
# tiene un alumno en base a su calificación numérica.

""" Función que determina la calificación en texto de un alumno según su calificación numérica.

    Raises:
        ValueError: Si la calificación introducida no es un número o no está dentro del rango de 0 a 100.
"""
try:
    # Solicito al usuario que introduzca la calificación del alumno como un número entre 0 y 100.
    nota = float(input("Introduce la calificación del alumno (0 a 100): "))

    # Compruebo que la nota esté dentro del rango válido
    if nota < 0 or nota > 100:
        raise ValueError("La calificación debe estar entre 0 y 100.")

    if 0 <= nota <= 69:
        print("La calificación es: insuficiente")
    elif 70 <= nota <= 79:
        print("La calificación es: bien")
    elif 80 <= nota <= 89:
        print("La calificación es: muy bien")
    else:
        print("La calificación es: excelente")

except ValueError as error:
    print("Error:", error)




# Ejercicio 40:
# Escribe una función que tome dos parámetros: figura (una cadena que puede ser
# "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos
# necesarios para calcular el área de la figura).

import math

def calcular_area(figura, datos):

    """ Función que calcula el área de una figura dada su forma y los datos necesarios.

    Raises:
        ValueError: Si el primer argumento no es una cadena de texto.
        ValueError: Si el segundo argumento no es una tupla.
        ValueError: Si la figura no es válida.
        ValueError: Si los datos proporcionados no son válidos para la figura especificada.
        ValueError: Si los datos necesarios para calcular el área no se han proporcionado.
        ValueError: Si los datos proporcionados no son numéricos.
        ValueError: Si los datos proporcionados no son mayores que 0.
    
     int , float: El área de la figura.   
    """
    # Verifico que el primer argumento sea una cadena de texto para evitar errores al intentar procesar un valor no textual.
    if not isinstance(figura, str):
        raise ValueError("La figura debe ser una cadena de texto.")
    
    # Verifico que el segundo argumento sea una tupla para evitar errores al intentar procesar un valor no tupla.
    if not isinstance(datos, tuple):
        raise ValueError("Los datos deben proporcionarse en una tupla.")
    
    figura = figura.lower().strip()

    # Dependiendo de la figura indicada, verifico que se hayan proporcionado los datos necesarios y que sean válidos para calcular el área, y luego realizo el cálculo correspondiente. 
    if figura == "rectangulo":
        if len(datos) != 2:
            raise ValueError("El rectángulo necesita base y altura.")
        
        base, altura = datos
        
        if not isinstance(base, (int, float)) or isinstance(base, bool):
            raise ValueError("La base debe ser numérica.")
        if not isinstance(altura, (int, float)) or isinstance(altura, bool):
            raise ValueError("La altura debe ser numérica.")
        if base <= 0 or altura <= 0:
            raise ValueError("La base y la altura deben ser mayores que 0.")
        
        return base * altura

    elif figura == "circulo":
        if len(datos) != 1:
            raise ValueError("El círculo necesita solo el radio.")
        
        (radio,) = datos
        
        if not isinstance(radio, (int, float)) or isinstance(radio, bool):
            raise ValueError("El radio debe ser numérico.")
        if radio <= 0:
            raise ValueError("El radio debe ser mayor que 0.")
        
        return math.pi * radio ** 2

    elif figura == "triangulo":
        if len(datos) != 2:
            raise ValueError("El triángulo necesita base y altura.")
        
        base, altura = datos
        
        if not isinstance(base, (int, float)) or isinstance(base, bool):
            raise ValueError("La base debe ser numérica.")
        if not isinstance(altura, (int, float)) or isinstance(altura, bool):
            raise ValueError("La altura debe ser numérica.")
        if base <= 0 or altura <= 0:
            raise ValueError("La base y la altura deben ser mayores que 0.")
        
        return (base * altura) / 2

    else:
        raise ValueError("La figura debe ser 'rectangulo', 'circulo' o 'triangulo'.")


# Ejemplo de prueba
print(calcular_area("rectangulo", (5, 3)))
print(calcular_area("circulo", (4,)))
print(calcular_area("triangulo", (6, 2)))




# Ejercicio 41:
# Programa que calcula el precio final de una compra aplicando un cupón de descuento.

"""Función que calcula el precio final de una compra aplicando un cupón de descuento.

    Raises:
        ValueError: Si el precio original no es un número o es negativo.
        ValueError: Si la respuesta sobre tener un cupón no es 'si' o 'no'.
        ValueError: Si el valor del cupón no es un número o no es mayor que 0.

    Returns:
        float: El precio final de la compra después de aplicar el descuento.
      
"""
try:
    # Solicito al usuario que introduzca el precio original del artículo como un número.
    precio_original = float(input("Introduce el precio original del artículo: "))

    if precio_original < 0:
        raise ValueError("El precio no puede ser negativo.")
    # Pregunto al usuario si tiene un cupón de descuento y normalizo la respuesta para que no dependa de mayúsculas o espacios sobrantes.
    tiene_cupon = input("¿Tienes cupón de descuento? (si/no): ").strip().lower()
    # Si el usuario tiene un cupón, solicito el valor del cupón como un número y lo resto al precio original para obtener el precio final.
    if tiene_cupon == "si":
        descuento = float(input("Introduce el valor del cupón: "))

        # Compruebo que el descuento sea válido
        if descuento <= 0:
            raise ValueError("El valor del cupón debe ser mayor que 0.")

        precio_final = precio_original - descuento

        # Si el descuento supera el precio, dejo el resultado en 0
        if precio_final < 0:
            precio_final = 0

    elif tiene_cupon == "no":
        precio_final = precio_original

    else:
        raise ValueError("Debes responder 'si' o 'no'.")
    # Imprimo el precio final de la compra con dos decimales.
    print(f"El precio final de la compra es: {precio_final:.2f} €")

# Manejo de excepciones para capturar errores en la entrada de datos y mostrar mensajes de error adecuados.
except ValueError as error:
    print("Error:", error)