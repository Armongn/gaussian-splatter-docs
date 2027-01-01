---
icon: material/cube-scan
---

# Convert

![The Sources tab](images/convert.png){ .pc-shot }

Give splatVincent a video and you get a splat. A folder of photos works too, and so does a single photo. It all starts in the **Sources** tab.

1. Drop your videos, your photos or a whole folder into the frame on the left.
2. Tick what you want to convert.
3. Choose **Low**, **Medium** or **High**. The time each one should take is written under it.
4. Press **Convert**. The **Queue** tab tells you how far it has got, as a percentage.

While you wait, the picture on the right becomes sharper as the scene is computed. Turn the wheel over it to see it larger.

Not sure which quality to choose? Start with **Low**, then [add detail](#add-detail) if the scene is good.

| Quality | For |
|---|---|
| Low | Checking in a few minutes that the video works |
| Medium | Most scenes |
| High | A large scene, or one you will look at closely |

## A 3D object directly { #object }

Perhaps what you need in the end is not a splat but a mesh, for a 3D program. Ask for it straight away: under **Convert to**, choose
**A 3D object (.obj)** or **(.fbx)** instead of **A splat**. The conversion then ends by making the mesh and its texture. Allow one to three
minutes more.

**Settings…** lets you choose [how the object is made](export.md#mesh). Tick **Keep the splat too** if you want both, because otherwise only the
object stays at the end. And if the object cannot be made, you still have the splat.

The next step is to [look at the object and clean it](objects.md).

## Pause and resume

When you need the graphics card for something else, press **Pause**. Everything already computed is kept, and **Resume** starts again from
there, even if you closed the application in between.

## Stop earlier { #stop }

You may find the splat good enough before the end. In that case, press **Stop here and keep it**: the conversion ends at once, with a short
finishing step. It is not a final choice. Later, a right-click on this splat lets you **Go on** to medium or high quality from where it stopped.

What is kept is the last save, and the application makes one regularly. Rest the mouse on the button: it tells you which step that is, and how soon
the splat will be ready.

## While it computes { #while }

Some people like to watch, others just want it done. You choose under the qualities, and you can change your mind whenever you like.

With **Watch the splat being built**, a new picture appears every few seconds and the 3D view stays open. With **Finish as fast as possible**,
the whole graphics card is used for the computing, so you have no picture and no 3D view before the end.

## The queue { #queue }

![The Queue tab](images/queue.png)

Conversions, detail being added, exports: everything being computed is in the **Queue** tab, followed by what has just finished.

Drag a line to change the order, or click its cross to remove it. When something cannot wait, press **Convert** on the line of that source, and
it goes before all the others.

There is no need to open the tab to see where things stand, because its title shows the progress of the whole queue. **62 % · 3/4** means that
the third conversion of four is under way.

**Cancel the queue** removes everything that is waiting, but nothing already computed is lost. To undo it, press **Bring the queue back** in the
message that appears.

## Add detail

A good splat can still be a little soft. You do not have to convert it again: give it more detail.

1. Right-click it in the list.
2. Choose **Add detail to the whole splat**, then the quality.

The computing goes on from this splat, with larger pictures. splatVincent already knows where the camera was, so it does not work that out again.
You get a new splat, and the first one stays in the list.

If the menu says **(from the start)**, this splat did not keep its shots, and the whole conversion has to be done again.

A strip under the 3D view shows the progress. Its **Stop** button frees the graphics card before the end, and keeps what is done. When it is
finished, the new splat opens by itself, seen from where you were.

### On one group only { #group }

Sometimes only one thing matters, such as a door. Make that one finer: the rest of the splat does not change.

1. Select it, with a tool or [with one click](groups.md#whole).
2. Choose **Edit > Add detail to the selection only…**. The selection becomes a [group](groups.md). If you already have a group, right-click
   it and choose **Add detail to this group only…**.
3. The window names the group and says how long it will take, often less than five minutes. Confirm.

splatVincent looks for the pictures that show this thing from close up, and goes back to the video for more when there are too few. The finer
version then takes the place of the old one. If you liked the old one better, ++ctrl+z++ brings it back.

### On one part of the film { #part }

![A part of the film chosen on the timeline](images/part.png)

1. In **View and edit**, press **Camera**. You now see the scene through the camera that filmed it.
2. Go through the film until you reach what is not sharp enough, then press **Add detail from here**.
3. Set the length of the part on the timeline. A right-click adds another part.
4. Press **Apply**.

A few minutes are enough, because only what this part shows gets more detail.

You may see stripes on the timeline. They mark the moments of the film that did not find their place in the scene, so choose a part next to
them. If adding the detail fails, **Change…** opens its settings again.

### Stay inside what you kept

You have deleted the background, and you do not want to see it come back with the new detail. That is what **Stay inside what I kept** is for.
When you have deleted part of the splat, the window offers it, already ticked, and every point then goes into what is left. It only needs to
know where the limit is.

- **The exact shape** follows what you deleted, and nothing grows back there.
- **A straight box** is for you to set in the 3D view, with **Move**, **Rotate** and **Scale**. Press **Add the detail** when it is in place.
  What you had deleted inside the box may come back.

## Convert again { #again }

Did you start in low quality, tidy the scene, and now want medium quality? Your edits come along: what you deleted, your groups, where they are,
their colours and the size of the scene are all there on the new splat.

- **Replace** then moves the old splat to the recycle bin.
- **Keep both** leaves it in the list, with a number.

If the two splats do not line up, the old one always stays, with your edits, and the application tells you.

## One photo, or a few { #photos }

From a single photo, you get a scene with depth, right in front of you. You can lean into it, but not walk around it. Two to nine photos taken
one step apart show more. The computing takes about a minute.

For a photo you forgot, or one too many, right-click the set to **add pictures**, even from another folder, or to **take some out**. The files
stay where they are. Then convert the set again.

A photo that is empty or damaged does not stop the others: splatVincent leaves it out, shows you its name and converts the rest.

Photos taken here and there, on different days or with different phones, do not always fit together at first. For sets of up to 100 photos,
splatVincent then compares them more closely, so allow about 5 minutes more for 40 photos. Those that still do not fit are left out, and you see
their names.

To go all around a subject, a film is the better choice.

## The sky { #sky }

When you film outside, splatVincent lays the sky far behind the scene. Otherwise it would float as a haze around the subject. If you do not want
this, untick **Advanced settings > Lay the sky far behind the scene**.

## Remove from the list { #remove }

When the list gets long, right-click a splat and choose **Remove from the list**. You no longer see it, but its files are still there, and
**File > Back in the list** brings it back.

## Files accepted

- Videos: `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos: `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- The `.zip` packets of [splatVincent Camera](phone.md).
