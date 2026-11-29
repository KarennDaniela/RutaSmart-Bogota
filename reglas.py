
from base_conocimiento import (
    ESTACIONES_CONGESTIONADAS,
    ESTACIONES_CERRADAS
)


# Regla 1: verificar si una estacion esta disponible
def estacion_disponible(estacion, cierre):
    if cierre and estacion in ESTACIONES_CERRADAS:
        return False
    return True


# Regla 2: aumentar el tiempo durante la hora pico
def calcular_tiempo(origen, destino, tiempo, hora_pico):
    if hora_pico:
        if (origen in ESTACIONES_CONGESTIONADAS or
                destino in ESTACIONES_CONGESTIONADAS):
            return tiempo + 5

    return tiempo


# Regla 3: detectar un transbordo
def calcular_transbordo(linea_actual, linea_nueva):
    if linea_actual is not None:
        if linea_actual != linea_nueva:
            return 1
    return 0


# Regla 4: calcular el costo segun la preferencia
def calcular_costo(tiempo, transbordos, metros, preferencia):

    if preferencia == "transbordos":
        return (transbordos, tiempo, metros)

    return (tiempo, transbordos, metros)
