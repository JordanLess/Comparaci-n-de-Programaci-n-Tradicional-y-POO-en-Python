def leer_temperaturas_dia(n_dias=7):
    """
    Lee n_dias temperaturas desde la entrada estándar.
    Devuelve una lista de floats con longitud n_dias.
    """
    temperaturas = []  # lista donde se guardarán las temperaturas
    # Recorremos los días desde 1 hasta n_dias inclusive
    for i in range(1, n_dias + 1):
        # Bucle que repite la petición hasta que la entrada sea válida
        while True:
            # Pedimos la entrada al usuario; f-string inserta el número de día
            entrada = input(f"Ingrese la temperatura del día {i} (ej: 23.5): ").strip()
            try:
                # Intentamos convertir la entrada a float (acepta decimales)
                temp = float(entrada)
                temperaturas.append(temp)  # añadimos la temperatura a la lista
                break  # entrada válida: salimos del while y pasamos al siguiente día
            except ValueError:
                # Si la conversión falla (texto no numérico), informamos y repetimos
                print("Entrada inválida. Por favor ingrese un número (ej: 20 o 20.5).")
    return temperaturas  # devolvemos la lista completa de temperaturas


def calcular_promedio(tem_list):
    """
    Calcula el promedio de una lista de números.
    Si la lista está vacía devuelve None.
    """
    if not tem_list:
        # Verificamos lista vacía: no es posible calcular promedio
        return None
    suma = 0.0  # inicializamos acumulador en float
    # Sumamos elemento por elemento (estilo explícito y claro)
    for t in tem_list:
        suma += t
    # Dividimos la suma total por la cantidad de elementos para obtener el promedio
    promedio = suma / len(tem_list)
    return promedio  # retornamos el promedio calculado


def mostrar_resultados(tem_list, promedio):
    """
    Muestra las temperaturas y el promedio con formato.
    """
    print("\nTemperaturas ingresadas:")  # encabezado con línea en blanco
    # Enumeramos la lista para mostrar día y temperatura (índice inicia en 1)
    for idx, t in enumerate(tem_list, start=1):
        print(f"  Día {idx}: {t}")
    # Si el promedio es None (lista vacía), mostramos mensaje adecuado
    if promedio is None:
        print("No se pudo calcular el promedio (lista vacía).")
    else:
        # Mostramos el promedio formateado a 2 decimales
        print(f"\nPromedio semanal: {promedio:.2f}")


def main():
    """
    Función principal que organiza el flujo del programa.
    """
    # Mensaje inicial que explica qué hace el programa
    print("Cálculo de promedio semanal de temperaturas (programación tradicional).")
    # Número de días a solicitar; cámbialo si quieres otro periodo
    NUM_DIAS = 7

    # Llamamos a la función que lee las temperaturas (entrada del usuario)
    temperaturas = leer_temperaturas_dia(NUM_DIAS)

    # Calculamos el promedio con la función correspondiente (separación de responsabilidades)
    promedio = calcular_promedio(temperaturas)

    # Mostramos resultados por pantalla (lista de temperaturas y promedio)
    mostrar_resultados(temperaturas, promedio)


# Esta comprobación hace que main() se ejecute sólo cuando el archivo se ejecuta directamente.
# Si se importa este archivo como módulo en otro script, main() no se ejecutará automáticamente.
if __name__ == "__main__":
    main()
