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

Deleted points are not exported. The size and position you set are. The [Queue](convert.md#queue) tab keeps the list of the exports, with their
folder.

If a file of the export is already in the folder, its texture included, **Export** becomes **Replace**: nothing is replaced without you knowing.
If an export fails or is stopped, the files that were there stay as they were.

## A mesh with its texture { #mesh }

The splat becomes a surface made of four-sided faces, with a single texture picture. It takes one to three minutes, and you can go on meanwhile.

| Setting | Does |
|---|---|
| **Faces** | From 5,000, very light, to 500,000, very heavy |
| **Texture** | From 1k to 8k, square |
| **Colours** | **From the pictures**, sharper, or **From the splat** |

The object has Y up. It is in metres once its [real size](measure.md#set-the-real-size) is known; the window tells you when it is not. The sky and what the camera did not see are left out.
