# Plantillas para iniciar un juego

[Guía](README.md) · [Assets](assets.md) · [Entregas](entregas.md)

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

Un archivo por tabla. Los identificadores vinculan piezas y vistas sin duplicar información de licencia o aprobación. Las filas son ejemplos ficticios.

```csv
id;familia;nombre;padre;revision;estado;uso;fuente;licencia;archivo;ticket
EX01;cuerpo;Explorador;;001;propuesta;unidad;pendiente;pendiente;EX01_body_v001.glb;ART-01
EX01-X;auxiliar;Mochila;EX01;001;propuesta;espalda;pendiente;pendiente;EX01-X_pack_v001.glb;ART-02
```

```csv
id;revision;variante;aspecto;positivo;negativo;referencia;modelo;semilla;flujo;salida
EX01;001;pose_A;1:1;full body rescue scout in A pose;cropped feet;concept.png;pendiente;pendiente;pendiente;EX01_A_v001.png
```

```md
## Recepción de [ID y revisión]
- [ ] Autoría, permisos de uso, fuentes y dependencias documentadas.
- [ ] Escala, frente, origen y puntos de montaje comprobados al importar.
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

## Seguimiento
Incidencia / reproducción / corrección / nueva versión / regresión —
Hito [cerrados/total] · MVP [cerrados/total] · Juego [cerrados/total]
Revisión del método [edición y referencia] · [sin cambios / cambio y motivo]
Próxima tarea habilitada o decisión pendiente —
```
