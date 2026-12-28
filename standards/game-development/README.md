# Guía para crear videojuegos

Edición 5 · Método de producción de Avenex · [Estándar general](../codex-operating-standard.md)

**Para combinar equipo y animaciones** · [Guía de entrega v3](animaciones-v3.md) · [Excel v3](plantilla-assets-v3.xlsx) · [Tres variantes de una misma base](ejemplo-animaciones-v3.xlsx)

Usá esta guía para pasar de una conversación de diseño a una versión que otra persona pueda instalar, probar y aprobar. El ejemplo es un juego de estrategia en tiempo real para PC. El orden de las pruebas sirve también para otros géneros. Cambiá los riesgos, las cámaras y el presupuesto de rendimiento según tu proyecto.

**Ruta de lectura** · [Assets y animación](assets.md) · [Pedidos en lote](pedidos-lote.md) · [Excel v2](plantilla-assets-v2.xlsx) · [Pruebas y entregas](entregas.md) · [Plantillas para copiar](plantillas.md) · [Historial del método](historial.md)

## 1. Convertí la idea en decisiones observables

En una página, escribí quién juega, qué intenta lograr, qué decisiones puede tomar, qué hace el sistema por su cuenta, qué cuesta equivocarse y por qué querría volver a jugar. Diferenciá lo acordado, las propuestas y los valores que todavía hay que medir.

| Pregunta | Ejemplo de respuesta | Cómo comprobarla |
|---|---|---|
| ¿Qué hace el jugador? | Arma un grupo, asigna un objetivo y decide cuánto riesgo aceptar. | Dos grupos reciben órdenes distintas sin perder la orden general. |
| ¿Qué resuelve la simulación? | Movimiento, selección del blanco, ataques y gasto de energía. | Agotar energía cambia las acciones disponibles y la interfaz explica el motivo. |
| ¿De dónde nace una ventaja? | El alcance sirve si hay línea de tiro. | Repetir con cobertura y comprobar que interrumpe el tiro. |
| ¿Qué permite responder? | Una barrera consume material y cubre el avance. | Comparar la misma pelea con y sin barrera y revisar el gasto. |
| ¿Cuándo termina? | Cumplir la misión, perder una condición crítica o retirarse. | Cada salida produce un resultado explícito y permite continuar. |

Al modificar una regla, registrá qué decisión reemplaza y cómo cambian la interfaz, los datos guardados, el arte y las pruebas. Conservá el razonamiento. Por ejemplo, si aparece una orden durante el combate automático, especificá su alcance, su prioridad y qué pasa al completarla.

## 2. Separá la partida de la progresión

Dibujá dos recorridos. El primero va de preparar a jugar, entender el resultado y volver a intentar. El segundo conecta las partidas mediante exploración, producción, entrenamiento, recuperación y nuevas misiones. Para probar el primero, ofrecé un presupuesto inicial reproducible sin esperas de campaña.

Definí quién es dueño de cada dato. Una configuración guarda cantidades, equipo y órdenes. La reserva de la sociedad conoce las existencias reales. La batalla consume una copia de trabajo y, cuando corresponda, liquida sus resultados una sola vez. Guardar cinco configuraciones no multiplica el inventario. Escribí una tabla de qué persiste tras victoria, derrota, retirada, reinicio y cambio de versión.

Diseñá los sistemas persistentes antes de programarlos. Si revelar información cuesta recursos, definí qué se ve al inicio, qué se conserva tras retirarse y qué datos pueden quedar viejos. Si una misión se puede repetir, distinguí premio inicial, gastos del rival y reducción por victorias sucesivas. Probá que siempre exista una vía de recuperación.

## 3. Elegí plataforma, cámara y motor con una prueba

