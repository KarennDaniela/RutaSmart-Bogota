
# RutaSmart Bogota
# Red simplificada de TransMilenio

RUTAS_BUSES = {
    "G12": "Portal Sur",
    "B12": "Portal Norte",
    "J74": "Universidades",
    "B74": "Portal Norte",
    "1-O": "Portal El Dorado",
    "1-C": "Universidades"
}

# Estaciones seleccionadas y tiempos simulados
SERVICIOS = [
    (
        "G12",
        ["Portal Norte", "Calle 100", "7 de Agosto",
         "Ricaurte", "General Santander", "Portal Sur"],
        [12, 15, 12, 10, 10]
    ),
    (
        "B12",
        ["Portal Sur", "General Santander", "Ricaurte",
         "7 de Agosto", "Calle 100", "Portal Norte"],
        [10, 10, 12, 15, 12]
    ),
    (
        "J74",
        ["Portal Norte", "Calle 146", "Virrey",
         "Calle 57", "Calle 26", "Universidades"],
        [8, 14, 10, 9, 5]
    ),
    (
        "B74",
        ["Universidades", "Calle 26", "Calle 57",
         "Virrey", "Calle 146", "Portal Norte"],
        [5, 9, 10, 14, 8]
    ),
    (
        "1-O",
        ["Universidades", "Centro Memoria",
         "Concejo de Bogota", "Ciudad Universitaria",
         "Modelia", "Portal El Dorado"],
        [6, 4, 4, 15, 8]
    ),
    (
        "1-C",
        ["Portal El Dorado", "Modelia",
         "Ciudad Universitaria", "Concejo de Bogota",
         "Centro Memoria", "Universidades"],
        [8, 15, 4, 4, 6]
    )
]

ESTACIONES = sorted({
    estacion
    for bus, estaciones, tiempos in SERVICIOS
    for estacion in estaciones
})

CONEXIONES = []

for bus, estaciones, tiempos in SERVICIOS:

    for i in range(len(estaciones) - 1):

        CONEXIONES.append((
            estaciones[i],
            estaciones[i + 1],
            tiempos[i],
            bus,
            0
        ))

ESTACIONES_CONGESTIONADAS = [
    "Calle 100",
    "Calle 26",
    "Ricaurte",
    "Universidades"
]

ESTACIONES_CERRADAS = [
    "Calle 26"
]
