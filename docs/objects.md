---
icon: material/cube-outline
---

# 3D objects

![A 3D object and its texture](images/object.png){ .pc-shot }

To take your scene into Blender, Unreal or another 3D program, you need a 3D object: a surface made of faces, with a texture.

## Make one

If the splat is open, press **Export…**, then choose `.obj` or `.fbx`. All [the settings](export.md#mesh) are explained on the page about exporting.

If you are starting from a video, you can skip that step: choose the object in the **Sources** tab, under **Convert to**, and
[the conversion makes it](convert.md#object) at the end.

## Look at it

The object is in the list, under its splat. With **File > Open a splat or a 3D object…**, you can also open one made elsewhere, as long as it is an `.obj`
or an `.fbx`.

To see how close the object is to the splat it comes from, use **What is shown**: it switches between the two, in the same place, so that you can compare
them.

**Display of the object** shows its texture, its mesh, both, or its depth in black and white. ++shift+1++ to ++shift+4++ do the same from the keyboard.
The [lens blur](view.md#effects) and [saving a picture](view.md#picture) work here as they do on a splat.

## Clean it { #clean }

![The tools of a 3D object](images/object-tools.png)

When an object is open, the bar at the bottom has other tools. You can try them all: each one shows its result before you press **Apply**, and
++ctrl+z++ goes back.

| Tool | Does |
|---|---|
| **Small pieces** | Erases what floats without being attached to the rest |
| **Faces kept (%)** | Reduces the number of faces, above all where the object is flat. The texture is then laid on it again |
| **Finer squares** | Cuts the faces into regular squares, without changing the shape |
| **Size of the holes** | Closes the holes up to that size |
| **Names** | Gives a name to a part, such as a wall, a pane or a door. Other programs find it again |
| **Distance to the splat** | Colours the object: blue close to the splat, red far from it |

What the tools leave behind, you can erase by hand. Click to choose a whole flat surface, or draw around faces with a selection tool, then press ++del++.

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

Be careful with ++ctrl+s++ and **Save**: they write the object over its own file, and the previous version is replaced. ++ctrl+z++ still works
afterwards.

If you want to keep that previous version, choose **Export…** instead. It writes the object under a new name, and leaves the open file as it is.
