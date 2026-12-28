# Cómo entregar un lote de assets para Arke Forge

[Guía de assets](assets.md) · [Descargar la plantilla de Excel](plantilla-assets-v2.xlsx) · [Validador y empaquetador](../../tools/lote_assets.py)

**Para combinar equipo y animaciones** · [Guía de entrega v3](animaciones-v3.md) · [Excel v3](plantilla-assets-v3.xlsx) · [Tres variantes de una misma base](ejemplo-animaciones-v3.xlsx)

**Versión 2 · Un juego por lote, una revisión por composición.** Este es el formato de intercambio para los equipos. Ya se puede preparar, validar y empaquetar un pedido. Studio admite la vista previa. La ejecución automática queda pendiente. El empaquetador se ejecuta localmente y no genera imágenes, modelos ni solicitudes de red.

## Elegir el formato

Usá la [guía modular](composiciones.md) para incorporar equipo, anclajes y versiones. Una composición de piezas existentes se registra sin crear un nuevo prompt. Para pedidos simples dejá vacías las cuatro hojas modulares.

El validador sigue aceptando [libros v1](plantilla-assets-v1.xlsx) con las seis hojas originales y Version_Formato 1. Para migrar, copiá las filas de datos en las seis hojas equivalentes de v2, sin duplicar los perfiles de ejemplo. Conservá las claves y usá Version_Formato 2. No alcanza con cambiar el número en un libro viejo.

## Qué entregar

| Destinatario | Entrega |
|---|---|
| Persona o agente que revisa los pedidos | Una copia del XLSX completada. Para revisar también las imágenes, adjuntá la carpeta `entradas/` junto al libro dentro de un ZIP de revisión. Si todavía no hay imágenes, alcanza el XLSX. |
| Arke Forge, cuando esté disponible el importador | Un único ZIP de producción creado con el empaquetador. Incluye diez tablas CSV en v2 o seis en v1 en la raíz y las imágenes externas declaradas. Sin carpetas envolventes, libros duplicados ni instrucciones sueltas. |
| Repositorio público de documentación | Solo esta plantilla, el método y ejemplos ficticios. El libro real y las imágenes se mantienen en el espacio privado del juego. |

Para **generar desde texto**, completá Prompt. Para **usar una imagen existente**, guardala en `entradas/`, declarala en Referencias y vinculá su clave al pedido. Para **derivar un pedido de otro**, usá Depende_de con la clave del pedido anterior. No hace falta tener su imagen cuando se planifica el lote.

## Preparación paso a paso

1. Copiá la plantilla al proyecto. Nombrala, por ejemplo, `DEMO_L01.xlsx`. No cambies nombres de hojas, orden ni encabezados. Escribí desde la fila 2. Las columnas verdes son obligatorias. Inicio y Ejemplos quedan fuera de la exportación.
2. En Proyecto, dejá una fila con la versión 2, el ID del juego, su nombre y el ID del lote. Usá un lote nuevo para una entrega distinta. Para corregir uno existente, conservá sus claves.
3. En Assets, registrá una pieza por ID. Una mochila reutilizable cuenta una vez, aunque la usen varios personajes. En Estilos podés registrar una familia visual, facción, paleta o doctrina. Dejá Estilos vacío si no aplica.
4. Revisá Perfiles. Editá los ejemplos o agregá otros para tu juego. En Pedidos, usá un perfil compatible con el flujo de **esa variante**. Un icono y una malla de la misma pieza requieren pedidos distintos.
5. Si el pedido necesita archivos externos, registralos en Referencias, con fuente y licencia verificables. Excluí archivos no vinculados, credenciales, entornos, pesos y rutas absolutas.
6. Empezá en BORRADOR. Revisá identidad, destino, dependencias, derechos y presupuesto. Marcá LISTO únicamente lo que deba ofrecerse para ejecución. Validá el archivo y entregá el paquete correspondiente al destinatario.

### Ejemplo mínimo sin imágenes externas

En Proyecto usá `2`, `DEMO`, `Estación de rescate` y `L01`. En Assets completá `EX01-X`, `Mochila` y `Equipo`. Conservá los perfiles de la plantilla. En Pedidos, copiá estas tres filas. Se muestran solo las columnas usadas.

| Pedido_ID | Asset_ID | Variante | Flujo | Perfil_ID | Estado | Depende_de | Prompt |
|---|---|---|---|---|---|---|---|
| EX01-X-BASE | EX01-X | Base 3D | REFERENCIA_3D | OBJETO_3D | BORRADOR | | Mochila de rescate aislada, vista tres cuartos. |
| EX01-X-ICO | EX01-X | Icono | IMAGEN_2D | ICONO_64 | BORRADOR | EX01-X-BASE | Silueta de la mochila legible a 64 px. |
| EX01-X-LAT | EX01-X | Perfil | GUIA_VISUAL | VISTA | BORRADOR | EX01-X-BASE | Vista lateral de la misma mochila. |

