# Variantes con una base compartida

[Plantilla v2](plantilla-assets-v2.xlsx) · [Entrega de pedidos](pedidos-lote.md) · [Guía de assets](assets.md)

**Para combinar equipo y animaciones** · [Guía de entrega v3](animaciones-v3.md) · [Excel v3](plantilla-assets-v3.xlsx) · [Tres variantes de una misma base](ejemplo-animaciones-v3.xlsx)

Un explorador que cambia de equipo conserva el mismo cuerpo. Un vehículo con otro módulo conserva el chasis. Cada pieza se registra una vez en **Assets**. Usá **Pedidos** para producir lo que falta y **Composiciones** para combinar lo existente. Una combinación puede entregarse con Pedidos vacío. La plantilla admite varios tipos de juego y nombres de anclaje propios.

## Preparar una base

1. Para un personaje, pedí una única figura completa en pose A, manos vacías, dedos distinguibles y equipo intercambiable separado. Para una base rígida, definí origen, ejes, escala y puntos de montaje.
2. Conservá la referencia aprobada, el maestro y sus derivados. Prepará esqueleto, pesos y materiales sobre copias. Un casco fusionado a la cabeza requiere separar geometría y revisar lo que queda debajo antes de declararlo intercambiable.
3. Aprobá una revisión concreta después de inspeccionarla. Registrá el archivo de montaje en el catálogo del proyecto con su huella SHA-256 y guardá el maestro por separado. Cualquier cambio de geometría, materiales, rig o anclajes crea otra revisión. Conservá las anteriores con sus clips.
4. Usá nombres estables de puntos, por ejemplo `hand_r`, `hand_l`, `head`, `back`, `hip_r`, `hip_l` y `chest`. Cada uno debe corresponder al hueso o nodo real. El punto de agarre pertenece al accesorio. Comprobá la posición, la rotación y la escala con la pose neutra y un movimiento.

## Completar el libro

Conservá las diez hojas de datos aunque alguna esté vacía. **Inicio** y **Ejemplos** quedan fuera del ZIP. Escribí las claves internas en mayúsculas. Los nombres de puntos, huesos y agarres respetan el archivo original.

| Hoja | Una fila representa | Datos necesarios |
|---|---|---|
| Versiones | Una revisión de un asset | Version_ID, Asset_ID, Tipo (`BASE` o `PIEZA`), Estado (`BORRADOR` o `APROBADA`). Para APROBADA se exige SHA256 de 64 caracteres hexadecimales. Rig_ID identifica la revisión del esqueleto, si corresponde. |
| Anclajes | Un punto de una base concreta | Anclaje_ID, Version_ID, Punto. Si hay Rig_ID se exige Hueso. Para una base rígida usá un nodo del modelo. |
| Composiciones | Una revisión del conjunto | Composicion_ID, Variante_ID estable, Base_Version_ID, Estado y Exportacion (`MODULAR`, `ENSAMBLADO` o `AMBOS`). |
| Montajes | Una unión de pieza y base | Montaje_ID, Composicion_ID, Pieza_Version_ID, Anclaje_ID y Agarre. Para una segunda mano completá juntos Apoyo_ID y Agarre_Apoyo. |

Las cuatro hojas admiten Notas. En Composiciones usá BORRADOR, PAUSADO o LISTO. LISTO requiere base y piezas aprobadas. El validador verifica estructura, relaciones y formato de las huellas. La aprobación efectiva, los bytes, la licencia, las transformaciones y la compatibilidad del rig se comprueban en el catálogo local antes del montaje. Si falta una pieza o cambió la huella, detené esa composición. Nunca elijas automáticamente otra versión ni vuelvas a generar la base.

## Ejemplo de montaje sin generación

En Proyecto usá formato 2, proyecto DEMO, nombre Estación de rescate y lote L01. Registrá en Assets las piezas HEROE, LINTERNA y ESCUDO. El [ejemplo completo](ejemplo-modular-v2.xlsx) se puede validar como borrador sin imágenes ni modelos. Cargá HER-R1 como BASE, LUZ-R1 y ESC-R1 como PIEZA. Registrá DER e IZQ para HER-R1 en hand_r y hand_l. Creá la composición EXPL-R1 de la variante EXPL con base HER-R1 y salida AMBOS.

| Montaje_ID | Composicion_ID | Pieza_Version_ID | Anclaje_ID | Agarre |
|---|---|---|---|---|
| M01 | EXPL-R1 | LUZ-R1 | DER | grip |
| M02 | EXPL-R1 | ESC-R1 | IZQ | handle |

Para un objeto de dos manos, usá una fila con DER como anclaje principal, IZQ como Apoyo_ID y el segundo agarre en Agarre_Apoyo. Retirá el escudo de esa nueva composición. Ambos anclajes quedan reservados. El apoyo guía la mano secundaria sin duplicar el objeto.

Para adoptar HER-R2 creá EXPL-R2 bajo la misma Variante_ID, con nuevos anclajes y montajes. EXPL-R1 sigue apuntando a HER-R1. Si cambia el personaje, usá otra Variante_ID. Una entrega aprobada es inmutable incluso cuando se vuelve a importar su libro.

## Probar la salida

- **MODULAR** conserva archivos separados y un manifiesto de versiones, anclajes y transformaciones. En Godot comprobá el cambio de equipo con BoneAttachment3D para un rig o Node3D para una base rígida.
- **ENSAMBLADO** entrega un GLB derivado. Conservá el rig, los materiales y los clips compatibles. Nunca sobrescribas la base.
- **AMBOS** requiere comparar la pose, escala y movimiento de las dos salidas.

La plantilla describe la entrega y el empaquetador genera tablas. La ejecución y exportación automáticas en Studio siguen en desarrollo. Los GLB, las texturas y los pesos se conservan fuera del ZIP de pedidos.
