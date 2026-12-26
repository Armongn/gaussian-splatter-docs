# Convert

![The Convert tab](images/convert.png)

1. Drop videos, photos or a folder into the frame on the left. One video gives one splat; one folder of photos gives one splat.
2. Tick what you want to convert.
3. Choose **Low**, **Medium** or **High**. The expected time is written under each.
4. Press **Convert**.

The picture on the right becomes sharper as the scene is computed. **Explore in 3D** opens the latest version without stopping
the conversion.

| Quality | For |
|---|---|
| Low | Checking that the video works, in minutes |
| Medium | Most scenes |
| High | A large scene, or a close look |

Start with **Low**: if the scene is good, you can then [add detail](#add-detail) to it.

## Pause and resume

**Pause** frees the graphics card and keeps everything already computed. **Resume** starts again from there, even
after the application was closed.

## Add detail

1. Right-click a splat in the list.
2. Choose **Add detail**, then the quality.

The training goes on from this splat with larger pictures: the camera positions are not computed again. The first splat
stays in the list.

If the menu says **(from the start)**, this splat did not keep its shots: the whole conversion is done again.

## Priority to the conversion

Tick it to give the whole graphics card to the conversion: no picture and no 3D while it computes.

## Files accepted

- Videos: `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos: `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- The `.zip` packets of [Splatter Camera](phone.md).
