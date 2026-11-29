
# RutaSmart Bogotá

## Descripción del proyecto

RutaSmart Bogotá es un sistema inteligente desarrollado
en Python que permite encontrar rutas dentro de una
representación simplificada del sistema de transporte
masivo de Bogotá.

El sistema utiliza una base de conocimiento, reglas
lógicas y un algoritmo de búsqueda de costo uniforme
para recomendar recorridos según las preferencias
del usuario y las condiciones del transporte.

## Objetivo

Desarrollar un sistema inteligente que permita encontrar
la mejor ruta entre dos estaciones, teniendo en cuenta
el tiempo de viaje, la cantidad de transbordos y las
condiciones que pueden afectar el recorrido.

## Funcionalidades

- Selección de estaciones de origen y destino.
- Búsqueda de la ruta de menor tiempo.
- Búsqueda de la ruta con menos transbordos.
- Simulación de congestión en hora pico.
- Simulación de cierre de estaciones.
- Identificación de los buses que se deben tomar.
- Identificación de las estaciones de transbordo.
- Interfaz gráfica interactiva.
- Validación de los datos ingresados.
- Intercambio rápido entre las estaciones de origen y destino.
- Restablecimiento de las consultas y limpieza de resultados.
- Pruebas automatizadas del algoritmo de búsqueda.

## Tecnologías utilizadas

- Python.
- Tkinter.
- Visual Studio Code.
- Git.
- GitHub.

## Estructura del proyecto

| Archivo | Descripción |
|---|---|
| main.py | Archivo principal para ejecutar la aplicación. |
| interfaz.py | Diseño y funcionamiento de la interfaz gráfica. |
| base_conocimiento.py | Almacena las estaciones, rutas y conexiones. |
| reglas.py | Contiene las reglas lógicas del sistema. |
| busqueda.py | Implementa el algoritmo de búsqueda. |
| README.md | Documentación e instrucciones del proyecto. |
| test_busqueda.py | Pruebas unitarias automatizadas del sistema. |

## Base de conocimiento

La base de conocimiento contiene información sobre
las estaciones, los servicios de transporte, las
conexiones disponibles y los tiempos estimados
de cada recorrido.

También incluye estaciones congestionadas y estaciones
cerradas para simular diferentes condiciones de movilidad.

## Reglas lógicas

El sistema aplica las siguientes reglas:

1. Si una estación está cerrada, se excluye del recorrido.
2. Si existe congestión durante la hora pico, se agregan
   cinco minutos al tramo afectado.
3. Si el usuario cambia de bus, se contabiliza un transbordo.
4. Si el usuario selecciona menor tiempo de viaje,
   se prioriza el recorrido más rápido.
5. Si el usuario selecciona menos transbordos,
   se prioriza el recorrido con menos cambios de bus.

## Algoritmo utilizado

El sistema utiliza el algoritmo de búsqueda informada
A* (A estrella), que permite encontrar la mejor ruta
mediante una función de evaluación:

f(n) = g(n) + h(n)

- g(n): costo acumulado del recorrido.
- h(n): estimación del costo restante hasta el destino.
- f(n): costo estimado utilizado para priorizar la búsqueda.

La heurística se calcula multiplicando el número mínimo
de conexiones restantes por el menor tiempo de conexión
de la red de transporte.

El algoritmo tiene en cuenta las preferencias del usuario,
la congestión en hora pico y el cierre de estaciones.

Para su implementación se utilizan las bibliotecas heapq
y collections de Python.

Las cinco pruebas automatizadas fueron ejecutadas
nuevamente después de implementar A*, obteniendo
resultados exitosos en todos los casos.


## Requisitos de ejecución

- Tener Python 3 instalado.
- Contar con Tkinter.
- No requiere instalar librerías externas.

## Instrucciones de ejecución

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Abrir una terminal.
4. Ejecutar el siguiente comando:

   ```bash
   python main.py
   ```

5. Seleccionar la estación de origen y destino.
6. Seleccionar la preferencia de viaje.
7. Activar las condiciones de simulación si se desea.
8. Presionar el botón Buscar ruta.
9. Consultar los resultados del itinerario.

## Pruebas realizadas

| Prueba | Resultado | Estado |
|---|---|---|
| Ruta directa | 59 minutos, sin transbordos. | Exitosa |
| Hora pico | Aumento del tiempo a 79 minutos. | Exitosa |
| Viaje con transbordos | 105 minutos y un transbordo. | Exitosa |
| Cierre de estaciones | No se encontró una ruta disponible. | Exitosa |
| Validación de datos | Advertencia al seleccionar estaciones iguales. | Exitosa |


## Pruebas automatizadas

El proyecto incluye pruebas unitarias desarrolladas
con la biblioteca unittest de Python.

Para ejecutar las pruebas, abrir una terminal dentro
de la carpeta del proyecto y ejecutar:

```bash
python -m unittest test_busqueda -v
```

Las pruebas permiten verificar:

- Búsqueda de rutas directas.
- Simulación de congestión en hora pico.
- Cálculo de transbordos.
- Cierre de estaciones.
- Validación de estaciones inexistentes.

Durante la ejecución se obtuvieron cinco pruebas
exitosas, sin errores ni fallos.

## Alcance y limitaciones

Este proyecto fue desarrollado con fines académicos.

Aunque utiliza nombres de estaciones y códigos de
servicios de TransMilenio, las conexiones representan
una red simplificada y los tiempos de viaje son simulados.

El sistema no consulta información en tiempo real
ni pretende reemplazar las aplicaciones oficiales
de transporte público.

## Referencia bibliográfica

Benítez, R. (2014). Inteligencia artificial avanzada.
Editorial UOC.

## Información académica

- Universidad: Corporación Universitaria Iberoamericana.
- Programa: Ingeniería en Ciencia de Datos.
- Actividad: Actividad 3 - Sistemas inteligentes basados en conocimiento.
- Año: 2026.
