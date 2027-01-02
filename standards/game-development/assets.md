# Del boceto al asset integrado

[Guía](README.md) · [Ficha para copiar](plantillas.md) · [Pruebas](entregas.md)

**Para combinar equipo y animaciones** · [Guía de entrega v3](animaciones-v3.md) · [Excel v3](plantilla-assets-v3.xlsx) · [Tres variantes de una misma base](ejemplo-animaciones-v3.xlsx)

El punto de partida es la distancia de cámara a la que se debe reconocer una pieza. Un modelo puede funcionar en primer plano y perder su silueta al verse junto a decenas de unidades. Probá ambos extremos antes de encargar una familia entera.

## Cómo pedir assets en lote

[Descargar Excel v3](plantilla-assets-v3.xlsx) · [Compatibilidad v2](plantilla-assets-v2.xlsx) · [Instrucciones de entrega, columnas y validador](pedidos-lote.md)

Usá un libro por juego y lote. En Assets registrá una vez cada pieza. En Pedidos indicá por separado qué necesita cada variante. Por ejemplo, una mochila puede necesitar un GLB, un icono PNG y una vista de control. Solo la primera fila se destina a reconstrucción. Vinculá las demás a la imagen aprobada con Depende_de.

Para revisión entregá el XLSX y, si corresponde, las imágenes de entradas/. Studio lee el XLSX para revisión. Para intercambiar las tablas y referencias, generá el ZIP con el validador. Importar o validar una planilla no autoriza la generación.

### Equipamiento y variantes

Seguí la [guía de composición modular](composiciones.md). Una variante conserva la versión aprobada de su base, su rig y animaciones compatibles. Modelá accesorios por separado. Al cambiar de equipamiento, registrá los montajes sin volver a pedir la geometría del personaje o vehículo. La revisión anterior conserva exactamente sus componentes.

## 1. Inventario y responsabilidades

Recorré las escenas, las fichas de juego y las interfaces. Identificá cada recurso por su función. Contá una malla reutilizada una vez y registrá dónde se instancia. Separá referencia, prototipo funcional, candidato y versión aprobada. Mantené las solicitudes futuras identificadas como propuestas.

Usá una ficha con ID estable por pieza y una fila por variante de imagen. Si dos roles usan el mismo objeto, vinculalos a la misma fuente. Si necesitan diseños distintos, dales ID distintos aunque compartan nombre. Generá planilla, archivos de prompts y biblioteca visual a partir del mismo registro. Verificá IDs únicos, variantes sin huérfanos, rutas y recuentos antes de compartirlo.

| Familia | Entrega del artista | Responsabilidad del juego |
|---|---|---|
| Personaje | Cuerpo en pose A, esqueleto y pesos, manos libres | Montaje, selección, color de bando y estados |
| Arma, protección y auxiliar | Piezas separadas, agarres, escudo y piezas móviles | Disparo, contacto, bloqueo, recarga y consumo |
| Rango, mejora y traje | Insignias, placas, insertos, canales de luz | Mostrar la combinación activa y retirar efectos al expirar |
| Vehículo | Chasis, ruedas o rotores con pivotes, puntos de montaje | Giro, suspensión visual, desplazamiento y colisión |
| Edificio | Módulos, huella, acceso y variantes de daño | Ocupación, función, reparación y destrucción |
| Terreno | Suelo modular, obstáculos, cobertura y vegetación | Navegación, visibilidad, límites, zonas de inicio y objetivos |
| Interfaz | Tarjeta, retrato, iconos y máscaras sin texto | Datos, idioma, foco, contraste y escalado |
| Audio y efectos | Fuentes originales o licenciadas, clips y partículas | Evento, posición, simultaneidad, mezcla y pausa |

## 2. Ejemplo de lote piloto

Para un explorador, usá EX01 para el cuerpo, EX01-W para la carabina, EX01-P para el peto y EX01-X para la mochila. Reservá nombres independientes para los módulos compatibles con varios cuerpos. Un cambio de nivel puede cambiar un inserto y su icono sin duplicar el cuerpo. Un cambio de revisión conserva el ID.

