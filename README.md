# Random Island Colors - Blender Add-on

Blender: 4.0+

**Random Island Colors** is a Blender add-on that automatically assigns random colors to each **connected face island** of selected meshes.

Perfect for automating texturing workflow - automatically paint vertex colors before importing mesh to Substance for example.

# Features

- assigns a unique, random color to each connected polygon island
- uses a per-loop color attribute ("IslandColors" by default)
- fully undoable with Blender’s undo system
- single click, instant painting
- supports multiple meshes at once


### Single mesh
![demo of addon](/demo.gif)

### Multiple meshes
![demo of addon](/demo_multiselect.gif)

# Installation

1. Download the repository as zip
2. Extract the zip
3. Go to Blender -> Edit -> Preferences -> Add-ons -> Install from disk...
4. Select **random_island_colors_addon.py**
5. Done - addon is accessible from Sidebar

# Usage

1. Select your mesh or multiple meshes
2. Click "Random Island Colors" button in sidebar addon panel
3. Done
    - tip: remember to select generated color attribute to see colors

# Disclaimer

This is a script I coded for myself to automate my workflow. It is not in any way perfect, free of potential issues and lack of support for certain scenarios or more complex meshes.

If it works - nice! If it doesn't - too bad! Feel free to contribute!

# License

GNU GENERAL PUBLIC LICENSE v3