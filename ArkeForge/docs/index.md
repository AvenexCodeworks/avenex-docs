# Arke Forge

Arke Forge is Avenex Studios' local workspace for planning and producing small-to-medium 2D and 3D games with AI-assisted tools. It provides one place to select a project and asset, run each production stage and validate the result in Godot.

## What it does

- Organizes every asset and its approved artifacts in a project workspace.
- Generates and edits visual references with ComfyUI and FLUX.
- Converts references into 3D models with TRELLIS 2.
- Reviews models in Blender, rigs characters with UniRig and generates motion with ARDY.
- Applies generated motion to the selected character and prepares a Godot test.
- Opens a local game-design assistant based on Pi and Llama 3 8B.
- Supervises RAM, VRAM and managed processes while allowing only one heavy tool at a time.

Start with [Installation](installation.md), then follow the [workflow overview](how-to/index.md). The current edition is a preview intended for the configured Avenex workstation.

!!! note
    Arke Forge coordinates the tools. Model weights, tool environments, generated assets and third-party applications are installed separately and remain outside the application repository.