1. Capturá frente, tres cuartos, dorso y cámara de juego del modelo provisional con escala conocida. Guardá una referencia equipada y otra de cada pieza desmontada.
2. Hacé una primera pieza que pruebe el riesgo principal. Una carabina comprueba dos manos, boca y recarga. Un escudo prueba el espacio de giro. Un vehículo comprueba pivotes y paso entre obstáculos.
3. Entregá fuente editable, archivo de intercambio GLB, texturas, escena de prueba, capturas, procedencia y licencia. Usá nombres como `EX01_body_v001.glb`, `EX01-W_carbine_v002.glb` y `EX01_card_v001.png`. Mantené la revisión aprobada disponible para volver atrás.

## 3. Generación de imágenes y reconstrucción

Este flujo es opcional. También podés modelar a mano. Revisá los derechos de referencias, modelos y salidas antes de distribuir. Guardá herramienta, versión, modelo, semilla, resolución, flujo sin credenciales y referencias autorizadas. Una semilla por sí sola no mantiene la identidad.

**ComfyUI.** Generá una imagen por vista. Partí de la misma referencia aprobada y cambiá solo la variante. Ejemplos de positivos en inglés para un diseño original de rescate.

| Variante | Prompt |
|---|---|
| Cuerpo para 3D | Single adult rescue scout, matte teal utility suit, ivory shoulder stripe, rounded helmet, full body relaxed A pose, empty separated hands, boots fully visible, three quarter front view, neutral diffuse light, isolated subject, plain background, ample margin |
| Equipo para 3D | Single detachable rescue backpack, matte teal shell, ivory vertical stripe, recessed battery socket, visible mounting rails, three quarter rear view, neutral diffuse light, plain background, full object in frame |
| Tarjeta 2:3 | Same approved rescue scout wearing the backpack, portrait composition, helmet fully visible, quiet background, empty lower quarter for interface, no typography |
| Retrato 1:1 | Same approved scout, centered helmet and shoulders, readable silhouette at icon size, simple background |
| Vista táctica | Same equipped scout, high oblique game camera, clear separation of arms and torso, strong silhouette, even lighting |

Negativo opcional para el cuerpo si el modelo lo admite: `extra limbs, fused fingers, cropped feet, loose props, weapons, text, watermark, floor, cast shadow, contact sheet`. Para dorso o perfil, cambiá la orientación explícitamente y controlá que la lateralidad de los detalles coincida. Las imágenes de marcha, ataque, impacto y caída sirven como referencias de poses.

**TRELLIS.** En el flujo de imagen a 3D, usá el PNG de un objeto aislado con margen y fondo limpio. Revisá el alfa, evitá láminas de vistas múltiples y separá accesorios antes de reconstruir. Inspeccioná también la cara oculta del modelo. Exportá GLB y corregí geometría, normales, UV, materiales, origen y escala en un editor 3D. Probá articulaciones y pesos antes de riggear el resto del lote. Un GLB estático todavía requiere trabajo de animación.

### Uniformes con cobertura integral

Si el diseño requiere cobertura completa, especificá la prenda que une las placas en cada articulación. Incluí la condición en el positivo de cada vista y pose, incluso si existe un negativo común. Un ejemplo para una figura de cuerpo entero es `Opaque one-piece suit, closed helmet and neck seal, long sleeves overlapping full-finger gloves, trousers tucked into closed boots, flexible opaque fabric between all plates.`

Revisá la figura de frente, de perfil y por detrás. Repetí el control al flexionar codos, levantar los brazos, arrodillarse y correr. Si la referencia de partida ya contiene el fallo, corregila antes de derivar nuevas imágenes o reconstruir el modelo. La validación del archivo de pedidos no certifica la cobertura visual.

### Generación desde texto y edición

Cuando el destino recibe solo texto, cada variante debe describir por sí sola el sujeto completo, la silueta, materiales, colores, equipo, distintivo, pose y encuadre. Probá la última variante aislada, sin títulos ni archivos adjuntos. En edición, identificá la imagen que recibirá la herramienta y la región que puede cambiar. Para conservar la geometría exacta, reutilizá la malla y montá el distintivo por separado.

### Pose para reconstrucción

Cuando los brazos se fusionan con el torso, probá una pose T frontal con brazos horizontales, palmas hacia abajo y margen alrededor de ambas manos. Revisá el espacio bajo los brazos y separá las placas rígidas de la zona flexible. Documentá la pose de origen y verificá la correspondencia con la pose de reposo del esqueleto de destino antes de transferir animaciones.

### Silueta de objetos reconocibles

Empezá el prompt por la familia cotidiana, el perfil y los rasgos que permiten reconocerla a distancia. Indicá después el material y los detalles de ficción. Para una variante modular, repetí la descripción del contorno y cambiá únicamente el detalle intercambiable. Al revisar una miniatura sin color, comprobá que se reconozca el objeto y que el anclaje quede estable.