- Acordá equipo objetivo, método de entrada y cómo se va a probar sin editor. Prepará bocetos de mapa, gestión y juego a distintas distancias. Revisá tamaño de texto, selección y lectura de siluetas antes de producir en serie.
- En PC, probá clic, arrastre, órdenes contextuales, teclado, rueda, giro y vuelta a la vista inicial. Definí cómo se evita dar órdenes al interactuar con la interfaz. Prevé atajos configurables, contraste y señales que funcionen sin depender del color.
- Para Godot 4, fijá versión exacta, renderizador, plantillas coincidentes y perfil de exportación. Exportá una escena mínima antes de comprometerte con el motor. Anotá qué hardware quedó sin probar.
- Planificá inglés y castellano desde el inicio. Separá textos de las imágenes, externalizá cadenas, guardá el idioma y probá traducciones largas, formatos y traducción de respaldo.

## 4. Armá dos hojas de ruta

La primera debe describir el mínimo jugable. La segunda incluye el juego completo y el camino al lanzamiento. Una ampliación conserva la versión ya aprobada como referencia. Cada fila siguiente sugiere una entrega independiente.

| Entrega | Qué construir | Prueba que permite avanzar |
|---|---|---|
| Base técnica | Visor 3D, cámara, controles, terreno simple y paso angosto | Abrir fuera del editor, girar el modelo y cruzar en ambos sentidos con grupos crecientes. |
| Primera partida | Dos estilos enfrentados, escenario neutral y revancha | Intercambiar bandos y reiniciar sin heredar daños. |
| Profundidad | Roles, posturas, visión, recursos y defensa de accesos | Cambiar una orden de grupo y explicar por qué cambió el resultado. |
| Preparación libre | Editor, presupuesto, formación y planes locales | Guardar, modificar, comparar, cerrar y recuperar. |
| Variedad | Completar estilos, terrenos y objetivos | Cruzar rivales y mapas, controlar ventajas y respuestas. |
| Cierre del mínimo | Tutorial, ajustes, estabilidad y paquete instalable | Otra persona completa la partida sin instrucciones del desarrollador. |
| Mejora visual | Equipamiento modular, animación y efectos ligados a eventos | Verificar a cámara lenta la correspondencia entre acción y resultado. |
| Escala | Aumentar superficie y población por separado | Medir fluidez, navegación y lectura de órdenes en la máquina objetivo. |
| Campaña corta | Encadenar pocas misiones con guardado, retirada y recuperación | Salir y volver sin duplicar recompensas ni perder avances. |
| Juego completo | Sociedad, progresión, contenido por regiones, acabado y distribución | Probar una partida completa, actualizar un guardado y comprobar la instalación limpia. |

Para un juego de plataformas, reemplazá el duelo por una sala con salto y caída, el contrajuego por rutas alternativas y la prueba de formación por una de controles y colisiones. Conservá el criterio de que cada entrega responda una pregunta concreta.

## 5. Trabajá por ticket

1. Definí una única fuente de seguimiento con ID estable, hito, alcance, dependencia, responsable, estado, versión y evidencia. Derivá el tablero de ese registro.
2. Antes de modificar código, contenido o documentación, abrí un ticket con un resultado comprobable. Separá producción, verificación técnica, revisión visual, revisión funcional y cierre. Trabajá un ticket por vez siguiendo dependencias.
3. Empezá con geometría provisional y datos configurables. Separá simulación, representación e interfaz. Producí un ejemplo completo por familia antes de multiplicar variantes.
4. Vinculá cada cambio y sus pruebas al ID. Una observación se convierte en una corrección con reproducción y prueba de regresión. Conservá los intentos previos.
5. Aplicá el [proceso de entrega](entregas.md). Registrá la revisión del método incluso si la conclusión es «sin cambios». Solo el responsable de validación puede aceptar la entrega.

## 6. Reutilizá lo aprendido

En el repositorio del juego mantené el diseño, las decisiones, las fichas de assets, los tickets y las evidencias. En esta guía publicá únicamente procesos reutilizables y ejemplos genéricos. Al cambiar una práctica, actualizá el capítulo correspondiente, el ejemplo o plantilla y el [historial](historial.md). Vinculá la revisión pública desde el registro privado. No traslades informes personales, contenido inédito, rutas internas ni archivos de producción al repositorio público.
