# Historial del método

[Guía para crear videojuegos](README.md)

| Edición | Práctica incorporada | Cómo verificarla |
|---|---|---|
| 1 | Diseño comprobable, dos hojas de ruta, producción modular, separación de simulación y efectos, entrega reproducible y dos veredictos manuales. | Usar las plantillas para planificar una partida, seguir una pieza desde el boceto y reproducir un defecto después de reiniciar. |
| 2 | [Pedidos de assets v1](pedidos-lote.md), libro y empaquetador. Separar pieza, variante y referencia evita aplicar el flujo 3D a iconos o duplicar pedidos. | Validar el ejemplo de mochila, comprobar un asset y tres pedidos y rechazar una dependencia circular. |
| 3 | [Pruebas de escala](entregas.md). Separar el coste de simulación, selección y presentación para evitar conclusiones a partir de un único promedio. | Repetir partida normal y choque sintético, comprobar simultaneidad y registrar el peor cuadro de la exportación. |
| 4 | [Validación entre modos](entregas.md). Evitar que una pantalla herede restricciones de otra. | Cruzar el límite con los controles visibles y comparar cantidades tras guardar y desplegar. |
| 5 | [Composiciones animadas v3](animaciones-v3.md). Pedir varios conjuntos sobre versiones fijas y declarar controles por composición. | Validar los doce CSV, la variante sin equipo y el bloqueo por apoyo incompatible. |
| 6 | [Cobertura de uniformes](assets.md). Describir la continuidad del tejido bajo las placas en cada variante. | Comparar la figura base y las poses con flexión antes de aprobar derivados. |
| 7 | [Prompts por variante](assets.md). Diferenciar generación desde texto y edición. | Leer una variante aislada y verificar que se pueda generar sin el resto del catálogo. |
| 8 | [Pose para reconstrucción](assets.md). Separar brazos y torso al generar la figura. | Probar la movilidad del hombro y revisar la deformación de la axila tras asignar los pesos. |
| 9 | [Silueta de objetos](assets.md). Separar el perfil reconocible del acabado de ficción. | Comparar miniaturas sin color y revisar que el cambio de inserto conserve el perfil. |
| 10 | [Materiales de terreno](assets.md). Ajustar la textura a la escala de la cámara. | Capturar detalle y vista estratégica desde la versión exportada y comparar la navegación. |
| 11 | [Relieve y apoyo de personajes](assets.md). Distinguir forma y sombreado. | Verificar la selección sobre una pendiente y comparar giro e inclinación entre modos. |
| 12 | [Detalle cercano](assets.md). Acotar la geometría al área observada. | Comparar encuadres idénticos, estabilidad al desplazarse y carga en dos escalas. |

## Cómo mantenerlo

1. Cuando una prueba o decisión cambie la manera de trabajar, distinguí la lección general de los detalles particulares del juego.
2. Editá el procedimiento y su ejemplo o plantilla juntos. Si una regla queda reemplazada, explicá la razón y conservá la edición anterior en Git.
3. Sumá una fila por revisión con edición, práctica, motivo y prueba reproducible. Verificá enlaces y retirale al ejemplo cualquier referencia privada.
4. Registrá en el juego el enlace permanente a la revisión utilizada. Si el método sigue vigente, alcanza con dejar constancia en el cierre privado del hito.
| 5 | [Composición modular v2](composiciones.md). Versiones, anclajes y montajes separados de los pedidos. | Validar una composición sin generación, rechazar una mano ocupada y comprobar el ZIP v1 anterior. |