### Terreno a varias escalas

Definí si el relieve afecta el desplazamiento. Si solo es visual, conservá la geometría de navegación y probá la altura aparente con unidades sobre el suelo. Separá color y datos de superficie, aplicá coordenadas del mundo y generá mipmaps. En cámara ortográfica ajustá el detalle según la superficie que cubre cada píxel. Revisá una vista cercana y otra a escala máxima para detectar mosaicos. Verificá las orillas contra los cruces reales y comprobá que el agua y los reflejos dejen leer la selección. Un video grabado a frecuencia fija muestra el acabado. Medí el rendimiento por separado en el equipo de destino.

## 4. Contrato entre arte y Godot

Documentá los ejes locales en una escena patrón. Como ejemplo, usá metros, +Y arriba, origen entre los pies y frente humano hacia +Z. Comprobá la orientación de vehículos y armas con una flecha de prueba al importar. Adaptá las diferencias de ejes en el montaje para no corregir instancia por instancia.

- Montá cuerpo, manos y espalda mediante puntos identificables como `Hand_R`, `Hand_L`, `Back` y `Rank`. Usá una escena envolvente para conservar lógica y ajustes al reimportar.
- Situá `Grip` en la empuñadura, `SupportGrip` en el apoyo, `Muzzle` en la boca, `Contact` en la superficie de golpe y `ShieldHit` en el frente del escudo. Comprobá la mano que dispara cuando hay dos armas.
- Separá color base sin luces horneadas, normales, rugosidad, metal y máscaras emisivas. Una pantalla Full HD no determina la resolución de textura. Medí memoria, materiales y coste por instancia antes de fijarla.
- Prepará niveles de detalle, colisiones simples y geometría de navegación cuando corresponda. Verificá que una cobertura visual coincida con la línea de tiro. Para mapas grandes, repetí módulos, variá su distribución y probá anchuras útiles con grupos reales.

## 5. Comportamiento y aceptación

Hacé que la simulación determine cuándo se dispara, impacta o consume una carga. La animación responde al evento. El fogonazo nace en el arma, el proyectil es discreto y el efecto termina incluso si el tirador desaparece. En cuerpo a cuerpo revisá anticipación, contacto y recuperación. Ajustá la zancada al desplazamiento y la cadencia al intervalo de ataque. Un aumento de daño no implica disparar más rápido.

En una escena A/B usá el mismo blanco, distancia, semilla y tiempo simulado. Cambiá un solo atributo. Compará impactos, munición y daño, después revisá manos, apoyos y efectos a velocidad reducida. Pausá, reanudá, agotá el efecto y reiniciá. Retirá el accesorio y comprobá que vuelvan la apariencia y los valores de base.

Aceptá la pieza cuando cargue desde una copia limpia, conserve escala y animaciones, funcione en las cámaras previstas y respete el presupuesto medido. Adjuntá una comparación antes/después y la revisión visual. Si falla, seguí usando la versión aprobada y registrá el defecto con su ID.

## Relieve y apoyo de personajes

Para distinguir una textura rugosa de una superficie elevada, mirá el perfil con una cámara baja y girá alrededor de una loma. Si cambia la altura, usá los mismos triángulos para dibujar, apoyar los personajes y resolver el punto de las órdenes. Mantené libres los accesos a puentes y las bases de los obstáculos. Registrá por separado si la pendiente afecta a la simulación.

Compará los modos con la misma inclinación y el mismo giro, aunque la extensión obligue a cambiar el encuadre. Revisá una tropa sin seleccionar y repetí con selección. Una placa debajo de los pies puede ocultar errores de apoyo.

## Presupuesto para detalles de suelo

Al acercar la cámara, usá una ventana de geometría de tamaño fijo centrada en el área observada. Anclá su cuadrícula y la distribución de piedras y vegetación a coordenadas del mundo. Atenuá el borde y retirala en la vista lejana. Verificá el número máximo de instancias en el campo más pequeño y en el mayor. Un límite de instancias por vista ayuda a controlar la carga, pero los FPS se miden en el equipo de destino.

Para revisar el cambio, capturá las dos versiones con la misma cámara, hora, unidades y posición. Girá y desplazate por una pendiente. Controlá el movimiento aparente de los detalles, la unión con el agua y la lectura de los caminos.
