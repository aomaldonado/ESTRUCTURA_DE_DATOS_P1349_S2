import time

def busqueda_binaria(lista, elemento_buscado):
    izquierda = 0
    derecha = len(lista) - 1
    intentos = 0

    while izquierda <= derecha:
        intentos += 1
        mitad = (izquierda + derecha) // 2
        valor_mitad = lista[mitad]

        if valor_mitad == elemento_buscado:
            return mitad, intentos
        elif valor_mitad > elemento_buscado:
            derecha = mitad - 1
        else:
            izquierda = mitad + 1

    return -1, intentos


def busqueda_lineal(lista, elemento_buscado):
    intentos = 0
    for indice, valor in enumerate(lista):
        intentos += 1
        
        if intentos <= 5 or valor == elemento_buscado:
            pass # Suprimimos los prints intermedios para no afectar la medición de tiempo real
            
        if valor == elemento_buscado:
            return indice, intentos  
            
    return -1, intentos  


# 1. Crear el vector del 1 al 1_000_000
datos = list(range(1, 1000001))

# 2. Pedir un número al usuario
try:
    numero_a_buscar = int(input("Ingrese el número que desea buscar (entre 1 y 1,000,000): "))
    
    # --- BÚSQUEDA SECUENCIAL ---
    print(f"\n[1] Iniciando Búsqueda Secuencial para: {numero_a_buscar}...")
    inicio_secuencial = time.perf_counter()
    res_lineal, int_lineal = busqueda_lineal(datos, numero_a_buscar)
    fin_secuencial = time.perf_counter()
    tiempo_secuencial = fin_secuencial - inicio_secuencial
    
    if res_lineal != -1:
        print(f"Resultado: Encontrado en el índice {res_lineal}. Intentos: {int_lineal}")
        print(f"Tiempo de ejecución: {tiempo_secuencial:.6f} segundos")
    else:
        print(f"No existe. Intentos: {int_lineal}")

    print("-" * 60)

    # --- BÚSQUEDA BINARIA ---
    print(f"[2] Iniciando Búsqueda Binaria para: {numero_a_buscar}...")
    inicio_binaria = time.perf_counter()
    res_binaria, int_binaria = busqueda_binaria(datos, numero_a_buscar)
    fin_binaria = time.perf_counter()
    tiempo_binaria = fin_binaria - inicio_binaria
    
    if res_binaria != -1:
        print(f"Resultado: Encontrado en el índice {res_binaria}. Intentos: {int_binaria}")
        print(f"Tiempo de ejecución: {tiempo_binaria:.6f} segundos")
    else:
        print(f"No existe. Intentos: {int_binaria}")
        
    # --- COMPARATIVA ---
    print("\n" + "="*60)
    print(" CONCLUSIÓN DE LA COMPARATIVA ")
    print("="*60)
    print(f"-> Búsqueda Secuencial : {tiempo_secuencial:.6f} seg ({int_lineal:,} iteraciones)")
    print(f"-> Búsqueda Binaria    : {tiempo_binaria:.6f} seg ({int_binaria} iteraciones)")
    
    if tiempo_binaria > 0:
        print(f"¡La Búsqueda Binaria fue aproximadamente {tiempo_secuencial / tiempo_binaria:,.0f} veces más rápida en tiempo!")

except ValueError:
    print("Por favor, ingrese un número entero válido.")