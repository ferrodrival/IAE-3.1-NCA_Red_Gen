# Diseño

- Tejido con organizador: todas las células existen y solo la del centro empieza encendida.
- La aptitud promedia el error de los pasos 10 a 40 y castiga que los genes sigan cambiando.
- `objetivo` es un parámetro del módulo: el notebook lo vuelve a fijar al cambiar de forma.

- Las funciones se copiaron del notebook original sin cambiar una línea; por eso los resultados son los mismos.
- Las variables globales que leían en el notebook ahora son parámetros del módulo: empiezan en `None` y el notebook
  los fija con `configurar(...)` justo después de definirlos. Si falta uno, la función falla en voz alta.
- Se agrupan por tema en pocos módulos, no una función por archivo: son funciones cortas que se leen juntas.
