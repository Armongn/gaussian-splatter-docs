---
icon: material/export-variant
---

# Export

1. Press **Export…**, or ++ctrl+shift+e++.
2. Choose the format and the folder.

| Format | For |
|---|---|
| `.ply` | Every splat program. The largest file |
| `.sog` | The web: a much smaller file |
| `.spz` | A small file, for programs that read it |
| `.html` | [One page to open in a browser](tutorials/web-page.md), with its own 3D view: a single file to send |
| Folder for a website | [Show the splat in a page of your site](tutorials/web-page.md#site) |
| `.obj` or `.fbx`, mesh | [A 3D object with its texture](#mesh), for Blender, Unreal and others |
| `.fbx`, camera | Only the movement of the camera that filmed, for a 3D program |

Under **Content**, choose the whole splat, what is shown, [the selection](view.md#select-and-delete) or a single [group](groups.md). Deleted points are not exported. The size and position you set are. The [Queue](convert.md#queue) tab keeps the list of the exports, with their
folder.

If a file of the export is already in the folder, its texture included, **Export** becomes **Replace**: nothing is replaced without you knowing.
If an export fails or is stopped, the files that were there stay as they were.

## A mesh with its texture { #mesh }

The splat becomes a surface made of faces, with a single texture picture. It takes one to three minutes, and you can go on meanwhile.

| Setting | Does |
|---|---|
| **Faces** | From 5,000, very light, to 500,000, very heavy |
| **Texture** | From 1k to 8k, square |
| **Colours** | **From the pictures**, sharper, or **From the splat** |
| **Rounding** | Softens the surface, a little or a lot |
| **Regular faces with four sides** | Ticked: squares, easier to edit. Unticked: triangles, closer together where the shape is complex |
| **Relief and estimated roughness** | Two more pictures, so that the object reacts to light. The roughness is an estimate |

The object has Y up. It is in metres once its [real size](measure.md#set-the-real-size) is known; the window tells you when it is not. The sky and what the camera did not see are left out.

Next: [look at the object and clean it](objects.md). [Making it straight from a video](convert.md#object) is possible too.