El resultado esperado son tres pedidos y una sola candidata a reconstrucción 3D. El icono y el perfil usan la **imagen aprobada** de la base. Para usar un boceto propio en la base, agregá en Referencias `GUIA01`, `entradas/mochila.png`, la fuente y el permiso. Escribí `GUIA01` en la columna Referencias del pedido base.

## Validar y empaquetar

Desde la raíz de una copia de avenex-docs, con Python 3.10 o posterior, ejecutá en un entorno de trabajo. En Windows se puede reemplazar `python` por `py -3`. Para usar solo los archivos descargados, ajustá la ruta al script.

```sh
python -m pip install "openpyxl>=3.1,<4"
python tools/lote_assets.py DEMO_L01.xlsx
python tools/lote_assets.py DEMO_L01.xlsx --zip DEMO_L01.zip
```

El primer comando del script solo valida. La opción `--zip` vuelve a validar y crea un archivo nuevo. Si ya existe, elegí otro nombre de salida. No borres una entrega anterior. Las rutas de imágenes se resuelven desde la carpeta del XLSX. El ZIP contiene diez tablas en v2. El ejemplo incluye también una imagen opcional.

```text
Proyecto.csv
Assets.csv
Pedidos.csv
Perfiles.csv
Estilos.csv
Referencias.csv
Versiones.csv
Anclajes.csv
Composiciones.csv
Montajes.csv
entradas/mochila.png
```

Los CSV se guardan en UTF-8 con BOM, separador punto y coma, comillas dobles para campos que lo requieren y una fila de encabezados. Las tablas sin datos conservan el encabezado. No edites los CSV a mano. Corregí el libro y volvé a exportar. El validador recorta espacios externos, comprueba relaciones y rechaza fórmulas, errores de Excel y valores que empiezan por `=`, `+`, `-` o `@`. Los signos dentro del texto son válidos. Los desplegables ayudan hasta la fila 5001. La validación se aplica al libro completo.

**Qué queda a cargo del equipo.** Confirmar que los archivos sean imágenes válidas y autorizadas, que cada prompt coincida con su uso, que las dimensiones sirvan al modelo y que el perfil esté disponible. El script valida estructura y presencia de archivos. No autentica licencias, inspecciona píxeles ni prueba compatibilidad con el proveedor.

## Diccionario de las seis hojas comunes

Las claves internas usan entre 1 y 64 caracteres ASCII, empiezan por letra mayúscula o número y admiten después mayúsculas, números, guion y guion bajo. Guardalas como texto para preservar ceros iniciales. Las claves deben ser únicas dentro de su tabla. Nombre y Variante admiten espacios y acentos. No identifiques una pieza por el nombre visible.

| Hoja | Obligatorias | Opcionales |
|---|---|---|
| Proyecto | Version_Formato (2), Proyecto_ID, Nombre, Lote_ID | Ninguna |
| Assets | Asset_ID, Nombre, Categoria | Estilo_ID, Padre_ID, Clave_Juego, Fuente, Licencia, Notas |
| Pedidos | Pedido_ID, Asset_ID, Variante, Flujo, Perfil_ID, Estado | Prioridad, Depende_de, Referencias, Prompt, Negativo, Notas |
| Perfiles | Perfil_ID, Flujo, Ancho, Alto, Formato | Fondo, Modelo, Semilla, Notas |
| Estilos | Estilo_ID, Nombre | Descripcion |
| Referencias | Referencia_ID, Archivo, Fuente, Licencia | Ninguna |

- **Assets.** Categoria es libre. Padre_ID apunta a otra pieza para agrupar equipo o módulos. No impone orden de ejecución. Clave_Juego identifica la entidad en el juego. Fuente registra su procedencia documental. Ninguno se interpreta como comando o archivo de entrada.
- **Pedidos.** Cada Pedido_ID identifica un trabajo lógico dentro del proyecto. Una variante solo puede aparecer una vez por Asset_ID, sin distinguir mayúsculas. Una corrección mantiene Pedido_ID. Una entrega distinta recibe otra clave. Prioridad va de 1 a 5, con 1 primero y 3 por defecto. En empate, conservar el orden de filas.
- **Relaciones.** Depende_de acepta uno o más Pedido_ID del mismo libro, por ejemplo `CUERPO-BASE|CASCO-BASE`. Referencias acepta claves de Referencias con el mismo separador, sin espacios ni repeticiones. No se admiten ciclos ni claves huérfanas. Para reutilizar una aprobación de otro lote, adjuntá su imagen autorizada como referencia e indicá la revisión en Fuente.
- **Texto.** Prompt contiene la descripción o el cambio visual. Negativo se aplica únicamente si el flujo lo permite. Notas guarda instrucciones de revisión humana, como comprobar el pivote. Estilos describe dirección artística compartida. Evitá añadir dos veces el mismo texto al componer el prompt.
- **Perfiles.** Ancho y Alto son píxeles de la imagen de trabajo, entre 1 y 65536 por eje como límite de intercambio. Para MANUAL describen el lienzo de referencia. Formato es la entrega final. Fondo describe el resultado deseado. Si la generación usa otro fondo, documentá el recorte en Notas. Modelo es una clave de configuración opcional. Semilla es un entero de 0 a 4294967295 o vacío para decidir al ejecutar. Las dimensiones y el formato no garantizan soporte del motor.
- **Archivos.** Solo `entradas/nombre.png`, `.jpg`, `.jpeg` o `.webp`. Nombre simple con letras ASCII, números, guion y guion bajo. Sin subcarpetas ni enlaces simbólicos. Declarar cada archivo una vez y reutilizar su ID. Cada referencia debe tener al menos un pedido.

