---
icon: material/office-building-outline
---

# Façade

!!! note "With the next version"
    The tools described here are not in the version you can download yet. They come with the next one.

![An exported façade, with its texture](images/facade-angle.jpg)

You have filmed a building, and you want to use it for video mapping, or work on it in a 3D program. A splat is not enough for that: you need a
clean 3D object, with flat walls, sharp edges and panes set back. This page explains how to get one.

## What it changes

Normally, the mesh follows every bump of the splat. The wall is wavy, and panes and plants make holes in it. Tick the **Façade** box, and the
wall is flat, and each window or door is a rectangle set back. Both objects stay in exactly the same place.

Drag the line to compare:

<div class="compare" style="--at: 50%">
  <img src="../images/facade-before.jpg" alt="Without the Façade box: a wavy wall, windows with holes">
  <img src="../images/facade-after.jpg" alt="With the Façade box: a flat wall and thirteen clean openings, in the same place">
  <span class="compare-left">Without</span>
  <span class="compare-right">With</span>
  <input type="range" min="0" max="100" value="50" step="0.5" aria-label="Compare without and with the Façade box" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

The mesh itself is tidier too. It follows the wall in regular squares, with a straight edge around each window.

<div class="compare" style="--at: 45%">
  <img src="../images/facade-mesh-before.jpg" alt="The mesh from close up, without the Façade box: twisted faces around the windows">
  <img src="../images/facade-mesh.jpg" alt="The mesh from close up, with the Façade box: a regular grid and straight edges">
  <span class="compare-left">Without</span>
  <span class="compare-right">With</span>
  <input type="range" min="0" max="100" value="45" step="0.5" aria-label="Compare the mesh without and with the Façade box" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

## Film the building

Walk along the façade, facing it, then film it at an angle from each of its two corners. A wall seen from one place only stays soft. Move
slowly, and do not turn on the spot, so that a large part of what was already in the picture always stays in it.

If you can choose your day, take a cloudy sky rather than sunshine: there are no hard shadows in the texture, and fewer reflections in the
panes.

What the camera did not see will not be clean. When you film from the ground, that is often the top of the roof.

For the rest, a façade is filmed like any other subject, and [Film well](film.md) tells you how.

## Prepare the splat

1. [Convert](convert.md) the video.
2. Put the scene upright, with [**Put upright**](measure.md#put-it-upright-and-in-place), or with **Align the ground or a wall** and three
   points of the wall.
3. Give it [its real size](measure.md#set-the-real-size). The height of a door is enough.
4. Keep only the building: place [a box](view.md#inside) around it, press **Outside**, then ++del++. Cut away the trees and the bushes that
   touch it.

!!! tip "Your whole splat stays"
    ++ctrl+shift+s++ saves the façade alone under another name. The original is never changed.

## Export

1. Press **Export…** and choose `.fbx` or `.obj`, mesh.
2. Tick **Façade: flat walls, sharp edges, panes set back**.
3. Set the rest, then press **Export**.

| Setting | For a façade |
|---|---|
| **Faces** | 50,000 is enough: a flat wall needs no more |
| **Texture** | 4k, or 8k for a large projection |
| **Colours** | **From the pictures** |
| **Regular faces with four sides** | Ticked, to bend the wall with a displacement map |
| **Relief and estimated roughness** | Ticked, to find the stones again under a 3D light |

The texture shows the whole façade as a single straight picture, windows included. That makes it easy to retouch in a picture editor.

![The façade from the front, with its texture: walls, shutters and windows in a single picture](images/facade-texture.jpg)

## What is left to do by hand

![The same façade without its texture: the separate pieces show at the foot of the wall, along the gutter and on the dormers](images/facade-side.jpg)

Not everything is automatic. Here is what you may still have to deal with.

- **What stands out from the wall**, such as the gutter, plants or a flower pot, becomes separate pieces in front of it. To remove them, draw
  around them with [a selection tool](objects.md), then press ++del++.
- **A hole** can stay where a plant hid the wall completely.
- **The roof** is flat, and its outline stops where the camera no longer saw it. The sides of the dormers stay rough.
- **A curved façade**, or one with a deep relief, is not recognised. The export tells you so, and makes the usual mesh instead.
