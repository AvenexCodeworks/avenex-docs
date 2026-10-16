# Operación y recursos

Arke Forge ejecuta las etapas en serie. Solo una herramienta administrada puede permanecer activa porque los modelos de imagen, reconstrucción y movimiento compiten por RAM, VRAM y memoria de WSL.

## Ciclo normal

1. Revisa RAM y VRAM antes de iniciar una herramienta.
2. Inicia una card y espera su estado preparado.
3. Completa y guarda la etapa.
4. Detén la card.
5. Confirma que la memoria se acerque al rango de reposo antes de iniciar otro modelo pesado.

Mientras una herramienta está activa, se deshabilitan los botones de las demás cards. El supervisor de procesos también aplica el bloqueo.

## Cerrar la aplicación

Al cerrar Arke Forge se detienen las herramientas que inició. Los procesos abiertos de forma independiente pueden detectarse, pero no se cierran a la fuerza porque la aplicación no puede demostrar que le pertenecen.

Usa **Detener todo** para cerrar todas las herramientas administradas. Usa **Liberar WSL** solo después de guardar: esa acción apaga todas las distribuciones y terminales WSL, no únicamente un modelo de Arke Forge.

## Consumo esperado

El perfil seguro de TRELLIS usa resolución 512. Los picos cambian según la etapa y la carga inicial del modelo. Una primera ejecución puede tardar más mientras carga los pesos. Pestañas del navegador, escenas de Blender y memoria retenida por WSL pueden elevar el consumo base, por lo que conviene compararlo con el reposo habitual del equipo.
