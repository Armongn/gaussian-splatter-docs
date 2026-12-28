---
icon: material/cube-scan
---

# Convert

![The Sources tab](images/convert.png){ .pc-shot }

One video gives one splat. So does a folder of photos, and even a single photo. Everything starts in the **Sources** tab.

1. Drop videos, photos or a folder into the frame on the left.
2. Tick what you want to convert.
3. Choose **Low**, **Medium** or **High**. The expected time is written under each.
4. Press **Convert**. The **Queue** tab shows the progress as a percentage.

The picture on the right becomes sharper as the scene is computed. You can enlarge it with the wheel.

| Quality | For |
|---|---|
| Low | Checking in a few minutes that the video works |
| Medium | Most scenes |
| High | A large scene, or one you will look at closely |

Start with **Low**: if the scene is good, you can then [add detail](#add-detail) to it.

## A 3D object directly { #object }

Under **Convert to**, choose **A 3D object (.obj)** or **(.fbx)** instead of **A splat**. The conversion then ends by making the mesh and
its texture, which takes one to three minutes more.

- **Settings…** opens [the settings of the object](export.md#mesh).
- **Keep the splat too**: if this box is not ticked, only the object stays at the end. If the object cannot be made, the splat is kept.

See also: [look at a 3D object and clean it](objects.md).

## Pause and resume

**Pause** frees the graphics card and keeps everything already computed. **Resume** starts again from there, even if you closed the
application in between.

## Stop earlier { #stop }

If the splat is already good enough, **Stop here and keep it** ends the conversion at once, with a short finishing step. Later, a
right-click on this splat lets you **Go on** to medium or high quality from where it stopped.

## While it computes { #while }

There are two ways to work. You choose one under the qualities, and you can change it whenever you like:

- **Watch the splat being built**: you see a new picture every few seconds, and the 3D view stays open.
- **Finish as fast as possible**: the whole graphics card is used for the computing, with no picture and no 3D view before the end.

## The queue { #queue }

![The Queue tab](images/queue.png)

The **Queue** tab shows everything being computed (conversions, detail being added, exports), then what has just finished.

- Drag a line to change the order, or click its cross to remove it.
- The tab itself shows the progress of the whole queue: **62 % · 3/4** means that the third conversion of four is under way.
- **Convert**, on the line of a source, puts it before all the others.
- **Cancel the queue** removes everything that is waiting. Nothing already computed is lost, and **Bring the queue back**, in the message
  that appears, undoes it.

## Add detail

1. Right-click a splat in the list.
2. Choose **Add detail to the whole splat**, then the quality.

The training goes on from this splat with larger pictures, and the camera positions are not computed again. The first splat stays in the
list.

If the menu says **(from the start)**, this splat did not keep its shots, so the whole conversion is done again.

Under the 3D view, a strip shows the progress. **Stop** frees the graphics card and keeps what is done. At the end, the new splat opens
automatically, seen from where you were.

### On one group only { #group }

You can make a single thing finer, such as a door, without changing the rest of the splat.

1. Select it, with a tool or [with one click](groups.md#whole).
2. Choose **Edit > Add detail to the selection only…**. The selection becomes a [group](groups.md). If you already have a group, right-click
   it and choose **Add detail to this group only…**.
3. The window names the group and says how long it will take, often less than five minutes. Confirm.

The application chooses the pictures that show this thing from close up, and takes more from the video when there are too few. The new
version of the group then takes the place of the old one, which ++ctrl+z++ brings back.

### On one part of the film { #part }

![A part of the film chosen on the timeline](images/part.png)

1. In **View and edit**, press **Camera**: you see the scene through the camera that filmed it.
2. Go through the film until you reach what is not sharp enough, then press **Add detail from here**.
3. Set the length of the part on the timeline. A right-click adds another part.
4. Press **Apply**.

Only what this part shows gets more detail, so a few minutes are enough. On the timeline, stripes mark the moments of the film that did not
find their place in the scene: choose a part next to them. If adding the detail fails, **Change…** opens its settings again.

### Stay inside what you kept

If you deleted part of the splat, the window offers **Stay inside what I kept**, which is already ticked. Every point then goes into what is
left, and the background does not come back. There are two ways to set the limit:

- **The exact shape**: nothing grows back where you deleted.
- **A straight box**: set it in the 3D view, with **Move**, **Rotate** and **Scale**, then press **Add the detail**.

## One photo, or a few { #photos }

A single photo gives a scene with depth, right in front of you: you can lean into it, but not walk around it. Two to nine photos taken one
step apart give more. The computing takes about a minute.

A right-click on a set of photos lets you **add pictures**, even from another folder, and **take some out**. The files stay where they are.
Then convert the set again.

A photo that cannot be read, because it is empty or damaged, is left out and its name is shown. The others are converted.

Photos taken here and there, on different days or with different phones, do not always fit together at first. For sets of up to 100 photos,
the application then compares them more closely, which takes about 5 minutes more for 40 photos. Those that still do not fit are left out,
and their names are shown.

If you want to go all around a subject, film it instead.

## The sky { #sky }

In a scene filmed outside, the sky is laid far behind, instead of floating as a haze around the subject. If you do not want this, untick
**Advanced settings > Lay the sky far behind the scene**.

## Remove from the list { #remove }

Right-click a splat and choose **Remove from the list**. It is no longer shown, but its files stay. **File > Back in the list** brings it back.

## Files accepted

- Videos: `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos: `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- The `.zip` packets of [easySplatCamera](phone.md).
