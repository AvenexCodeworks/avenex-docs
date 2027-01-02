# Plantillas para iniciar un juego

[Guía](README.md) · [Assets](assets.md) · [Entregas](entregas.md)

**Para combinar equipo y animaciones** · [Guía de entrega v3](animaciones-v3.md) · [Excel v3](plantilla-assets-v3.xlsx) · [Tres variantes de una misma base](ejemplo-animaciones-v3.xlsx)

Copiá los bloques al repositorio del juego. Sustituí los campos entre corchetes y asigná el responsable antes de iniciar cada tarea.

## Diseño y decisión

```md
# [Juego] · [Versión del diseño]
- Experiencia buscada y público —
- Decisión que se repite durante la partida —
- Entrada, cámara, plataforma e idiomas —
- Acciones del jugador y tareas automáticas —
- Objetivo, salidas y consecuencias —
- Datos que persisten y datos que se reinician —
- Alcance mínimo / ampliaciones / exclusiones —
- Mayor incertidumbre y experimento para resolverla —

## [ID] · [Decisión]
Estado [propuesta / acordada / sustituida]. Reemplaza [ID].
Motivo y alternativas consideradas —
Efecto en juego, arte, interfaz, datos y pruebas —
Ejemplo verificable y caso límite —
Valores pendientes de medir —
```

## Hito y ticket

```md
# [ID de hito] · [Pregunta que responde la entrega]
Inicio reproducible —
Qué podrá probar otra persona —
Fuera de alcance —
Dependencias y riesgo principal —
Tickets de producción, prueba técnica, revisión visual, revisión de juego y cierre —

## [ID de ticket] · [Verbo y resultado]
Repositorio / área / responsable / dependencia —
Estado / versión —
Objetivo y exclusiones —
Dado [estado], al [acción] se espera [resultado observable].
Caso de error o cancelación —
Evidencia, revisión fuente y prueba de regresión —
Impacto en estándares [sin cambios / propio del juego / reutilizable] —
```

## Catálogo de producción

**Modo de generación** · [Texto autónomo o edición]. Para texto, completá [sujeto y silueta] + [materiales y paleta] + [equipo y variante visible] + [pose, cámara y fondo]. Para edición, registrá [archivo de entrada y región editable]. Comprobá cada pedido con los datos que efectivamente recibe el generador.

Para pedir assets, copiá la [plantilla Excel v3](plantilla-assets-v3.xlsx) y seguí la [guía de entrega por lote](animaciones-v3.md). El empaquetador deriva las tablas del libro. Evitá mantener a mano versiones paralelas de los antiguos CSV de catálogo y prompts.

Una pieza puede tener varias solicitudes. Asset_ID identifica la pieza, Pedido_ID la variante solicitada y la revisión identifica cada resultado. Vinculá al pedido el ticket y la evidencia de recepción en el registro privado del juego.

```md
## Recepción de [ID y revisión]
- [ ] Si se requiere cobertura integral, verificar cuello, puños, dedos, articulaciones y calzado en reposo y flexión.
- [ ] Autoría, permisos de uso, fuentes y dependencias documentadas.
- [ ] Escala, frente, origen y puntos de montaje comprobados al importar.
- [ ] Si hay hombros articulados, bajar y elevar cada brazo. Revisar puentes de geometría, pliegues, pesos del torso y cruce de placas.
- [ ] Para objetos modulares, reconocer la familia por el perfil a escala reducida y comparar el contorno de las variantes.
- [ ] En terrenos, comparar detalle y escala máxima, continuidad de materiales, límites transitables, reflejos y lectura de las unidades.
- [ ] Materiales, máscaras, esqueleto, pesos y clips revisados según la familia.
- [ ] Colisión, navegación y niveles de detalle comprobados donde correspondan.
- [ ] Capturas en cámara cercana y de juego, comparación y coste medido.
- [ ] Candidato, revisión aprobada anterior y forma de restaurarla identificados.
- [ ] Veredicto visual y referencia a la escena probada.
```

## Entrega, devolución y aprendizaje

```md
# [Versión] · [Hito]
Commit / paquete / SHA-256 / motor / plataforma —
Qué cambió y qué queda afuera —
Cómo instalar, controles y datos compartidos —
Pruebas técnicas realizadas / pendientes en destino —
Equipo, resolución, configuración y rendimiento observados —

## [ID visual] · [Versión]
[pendiente] [estado inicial] → [acción] → [resultado esperado]
Observado y evidencia —
Veredicto visual [pendiente / aprobado / con observaciones]

## [ID funcional] · [Versión]
[pendiente] [estado inicial] → [acción] → [resultado esperado]
Observado y evidencia —
Veredicto funcional [pendiente / aprobado / con observaciones]

## Carga, cuando corresponda
Ruta de entrada / límite de origen y destino / cantidad solicitada, guardada y desplegada —
Unidades simultáneas por lado / reservas / escenario normal o sintético —
Cámara / selección / duración / pasos por segundo / coste por paso —
FPS medios / peor cuadro / memoria / respuesta a órdenes —
Máximo funcional / máximo sostenido por equipo / límites sin validar —

## Seguimiento
Incidencia / reproducción / corrección / nueva versión / regresión —
Hito [cerrados/total] · MVP [cerrados/total] · Juego [cerrados/total]
Revisión del método [edición y referencia] · [sin cambios / cambio y motivo]
Próxima tarea habilitada o decisión pendiente —
```

## Prueba de relieve

- Modo, escenario, escala, inclinación, giro y encuadre.
- Capturas laterales de una cresta y su cruce por una unidad con y sin selección.
- Orden sobre una pendiente y comparación entre el clic y su destino.
- Consecuencias previstas en rutas, líneas de visión y combate.

## Comparación del detalle cercano

Anotá revisión anterior y nueva, encuadre repetible, capas visibles, máximo de instancias por superficie y resultado al hacer zoom. Registrá equipo, resolución, cantidad de unidades, FPS de referencia y FPS nuevos durante el mismo recorrido.
