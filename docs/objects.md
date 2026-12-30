---
icon: material/cube-outline
---

# 3D objects

![A 3D object and its texture](images/object.png){ .pc-shot }

A 3D object is a surface made of faces, with a texture: it is what Blender, Unreal and other 3D programs read.

## Make one

- From an open splat: press **Export…**, then choose `.obj` or `.fbx`. See [the settings](export.md#mesh).
- Straight from a video: choose it in the **Sources** tab, under **Convert to**. See [Convert](convert.md#object).

## Look at it

You can open it from the list, where it is under its splat, or with **File > Open a splat or a 3D object…**. Any `.obj` or `.fbx` will do,
even one made elsewhere.

- **What is shown** switches between the object and the splat it comes from, in the same place, so that you can compare them.
- **Display of the object** shows its texture, its mesh, both, or its depth in black and white. ++shift+1++ to ++shift+4++ switch between
  them.
- The [lens blur](view.md#effects) and [saving a picture](view.md#picture) work on an object too.

## Clean it { #clean }

![The tools of a 3D object](images/object-tools.png)

When an object is open, the bar at the bottom has other tools. Each tool shows its result before you press **Apply**, and ++ctrl+z++ goes back.

| Tool | Does |
|---|---|
| **Small pieces** | Erases what floats without being attached to the rest |
| **Faces kept (%)** | Reduces the number of faces, above all where the object is flat. The texture is then laid on it again |
| **Finer squares** | Cuts the faces into regular squares, without changing the shape |
| **Size of the holes** | Closes the holes up to that size |
| **Names** | Gives a name to a part, such as a wall, a pane or a door. Other programs find it again |
| **Distance to the splat** | Colours the object: blue close to the splat, red far from it |

A click chooses a whole flat surface. You can also draw around faces with a selection tool, then press ++del++ to erase them.

<!-- dev -->
The DEV version has four more tools, for [façades](facade.md):

| Tool | Does |
|---|---|
| **Flatten** | Turns walls, roofs and floors into planes |
| **Flatten here** | Does the same, but only to the wall you click |
| **Sharp edges** | Makes a straight edge between two planes |
| **Align the windows** | Makes the openings rectangular and puts them at the same level |
<!-- /dev -->

## Save it

++ctrl+s++, or **Save**, writes the object over its own file: the previous version is replaced. ++ctrl+z++ still works afterwards.

**Export…** writes it under a new name, and leaves the open file as it is.
