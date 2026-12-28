# Equipar y animar una base existente en Arke Forge

[Plantilla v3](plantilla-assets-v3.xlsx) · [Ejemplo de tres variantes](ejemplo-animaciones-v3.xlsx) · [Reglas de composición](composiciones.md) · [Validador](../../tools/lote_assets.py)

Para reutilizar el mismo cuerpo con varios equipos, identificá la versión de cada archivo una vez. Cada combinación tiene su propio ID y puede pedir varios conjuntos de animación. Dejá **Pedidos** vacío si ya tenés las piezas. El Excel describe qué combinar. Los GLB se conservan en el catálogo privado del proyecto.

## Ejemplo para el equipo de un juego

El libro de ejemplo contiene cuatro assets en borrador. Cada fila de esta tabla representa una combinación de la misma base `HEROE-R1`.

| ID | Equipo | Conjuntos solicitados | Revisión |
|---|---|---|---|
| C01 | Fusil W01-R1 en derecha con apoyo en izquierda | HUMANOID_RIFLE | Revisar ambas manos durante caminata, apuntado y ráfaga |
| C02 | Espada W02-R1 en derecha y escudo S01-R1 en izquierda | HUMANOID_MELEE y HUMANOID_SHIELD | El conjunto de escudo queda pendiente de biblioteca |
| C03 | Sin equipo | HUMANOID_BASIC | Revisar caminata y guardia, omitir agarre |

Los nombres de archivos, anclajes y marcadores del ejemplo son ilustrativos. Copiá del catálogo de tu proyecto los IDs de versión, huesos y marcadores exactos. Una coincidencia de nombres por sí sola no demuestra que el agarre funcione.

## Cómo armar el pedido

1. Descargá una copia de la plantilla. Conservá encabezados, orden de columnas y hojas, incluso las vacías. En **Proyecto**, usá versión 3, un proyecto y un lote. Los [campos de las seis hojas originales](pedidos-lote.md) mantienen su significado.
2. Registrá **Assets** y **Versiones**. Para animar, completá `Rig_ID` de la base. Para pasar una composición a LISTO, todas las versiones deben tener estado APROBADA y SHA-256 coincidente con la revisión aprobada en el proyecto. Escribir APROBADA en el Excel no concede una aprobación.
3. Definí **Anclajes** del cuerpo y **Composiciones** según [la guía modular](composiciones.md). Elegí MODULAR, ENSAMBLADO o AMBOS como salida deseada. Si sustituís otra revisión del equipo o cambiás la selección de movimientos, asigná un nuevo ID de composición.
4. En **Montajes** usá una fila por pieza y completá la nueva columna I, `Perfil_Agarre`. Para dos manos, reservá ambas en esa fila con dos marcadores distintos. En C01, DER apunta a `hand_r` y usa Empuñadura. IZQ apunta a `hand_l` y usa Apoyo. Un segundo objeto no puede ocupar esas manos. Una figura sin equipo puede tener solo movimientos.
5. En **Animaciones** usá una fila por combinación y conjunto, sin repetir pares. En **Calidad** incluí exactamente una fila por composición. Usá texto simple, sin fórmulas ni macros.
6. Validá y revisá la vista previa antes de enviar. Conservá versiones anteriores y reportes. Aprobá el resultado después de comprobarlo visualmente.

| Hoja | Campos y valores |
|---|---|
| Montajes | `Perfil_Agarre` admite RIFLE_2H, CUSTOM_2H, SWORD_1H, SHIELD_1H, CUSTOM_1H o RIGID. Solo los perfiles 2H llevan Apoyo_ID y Agarre_Apoyo. RIFLE_2H requiere derecha e izquierda en ese orden. |
| Animaciones | Asignacion_ID único, Composicion_ID, Conjunto_ID, Adaptacion (AUTO u ORIGINAL), Validar y Exportar (SI o NO), Notas opcionales. AUTO solicita adaptar al esqueleto compatible. ORIGINAL pide conservar el movimiento de origen. |
| Calidad | Composicion_ID, Geometria, Agarre y Animaciones (SI o NO), Reparacion (MANUAL, AUTO o NO), Notas opcionales. Si no hay equipo, Agarre debe ser NO. Si no hay conjuntos, Animaciones debe ser NO. |

En Studio R5 se pueden probar HUMANOID_BASIC, HUMANOID_MELEE y HUMANOID_RIFLE con esqueletos compatibles. El último requiere RIFLE_2H. HUMANOID_SHIELD requiere SHIELD_1H. Este conjunto, HUMANOID_DAMAGE y HUMANOID_SPECIAL están reservados. La aceptación de un nombre en el archivo no significa que haya clips instalados.

## Validar sin ejecutar

Desde la raíz de avenex-docs, en un entorno con Python y openpyxl, ejecutá

```sh
python tools/lote_assets.py standards/game-development/ejemplo-animaciones-v3.xlsx
python tools/lote_assets.py standards/game-development/ejemplo-animaciones-v3.xlsx --zip ejemplo-v3.zip
```

Se esperan cuatro assets, cero pedidos, tres composiciones, tres montajes, cuatro asignaciones y tres filas de calidad. El ZIP nuevo contiene doce CSV UTF-8 con BOM y separador punto y coma, uno por hoja de datos. Adjuntá solo referencias autorizadas según la guía de pedidos. Guardá el XLSX como fuente de edición.

## Probar una combinación desde la planilla

En la versión de desarrollo de Studio integrado, abrí **Importar pedidos y composiciones** y elegí el XLSX. Con revisiones reales, usá **Probar con archivos locales**. Seleccioná juntos el cuerpo y los GLB de equipo. El navegador busca los archivos por SHA-256, incluso si cambiaron de nombre. Un archivo equivocado no habilita la revisión. Volver a importar el libro limpia la selección local.

Se admite la revisión manual de composiciones LISTO con adaptación AUTO y esqueleto Arke compatible. Para BASIC y MELEE dejá esa composición sin piezas. Para RIFLE usá un solo montaje RIFLE_2H con puntos y huesos hand_r y hand_l. Seleccioná la combinación y el conjunto, pulsá **Preparar y revisar** y guardá el informe. La selección de GLB permanece en el navegador. La prueba conserva el catálogo y los originales.

El ejemplo se entrega en BORRADOR, sin huellas reales. Usalo para validar el formato. Solo completá las huellas con archivos registrados y aprobados en tu proyecto.

**Alcance actual.** Los visores independientes R5 y R6 prueban un conjunto por vez con archivos seleccionados a mano. El lote automático, las reparaciones y las exportaciones solicitadas en el libro requieren su propia implementación y validación. Ningún valor del libro inicia procesos automáticamente. El control de anclajes no sustituye la inspección de dedos, pliegues o intersecciones.

Para migrar desde v2, trasladá las diez hojas de datos a una copia v3, actualizá la versión, completá Perfil_Agarre y las dos hojas nuevas. Los libros anteriores siguen siendo válidos en su propio formato.
