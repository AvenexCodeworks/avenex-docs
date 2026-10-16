# Instalación

## Requisitos

El perfil actual usa Windows 11, WSL2, una GPU NVIDIA, Blender, Godot y los entornos locales preparados para ComfyUI, TRELLIS 2, UniRig, ARDY y Llama 3 8B. El equipo validado dispone de 24 GB de VRAM y 64 GB de RAM.

## Configurar la aplicación

1. Instala o descomprime Arke Forge en la carpeta asignada.
2. Conserva la configuración y los scripts junto a la aplicación. Contienen las rutas conocidas de los entornos locales.
3. Comprueba que Blender, Godot, WSL2 y el controlador NVIDIA estén disponibles.
4. Ejecuta `ArkeForge.App.exe`.
5. Verifica que la ventana muestre RAM, VRAM y uso de GPU.
6. Selecciona o crea un asset antes de abrir una herramienta de producción.

## Primera comprobación

Abre y detén un módulo liviano, y comprueba que su card vuelva a **Preparado**. En un módulo con modelos, espera que la card indique que el servicio está listo antes de abrir su interfaz.

!!! warning "Advertencia"
    No muevas manualmente las carpetas de modelos ni los entornos. La versión preliminar usa rutas específicas de la estación de trabajo. Un futuro instalador permitirá configurarlas.

Lee [Operación y recursos](operations.md) antes de ejecutar el primer modelo pesado.
