---
icon: material/cube-scan
---

# Convert

![The Sources tab](images/convert.png){ .pc-shot }

One video gives one splat. So does a folder of photos, and even a single photo. Everything starts in the **Sources** tab.

1. Drop videos, photos or a folder into the frame on the left.
2. Tick what you want to convert.
3. Choose **Low**, **Medium** or **High**. The expected time is written under each.
4. Press **Convert**. The **Queue** tab says how far it is, as a percentage.

The picture on the right, which the wheel enlarges, becomes sharper as the scene is computed.

| Quality | For |
|---|---|
| Low | Checking that the video works, in minutes |
| Medium | Most scenes |
| High | A large scene, or a close look |

Start with **Low**: if the scene is good, you can then [add detail](#add-detail) to it.

## A 3D object directly { #object }

Under **What it gives**, choose **A 3D object (.obj)** or **(.fbx)** instead of **A splat**. The conversion then ends with the mesh and its texture, one to
three minutes more.

- **Settings…** opens [the settings of the object](export.md#mesh).
- **Keep the splat too**: without this box, only the object stays at the end. If it cannot be made, the splat is kept.

See also: [look at a 3D object and clean it](objects.md).

## Pause and resume

**Pause** frees the graphics card and keeps everything already computed. **Resume** starts again from there, even
after the application was closed.

## Stop earlier { #stop }

Is the splat good enough already? **Stop here and keep it** ends it at once, with a short finish. A right-click on it then lets you **Go on** to medium or
high quality, from where it is.

## While it computes { #while }

Two ways, chosen under the qualities, and changed whenever you like:

- **Watch the splat being built**: a picture every few seconds, and the 3D view stays open.
- **Finish as fast as possible**: the whole graphics card for the computing, no picture and no 3D view before the end.

## The queue { #queue }

![The Queue tab](images/queue.png)

The **Queue** tab shows everything being computed: conversions, detail being added, exports, then what has just finished.

- Drag a line to change the order. The cross removes it.
- The tab shows how far the whole queue is: **62 % · 3/4** means that the third conversion of four is under way.
- **Convert**, on the line of a source, puts it before all the others.
- **Cancel the queue** removes everything that waits. Nothing already computed is lost.

## Add detail

1. Right-click a splat in the list.
2. Choose **Add detail to the whole splat**, then the quality.

The training goes on from this splat with larger pictures: the camera positions are not computed again. The first splat
stays in the list.

If the menu says **(from the start)**, this splat did not keep its shots: the whole conversion is done again.

Under the 3D view, a strip follows the computing. **Stop** frees the graphics card and keeps what is done. At the end, the new splat is shown by
itself, seen from where you were.

### On one group only { #group }

To make a single thing finer, such as a door. The rest of the splat does not change.

1. Select it, with a tool or [with one click](groups.md#whole).
2. Choose **Edit > Add detail to the selection only…**. It becomes a [group](groups.md). For a group you already have: right-click it, **Add detail to this
   group only…**.
3. The window names the group and says how long it takes, often less than five minutes. Confirm.

The application chooses the pictures that show this thing from close by, and takes others from the video when they are too few. The group then goes back to
its place, and ++ctrl+z++ brings the old one back.

### On one part of the film { #part }

![A part of the film chosen on the timeline](images/part.png)

1. In **View and edit**, press **Camera**: the scene is seen by the camera that filmed.
2. Go through the film to what is not sharp enough, then press **Add detail from here**.
3. Set the length of the part on the timeline. A right click adds another one.
4. Press **Apply**.

Only what this part shows gets more detail: a few minutes are enough. The stripes mark the moments of the film that did not find their place
in the scene, choose next to them. If it fails, **Change…** opens its settings again.

### Stay inside what you kept

If you deleted part of the splat, the window offers **Stay inside what I kept**, ticked beforehand. Every point then goes into what is
left, and the background does not come back. Two ways to limit it:

- **The exact shape**: nothing grows back where you deleted.
- **A straight box**: set it in the 3D view, with **Move**, **Rotate** and **Scale**, then press **Add the detail**.

## One photo, or a few { #photos }

A single photo gives a scene with depth, right in front of you: you can lean into it, not walk around it. Two to nine photos taken one step apart
give more. It takes about a minute.

A right-click on a set of photos lets you **add pictures**, even from another folder, and **take some out**. The files stay where they are. Then
convert again.

A photo that cannot be read, empty or damaged, is left out, and its name is shown. The others are converted.

Up to 100 photos taken here and there, on different days or with different phones, are compared more closely when they do not fit together at
first: about 5 minutes more for 40 photos. Those that still do not fit are left out, and their names are shown.

To go around a subject, film it.

## The sky { #sky }

In a scene filmed outside, the sky is laid far behind, instead of floating as a haze around the subject. **Advanced settings > Lay the sky far
behind the scene** turns this off.

## Remove from the list { #remove }

Right-click a splat, **Remove from the list**: it is no longer shown, but its files stay. **File > Put back in the list** brings it back.

## Files accepted

- Videos: `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos: `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- The `.zip` packets of [easySplatCamera](phone.md).
