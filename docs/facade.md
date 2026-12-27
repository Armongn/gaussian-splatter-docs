---
icon: material/office-building-outline
dev: true
---

# Façade

![The façade with its texture](images/dev-facade-texture.jpg)

A splat of a building can become a clean 3D object: flat walls, sharp edges, panes set back. This is the base you need for video mapping, or to
work on the building in a 3D program.

## What it changes

Without the **Façade** box, the mesh follows every bump of the splat: the wall is wavy, glass and ivy make holes.

![Without the Façade box: a wavy wall, windows with holes](images/dev-facade-before.jpg)

With it, the wall is flat, and each window or door is a rectangle set back.

![With the Façade box: a flat wall, ten clean openings](images/dev-facade-after.jpg)

## Film the building

- Walk along the façade, facing it, then come back by both corners. A wall seen from one place only stays soft.
- Keep a large part of the picture already seen: move slowly, and do not turn on the spot.
- A cloudy sky is better than sunshine: no hard shadow in the texture, fewer reflections in the panes.
- What the camera did not see, like the top of the roof from the ground, will not be clean.

The rest is the same as for any splat: [Film well](film.md).

## Prepare the splat

1. [Convert](convert.md) the video.
2. Put it upright: [**Put upright**](measure.md#put-it-upright-and-in-place), or **Align the ground or a wall** with three points of the wall.
3. Give it [its real size](measure.md#set-the-real-size): the height of a door is enough.
4. Keep only the building: place [a box](view.md#inside) around it, press **Outside**, then ++del++. Cut the trees and the bushes that touch it.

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

The whole façade is one straight picture in the texture, windows included: easy to retouch in a picture editor.

## What is left to do by hand

![The same façade, from the side](images/dev-facade-side.jpg)

- **The roof and the dormers** are stretched where the camera did not see them.
- **The foot of the wall**, hidden by grass or plants, keeps pieces to erase.
- **A curved façade**, or one with a deep relief, is not recognised. The export says so, and makes the usual mesh.
