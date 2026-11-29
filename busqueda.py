
import heapq
from collections import deque

from base_conocimiento import (
    ESTACIONES,
    CONEXIONES,
    RUTAS_BUSES
)

from reglas import (
    estacion_disponible,
    calcular_tiempo,
    calcular_transbordo,
    calcular_costo
)


# Construir el grafo dirigido
def construir_grafo():
    grafo = {estacion: [] for estacion in ESTACIONES}

    for origen, destino, tiempo, linea, metros in CONEXIONES:
        grafo[origen].append(
            (destino, tiempo, linea, metros)
        )

    return grafo


# Calcular el minimo de conexiones hasta el destino
def calcular_heuristica(grafo, destino):

    inverso = {estacion: [] for estacion in grafo}

    for origen in grafo:
        for vecino, tiempo, linea, metros in grafo[origen]:
            inverso[vecino].append(origen)

    distancias = {destino: 0}
    cola = deque([destino])

    while cola:

        actual = cola.popleft()

        for vecino in inverso[actual]:

            if vecino not in distancias:
                distancias[vecino] = distancias[actual] + 1
                cola.append(vecino)

    menor_tiempo = min(
        conexion[2] for conexion in CONEXIONES
    )

    return {
        estacion: distancias.get(estacion, 0) * menor_tiempo
        for estacion in grafo
    }


# Organizar las instrucciones del recorrido
def generar_instrucciones(tramos):

    instrucciones = []

    for origen, destino, bus in tramos:

        if instrucciones and instrucciones[-1]["bus"] == bus:
            instrucciones[-1]["destino"] = destino

        else:
            instrucciones.append({
                "bus": bus,
                "nombre": RUTAS_BUSES[bus],
                "origen": origen,
                "destino": destino
            })

    return instrucciones


# Algoritmo de busqueda informada A*
def buscar_ruta(origen, destino, preferencia="tiempo",
                hora_pico=False, cierre=False):

    grafo = construir_grafo()

    if origen not in grafo or destino not in grafo:
        return None

    if not estacion_disponible(origen, cierre):
        return None

    if not estacion_disponible(destino, cierre):
        return None

    heuristica = calcular_heuristica(grafo, destino)

    cola = []
    contador = 0
    visitados = set()

    # Funcion de evaluacion: f(n) = g(n) + h(n)
    def prioridad(estacion, tiempo, transbordos, metros):

        costo = calcular_costo(
            tiempo, transbordos, metros, preferencia
        )

        estimacion = heuristica[estacion]

        if preferencia == "transbordos":
            return (
                costo[0],
                costo[1] + estimacion,
                costo[2]
            )

        return (
            costo[0] + estimacion,
            costo[1],
            costo[2]
        )

    heapq.heappush(
        cola,
        (
            prioridad(origen, 0, 0, 0),
            contador,
            origen,
            [origen],
            0, 0, 0, None, []
        )
    )

    while cola:

        (costo, _, actual, ruta, tiempo,
         transbordos, metros, linea_actual,
         tramos) = heapq.heappop(cola)

        estado = (actual, linea_actual)

        if estado in visitados:
            continue

        visitados.add(estado)

        # Verificar si llegamos al destino
        if actual == destino:

            return {
                "ruta": ruta,
                "tiempo": tiempo,
                "transbordos": transbordos,
                "metros": metros,
                "instrucciones": generar_instrucciones(tramos)
            }

        # Explorar las conexiones disponibles
        for vecino, minutos, linea, distancia in grafo[actual]:

            if not estacion_disponible(vecino, cierre):
                continue

            if (vecino, linea) in visitados:
                continue

            nuevo_tiempo = tiempo + calcular_tiempo(
                actual, vecino, minutos, hora_pico
            )

            nuevos_transbordos = transbordos + calcular_transbordo(
                linea_actual, linea
            )

            nuevos_metros = metros + distancia

            nuevo_costo = prioridad(
                vecino,
                nuevo_tiempo,
                nuevos_transbordos,
                nuevos_metros
            )

            nuevos_tramos = tramos + [
                (actual, vecino, linea)
            ]

            contador += 1

            heapq.heappush(
                cola,
                (
                    nuevo_costo,
                    contador,
                    vecino,
                    ruta + [vecino],
                    nuevo_tiempo,
                    nuevos_transbordos,
                    nuevos_metros,
                    linea,
                    nuevos_tramos
                )
            )

    return None
