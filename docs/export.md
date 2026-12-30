---
icon: material/export-variant
---

# Export

1. Press **Export…**, or ++ctrl+shift+e++.
2. Choose the format and the folder.

If you do not know which format to take, keep `.ply`, which every splat program reads. The others each have a reason to exist:

| Format | For |
|---|---|
| `.ply` | Every splat program. The largest file |
| `.sog` | The web: a much smaller file |
| `.spz` | A small file, for programs that read it |
| `.html` | [One page to open in a browser](tutorials/web-page.md), with its own 3D view: a single file to send |
| Folder for a website | [Show the splat in a page of your site](tutorials/web-page.md#site) |
| `.obj` or `.fbx`, mesh | [A 3D object with its texture](#mesh), for Blender, Unreal and others |
| `.fbx`, camera | Only the movement of the camera that filmed, for a 3D program |

You do not have to export everything. Under **Content**, choose the whole splat, what is shown, [the selection](view.md#select-and-delete) or a single
[group](groups.md). The points you deleted are not exported, but the size and position you set are kept.

There is no danger of overwriting something by accident. If one of the files of the export, even its texture, is already in the folder, **Export**
becomes **Replace**. And if an export fails or is stopped, the files that were there stay as they were.

The [Queue](convert.md#queue) tab keeps the list of the exports, with their folder, for the day you no longer know where you put a file.

## A mesh with its texture { #mesh }

For a 3D program, you can turn the splat into a surface made of faces, with a single texture picture. It takes one to three minutes, and you can go on
working in the meantime.

| Setting | Does |
|---|---|
| **Faces** | From 5,000, very light, to 500,000, very heavy |
| **Texture** | From 1k to 8k, square |
| **Colours** | **From the pictures**, sharper, or **From the splat** |
| **Rounding** | Softens the surface, a little or a lot |
| **Regular faces with four sides** | Ticked: squares, easier to edit. Unticked: triangles, closer together where the shape is complex |
| **Relief and estimated roughness** | Two more pictures, so that the object reacts to light. The roughness is an estimate |

The object is in metres if the scene has its [real size](measure.md#set-the-real-size). If it does not, the window tells you. In the object, the Y axis
points up. Do not look for the sky, or for what the camera did not see: they are left out.

When it is ready, you can [look at the object and clean it](objects.md). Next time, you may prefer to [make it straight from a video](convert.md#object).
