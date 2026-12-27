---
icon: material/rotate-orbit
---

# View and edit

![The View and edit tab](images/view.png){ .pc-shot }

Fly around the scene, select what is in the way and delete it. The bar at the bottom holds the tools, in four groups: history, selection,
placement, cleaning. On the left, the list shows a small picture of each splat. In a narrow window, the buttons at the top keep only their
drawing: leave the pointer on one to read what it does.

## Move around

| Gesture | Does |
|---|---|
| Middle button | Pan |
| Wheel, or Alt + right button | Zoom |
| Alt + left button | Orbit |
| Double-click | Orbit around this point |
| Click, then ++period++ or ++f++ | Get close to what is under the pointer and orbit around it |

**Orthographic** removes the perspective, so that lengths can be compared. It stays on when you turn.

The numeric keypad works as in Blender: 1 from the front, 3 from the side, 7 from above, 5 for the perspective. [The whole list](shortcuts.md).

A splat opens on the part that was filmed the most. ++shift+f++ comes back to that view. As long as the application stays open, each scene comes
back as you left it.

## Change the display { #display }

![The four displays of one scene](images/display.png)

| Display | Shows |
|---|---|
| **Splats** | The final picture |
| **Points** | The middle of each gaussian |
| **Lines** | Its greatest length |
| **Outlines** | Its edge |

**Size** makes what is drawn larger or finer. The slider stops at the normal size, and the button on its right goes back to it. **Harmonics** goes
from 0, the plain colour, to 3, every reflection. None of this changes the exported file.

## Four views

![Top, perspective, front and side at once](images/four.png)

**4 views**, or ++q++, shows the scene from the top, in perspective, from the front and from the side. The four move together,
each with its own grid. Every tool works in the view under the pointer: handy to select what floats without touching the subject.

## See the film again { #film }

**Camera**, or numpad 0, shows the scene as the camera filmed it. ++space++ plays and pauses.

- The wheel, on the timeline, enlarges it where the pointer is. A double-click shows the whole film again.
- **−1** and **+1**, or the ++left++ and ++right++ arrows, move by one picture.
- **Add detail from here** makes [one part of the film](convert.md#part) sharper.

## Select and delete

1. Choose a selection tool in the bar at the bottom: rectangle, circle, lasso, polygon, colour, sphere or box.
2. Draw around the points.
3. Press ++del++.

The **Selection mode** group, beside the tools, says what the next selection does: replace the one before, add to it, or remove from it.
++shift++ adds and ++ctrl++ removes, just for one time. The last button also selects what is hidden behind.

- **The eyedropper** chooses a colour. **Distance from the colour** says how far: at 0, only the exact colour; higher, those close to it.
- **Whole thing** takes [a tree, a house or somebody](groups.md#whole) with one click.
- ++h++ hides the selection, ++shift+h++ shows everything again.

A selection can become a [group](groups.md): ++ctrl+g++.

**Right-click in the view**, without moving the mouse:

- **Export the selection…** writes [a file](export.md) with these points only. The splat does not change.
- **Import a splat…** adds [another splat](groups.md#import) to this one.

++ctrl+z++ brings the points back. **Edit > Bring back every deleted point** brings them all back, even much later.

### With a box or a sphere { #inside }

![A box around the subject, with the outside chosen](images/inside.png)

Best to keep a subject and remove everything around it.

1. Choose **Box** or **Sphere** in the bar at the bottom.
2. Place it with ++t++ to move, ++r++ to rotate the box, ++s++ to change its size. The numbers can be [typed or dragged](shortcuts.md#numbers).
3. Press **Inside** or **Outside**. The points of that side are selected, and turn yellow. If you move the box, the selection follows.
4. Press **Delete** or ++del++.

To select with several boxes, choose **add** in the **Selection mode** group, then press **Inside** at each place.

## The picture in the list

Each splat gets a small picture the first time it is opened. To choose it: **Thumbnail**, frame the view in the square, then
**Take the picture**.

## Your work is kept

++ctrl+s++ saves the project next to the splat, in a `.gsproj` file. The original splat is never changed. ++ctrl+shift+s++ saves a copy under
another name.

A deleted splat goes to the Windows recycle bin. **File > Show the recycle bin**, or ++f8++, puts it back or deletes it for good.

See also: [every shortcut](shortcuts.md).
