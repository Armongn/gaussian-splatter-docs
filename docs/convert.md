---
icon: material/cube-scan
---

# Convert

![The Convert tab](images/convert.png){ .pc-shot }

One video gives one splat. One folder of photos gives one splat.

1. Drop videos, photos or a folder into the frame on the left.
2. Tick what you want to convert.
3. Choose **Low**, **Medium** or **High**. The expected time is written under each.
4. Press **Convert**.

The picture on the right, which the wheel enlarges, becomes sharper as the scene is computed.

| Quality | For |
|---|---|
| Low | Checking that the video works, in minutes |
| Medium | Most scenes |
| High | A large scene, or a close look |

Start with **Low**: if the scene is good, you can then [add detail](#add-detail) to it.

## Pause and resume

**Pause** frees the graphics card and keeps everything already computed. **Resume** starts again from there, even
after the application was closed.

## Change the order { #queue }

- **Convert**, on the line of a source, puts it before all the others.
- **See the queue** shows what is waiting: move up, move down, put first or remove.
- **Cancel the queue** removes everything that waits. Nothing already computed is lost.

## Add detail

1. Right-click a splat in the list.
2. Choose **Add detail**, then the quality.

The training goes on from this splat with larger pictures: the camera positions are not computed again. The first splat
stays in the list.

If the menu says **(from the start)**, this splat did not keep its shots: the whole conversion is done again.

### Stay inside what you kept

If you deleted part of the splat, the window offers **Stay inside what I kept**, ticked beforehand. Every point then goes into what is
left, and the background does not come back. Two ways to limit it:

- **The exact shape**: nothing grows back where you deleted.
- **A straight box**: set it in the 3D view, with **Move**, **Rotate** and **Scale**, then press **Add the detail**.

## Priority to the conversion

Tick it to give the whole graphics card to the conversion: no picture and no 3D while it computes.

## Files accepted

- Videos: `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos: `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- The `.zip` packets of [Splatter Camera](phone.md).
