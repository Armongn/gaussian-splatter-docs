---
icon: material/rotate-orbit
---

# View and edit

![The View and edit tab](images/view.png){ .pc-shot }

Fly around the scene, select what is in the way and delete it. The bar at the bottom holds the tools, in four groups: history, selection,
placement and cleaning. On the left, the list shows a small picture of each splat. In a narrow window, the buttons at the top show only
their icon. Leave the pointer on one to read what it does.

## Move around

| Gesture | Does |
|---|---|
| Middle button | Pan |
| Wheel, or Alt + right button | Zoom |
| Alt + left button | Orbit |
| Double-click | Orbit around this point |
| Click, then ++period++ or ++f++ | Get close to what is under the pointer and orbit around it |

**Orthographic** removes the perspective, so that lengths can be compared. It stays on when you turn.

The numeric keypad works as in Blender: 1 shows the scene from the front, 3 from the side and 7 from above, and 5 turns the perspective on
or off. See [the whole list](shortcuts.md).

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

**Size** makes what is drawn larger or finer. The slider stops at the normal size, and the button on its right goes back to it.
**Harmonics** goes from 0, which shows the plain colour, to 3, which shows every reflection. None of this changes the exported file.

## Four views

![Top, perspective, front and side at once](images/four.png)

**4 views**, or ++q++, shows the scene from the top, in perspective, from the front and from the side. The four move together, each with its
own grid. Every tool works in the view under the pointer, which is handy for selecting what floats without touching the subject.

## See the film again { #film }

**Camera**, or numpad 0, shows the scene as the camera filmed it. ++space++ plays and pauses.

- On the timeline, the wheel zooms in where the pointer is. A double-click shows the whole film again.
- **−1** and **+1**, or the ++left++ and ++right++ arrows, move by one picture.
- **Add detail from here** makes [one part of the film](convert.md#part) sharper.

## Select and delete

1. Choose a selection tool in the bar at the bottom: rectangle, circle, lasso, polygon, colour, sphere or box.
2. Draw around the points.
3. Press ++del++.

The **Selection mode** group, beside the tools, says what the next selection does: replace the one before, add to it, or remove from it.
++shift++ adds and ++ctrl++ removes, just for one selection. With the last button, what is hidden behind is selected too.

- **The eyedropper** chooses a colour. **Distance from the colour** says how far to go from it: at 0, only the exact colour is taken, and
  higher up, the colours close to it are taken too.
- **Whole thing** takes [a tree, a house or somebody](groups.md#whole) with one click.
- ++h++ hides the selection, and ++shift+h++ shows everything again.

To turn a selection into a [group](groups.md), press ++ctrl+g++.

**Right-click in the view**, without moving the mouse:

- **Export the selection…** writes [a file](export.md) with these points only. The splat does not change.
- **Import a splat…** adds [another splat](groups.md#import) to this one.

++ctrl+z++ brings back the points you have just deleted. **Edit > Bring back every deleted point** brings them all back, even much later.

### With a box or a sphere { #inside }

![A box around the subject, with the outside chosen](images/inside.png)

This is the best way to keep a subject and remove everything around it.

1. Choose **Box** or **Sphere** in the bar at the bottom.
2. Place it: ++t++ moves it, ++r++ rotates the box and ++s++ changes its size. You can also [type or drag the numbers](shortcuts.md#numbers).
3. Press **Inside** or **Outside**. The points on that side are selected and turn yellow. If you move the box, the selection follows.
4. Press **Delete** or ++del++.

To select with several boxes, choose **add** in the **Selection mode** group, then press **Inside** at each place you put the box.

## The picture in the list

Each splat gets a small picture the first time it is opened. To choose it yourself, press **Thumbnail**, frame the view in the square, then
press **Take the picture**.

## Your work is kept

++ctrl+s++ saves the project next to the splat, in a `.gsproj` file. The original splat is never changed. ++ctrl+shift+s++ saves a copy under
another name.

A deleted splat goes to the Windows recycle bin. With **File > Show the recycle bin**, or ++f8++, you can put it back or delete it for good.

See also: [every shortcut](shortcuts.md).
