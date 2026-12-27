---
icon: material/cube-outline
---

# 3D objects

![A 3D object and its texture](images/object.png){ .pc-shot }

A 3D object is a surface made of faces, with a texture: it is what Blender, Unreal and other 3D programs read.

## Make one

- From an open splat: **Export…**, then `.obj` or `.fbx`. [The settings](export.md#mesh).
- Straight from a video: in the **Sources** tab, under **What it gives**. [Convert](convert.md#object).

## Look at it

It opens from the list, under its splat, or with **File > Open a splat or a 3D object…**. Any `.obj` or `.fbx` will do, even made elsewhere.

- **What is shown** goes from the object to the splat it comes from, at the same place, to compare them.
- **Display of the object** shows its texture, its mesh, or both.

## Clean it { #clean }

![The tools of a 3D object](images/object-tools.png)

The bar at the bottom changes for an object. Each tool shows the result before **Apply**, and ++ctrl+z++ goes back.

| Tool | Does |
|---|---|
| **Small pieces** | Erases what floats without holding to the rest |
| **Faces kept (%)** | Fewer faces, above all where it is flat. The texture is laid on it again |
| **Finer squares** | Cuts the faces into regular squares, without changing the shape |
| **Size of the holes** | Closes the holes up to that size |
| **Names** | Gives a name to a part: wall, pane, door. Other programs find it again |
| **Distance to the splat** | Colours the object: blue close to the splat, red far from it |

A click chooses a whole flat surface. With a selection tool, draw around faces, then ++del++ erases them.

<!-- dev -->
The DEV version has four more tools, for [façades](facade.md):

| Tool | Does |
|---|---|
| **Flatten** | Walls, roofs and floors become planes |
| **Flatten here** | Only the wall you click |
| **Sharp edges** | A straight edge between two planes |
| **Align the windows** | Rectangular openings, at the same level |
<!-- /dev -->

## Save it

**Export…** writes the object as it is shown, under a new name. The open file is never replaced.