### Flujo y entrega

| Flujo | Uso | Formato |
|---|---|---|
| IMAGEN_2D | Icono, tarjeta, retrato, sprite o fondo terminado | PNG o WEBP |
| REFERENCIA_3D | Preparar o importar una imagen, aprobarla y recién entonces reconstruir la pieza | GLB |
| GUIA_VISUAL | Perfil, dorso, composición o vista equipada para revisión | PNG o WEBP |
| GUIA_ANIMACION | Fotograma guía para animación. El rig o clip requiere otra tarea | PNG o WEBP |
| EDICION | Cambiar una imagen existente o aprobada según una instrucción | PNG o WEBP |
| MATERIAL | Imagen base de superficie. Planificar los mapas adicionales por separado | PNG |
| MANUAL | Registrar trabajo fuera del automatismo, por ejemplo audio, nivel o rig | OTRO |

### Estados y reimportación previstos para Arke Forge

- BORRADOR permite completar datos pendientes. PAUSADO conserva la solicitud fuera de la cola. LISTO exige Prompt, Referencias o Depende_de. EDICION en LISTO requiere Prompt y al menos una fuente visual. MANUAL no admite LISTO.
- Importar debe mostrar una vista previa, nunca disparar producción. Solo una selección explícita de filas LISTO con entradas y dependencias aprobadas puede encolarse. Si falta una aprobación, mantener la fila bloqueada e identificar cuál falta. Una referencia 3D debe permitir aprobar la imagen antes del GLB.
- Al reimportar, comparar Proyecto_ID y Pedido_ID. No duplicar filas idénticas ni borrar activos por ausencia de una fila. Si cambian insumos, prompt, estilo o perfil, proponer revisión y conservar el último aprobado. Guardar por ejecución versión de entradas, proveedor, parámetros efectivos, semilla, archivo, revisión y aprobación en el registro de producción del juego.

## Migrar una planilla anterior

1. Agrupá por ID para crear Assets. Mapeá ID a Asset_ID, Nombre a Nombre y familia a Categoria. Convertí Doctrina en Estilo_ID con su nombre en Estilos. Si Referencia era una entidad de juego, usá Clave_Juego. Si era una imagen, registrala en Referencias.
2. Conservá una fila por variante en Pedidos. Creá una clave persistente, por ejemplo `EX01-X-ICO`. Copiá ComfyUI o positivo a Prompt y Negativo opcional a Negativo. Conservá Uso del activo en Notas y Fuente en Assets. Si el uso cambia entre variantes, dejá la excepción en cada pedido.
3. Clasificá por el resultado de la variante. Un icono es 2D aunque su pieza tenga GLB. Una pose de movimiento es guía. Una mejora puede requerir edición, material o malla propia. Si hay duda, conservá BORRADOR.
4. Compará cantidad de piezas y variantes con el origen, revisá negativos y claves, validá un grupo completo con sus dependencias y después el lote completo. Adjuntá el resumen de recuentos al pedir revisión.

## Mensaje para el agente del juego

> Adaptá el catálogo del juego a la plantilla de assets v2 de avenex-docs. Conservá el original y trabajá en una copia dentro del proyecto. Respetá ID, variantes, prompts, negativos y trazabilidad. Separá cada pieza de sus pedidos. Usá versiones exactas y montajes para el equipamiento. No inventes aprobaciones ni huellas. Clasificá por el destino de cada variante y marcá las dudas en Notas. Dejá todo en BORRADOR. Declará solo referencias existentes y autorizadas. No generes assets ni ejecutes prompts. Validá con tools/lote_assets.py. Entregá el XLSX editable, el ZIP de intercambio si valida, el recuento original y final de piezas y pedidos, y la lista de dudas o errores con sus filas. No subas el contenido del juego a avenex-docs.
