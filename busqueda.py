
import heapq

from base_conocimiento import ESTACIONES, CONEXIONES, RUTAS_BUSES

from reglas import (
    estacion_disponible,
    calcular_tiempo,
    calcular_transbordo,
    calcular_costo
)


# Construir la red de transporte
def construir_grafo():
    grafo = {estacion: [] for estacion in ESTACIONES}

    for origen, destino, tiempo, linea, metros in CONEXIONES:
        grafo[origen].append((destino, tiempo, linea, metros))
        

    return grafo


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


# Algoritmo de busqueda de costo uniforme
def buscar_ruta(origen, destino, preferencia="tiempo",
                hora_pico=False, cierre=False):

    grafo = construir_grafo()

    if origen not in grafo or destino not in grafo:
        return None

    if not estacion_disponible(origen, cierre):
        return None

    if not estacion_disponible(destino, cierre):
        return None

    cola = []
    contador = 0
    visitados = set()

    heapq.heappush(
        cola,
        ((0, 0, 0), contador, origen, [origen],
         0, 0, 0, None, [])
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

        # Explorar estaciones conectadas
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

            nuevo_costo = calcular_costo(
                nuevo_tiempo,
                nuevos_transbordos,
                nuevos_metros,
                preferencia
            )

            nuevos_tramos = tramos + [(actual, vecino, linea)]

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
