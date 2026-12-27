# Verificar, entregar y corregir

[Guía](README.md) · [Plantillas](plantillas.md)

## Antes de exportar

| Prueba | Preparación | Resultado que se debe observar |
|---|---|---|
| Reglas | Escenario y semilla controlados | El gasto respeta las existencias, los límites se aplican y el resultado se liquida una sola vez. |
| Estado | Iniciar, pausar, reanudar, terminar y repetir | El reloj simulado se detiene y no sobreviven proyectiles, bajas ni efectos al reiniciar. |
| Persistencia | Crear en espacio libre, editar, cancelar, confirmar, cerrar y abrir en otro proceso | Cancelar conserva el archivo previo. Confirmar actualiza el destino y mantiene intactos los demás. |
| Controles | Probar selección, órdenes, cuadros de diálogo, teclado y cambios de cámara | El foco de la interfaz impide acciones involuntarias en el mundo. |
| Arte | Comparar piezas a varias distancias con y sin mejoras | Se reconoce el rol, los contactos están alineados y los efectos reflejan el estado. |
| Rendimiento | Repetir recorrido, choque y final con carga creciente | El informe permite distinguir saturación de navegación, simulación y dibujo. |

Para medir, registrá versión, equipo, resolución, calidad, mapa, unidades por lado, duración, FPS y tiempos de cuadro. Repetí la misma situación antes y después del cambio. Si crecen mapa y población juntos, repetí fijando una variable. Un dato de un renderizador por software no predice el rendimiento de la placa del jugador. Cuando solo haya una apreciación subjetiva, registrala como tal.

## Cómo probar batallas con muchas unidades

1. Usá un despliegue reproducible. Comprobá el número de entidades activas por lado al mismo tiempo. Registrá reservas y refuerzos aparte. Mantené una partida pequeña como control.
2. Separá dos ensayos. Jugá desde las posiciones normales hasta el resultado para detectar problemas de navegación. Después concentrá grupos en los accesos con un estado inicial controlado para medir el peor momento sin esperar la aproximación. Identificá esa segunda escena como sintética.
3. Medí por separado el coste por paso de simulación, el tiempo de asignación de una orden masiva y los cuadros dibujados. Alterná terreno abierto y pasos angostos. Compará cámara fija, desplazamiento y selección completa. El coste del minimapa y de los indicadores también cuenta.
4. Si el dibujo se vuelve costoso, ensayá agrupar instancias, marcar selección por color y reutilizar el dibujo si nada cambió. Invalidá la caché al mover la cámara, seleccionar, cambiar de estado o avanzar el reloj. Verificá que el nivel de detalle no afecte la simulación ni revele enemigos.
5. Repetí en la exportación. Informá la duración, el promedio y el peor cuadro. Diferenciá máximo funcional, máximo sostenido en el equipo probado y objetivo pendiente. Los FPS con cámara fija pueden ocultar saltos de movimiento si la simulación se actualiza menos veces por segundo.

### Cuando dos modos comparten el editor

Probá los límites entrando por todos los caminos disponibles. Por ejemplo, si una plantilla admite 8 personajes y el modo ampliado 40, empezá en el editor con 7, sumá el octavo y luego el noveno. Repetí entrando directamente al selector ampliado. Verificá que el modo de destino valide su propio presupuesto y que el plan original siga siendo válido al volver.

Escribí cantidades distintas para ambos bandos, cambiá un rol y verificá la suma. Guardá, cargá y contá las unidades que realmente aparecen en escena, separando reservas. Comprobá también el máximo, el valor que lo supera y la carga de un archivo anterior. Una prueba que modifica solo el modelo en memoria puede pasar por alto un bloqueo del botón de despliegue.

## Paquete para revisión

1. Fijá la revisión fuente y las versiones del motor y sus plantillas. Importá desde una copia limpia. Revisá referencias faltantes, mayúsculas de rutas, licencias y archivos externos.
2. Exportá el perfil real. Ejemplo desde la carpeta de Godot con un perfil existente llamado Win64 y una carpeta de salida creada previamente.

   ```sh
   godot --headless --export-release Win64 ../build/Game.exe
   ```

3. Probá los datos exportados. Si ejecutás el PCK en Linux, dejá pendiente la prueba del EXE nativo en Windows. Un ejecutable identificado como x64 solo confirma su formato.
4. Agrupá EXE, PCK externo si corresponde, bibliotecas, avisos de licencias, instrucciones, referencias y lista de pruebas. Extraé el ZIP en otra carpeta y comprobá su integridad. Calculá SHA-256 y vinculá paquete, versión y commit. En PowerShell se puede verificar con `Get-FileHash .\Game.zip -Algorithm SHA256`.
5. Entregá mediante un canal autorizado. Separá binarios del historial de fuentes. Probá los enlaces con el nivel de acceso del destinatario. Indicá si se comparten partidas con versiones anteriores y cómo evitar sobrescribirlas.

## Dos revisiones manuales por etapa

Prepará un ticket visual y uno funcional sobre la misma versión. Para cada punto incluí estado inicial, acción y resultado observable. Enumerá explícitamente qué queda afuera. Una lista HTML local puede exportar un TXT. Probá también la descarga y el contenido del informe con datos ficticios.

- **Arte.** Revisar silueta, materiales, montaje, movimientos, efectos y lectura en cada cámara.
- **Juego.** Revisar reglas, controles, persistencia, reinicio, estabilidad y rendimiento.
- **Decisión.** Cada fila admite pendiente, correcta o con observaciones. Cada bloque tiene su propio veredicto explícito. Sumar filas correctas no otorga aprobación.

## Ejemplo de incidencia

Una persona encuentra cómo crear un plan, pero no cómo actualizarlo. Reproducí el recorrido usando los controles visibles. Comprobá si el problema está en la escritura o en que la acción resulta difícil de encontrar. Mostrá el destino y los cambios pendientes. Pedí confirmar el reemplazo y anulá la confirmación si cambia el destino.

Probá guardar en un espacio distinto del primero, cancelar, volver a guardar y recuperar en un proceso nuevo. Verificá que no se genere una copia. Conservá la evidencia anterior y pedí repetir el caso afectado y sus dependencias. Si hay una nueva compilación, pedí ambos veredictos para esa versión y explicitá qué resultados previos se mantienen.

## Cierre y mantenimiento

Archivá cada intento. Si hay observaciones, abrí la corrección antes de implementarla y enlazá la regresión. Cuando estén los dos veredictos favorables, actualizá el control de entregas, la revisión del método y el tablero. Informá cerrados sobre total por hito, mínimo original, ampliación y producto completo. Mostrá el denominador si agregaste tickets. El porcentaje de tickets no equivale al porcentaje de horas.

Al terminar un ticket, preguntá qué tendría que saber otro juego para evitar el mismo problema. Si la respuesta cambia un procedimiento, actualizá la guía y su historial. Si solo cambia el producto, documentalo en privado. Al cerrar cada etapa, anotá la revisión consultada, el cambio o su ausencia y la evidencia privada que lo motivó.
