---
icon: material/rotate-orbit
---

# View and edit

![The View and edit tab](images/view.png){ .pc-shot }

This is where you fly around your scene, select what is in the way and delete it. Your splats are in the list on the left, each with a small
picture. The tools are in the bar at the bottom, in four groups: history, selection, placement and cleaning. When the window is narrow, the
buttons at the top show only their icon, so leave the pointer on one to read what it does.

## Move around

If you only learn one gesture today, make it the double-click: it chooses the point you turn around.

| Gesture | Does |
|---|---|
| Middle button | Pan |
| Wheel, or Alt + right button | Zoom |
| Alt + left button | Orbit |
| Double-click | Orbit around this point |
| Click, then ++period++ or ++f++ | Get close to what is under the pointer and orbit around it |

A splat opens on the part that was filmed the most. When you get lost, ++shift+f++ takes you back to that view. And as long as the application
stays open, you find each scene as you left it.

The numeric keypad works as in Blender: 1 shows the scene from the front, 3 from the side and 7 from above, and 5 turns the perspective on or
off. The other keys are in [the whole list](shortcuts.md).

Perspective makes it hard to compare two lengths. **Orthographic** removes it, and it does not come back when you turn.

## Change the display { #display }

![The four displays of one scene](images/display.png)

The final picture does not tell you how the splat is made. To see that, change the display with ++shift+1++ to ++shift+5++, in this order:

| Display | Shows |
|---|---|
| **Splats** | The final picture |
| **Points** | The middle of each gaussian |
| **Lines** | Its greatest length |
| **Outlines** | Its edge |
| **Depth** | The distance from the camera, in black and white |

What is drawn can also be made larger or finer with **Size**. A mark shows the normal size: the slider catches on it as it goes by, and the
button on its right goes back to it.
**Harmonics** is about reflections: at 0 you see the plain colour, at 3 you see every reflection. Try all this freely: the exported file does
not change.

For finer work, the menu has two more panels: **View > Histogram of the points** and **View > Colours and position in numbers**.

## Blur and depth { #effects }

![The same view with the lens blur, then in depth](images/effects.png)

Press the eye button, on the right of the view, to open the display options. The **Effects** are at the very top. They only change what you see,
never the splat, and the grid is hidden while one of them is shown.

**Lens blur** works as in a photo: one place is sharp, and what is nearer or farther is blurred. Set its **Strength**, then say where the sharp
place is.

- **Choose in the view** is the most direct: click what has to be sharp. Dragging still turns the view.
- **Sharp distance** is for when you know how far it is from the camera: type the distance.
- **Middle of the view** keeps what is in the centre sharp, even as you move.

In **Depth**, what is near is white and what is far is black. With **Automatic**, the greys adapt to what you see. Without it, you choose the
two distances yourself, **White at** and **Black at**. **Invert** swaps black and white.

## Four views

![Top, perspective, front and side at once](images/four.png)

Press **4 views**, or ++q++, to see the scene from the top, in perspective, from the front and from the side, all at once. The four move
together, each with its own grid.

Every tool works in the view under the pointer. That is handy when something floats in front of the subject: select it in the view where it
stands apart.

## See the film again { #film }

Press **Camera**, or 0 on the numeric keypad, and you see the scene as the camera filmed it. ++space++ plays and pauses.

On the timeline, the wheel zooms in where the pointer is, and a double-click shows the whole film again. To move by one picture, use **−1** and
**+1**, or the ++left++ and ++right++ arrows.

The **Film** slider lays the picture of the film over the splat, exactly where it was taken. At 0% you see the splat alone, at 100% the film
alone. It is the quickest way to see what the splat is missing.

When you come across [a part of the film](convert.md#part) that is not sharp enough, **Add detail from here** makes it sharper.

## Select and delete

1. Choose a selection tool in the bar at the bottom: rectangle, circle, lasso, polygon, colour, sphere or box.
2. Draw around the points.
3. Press ++del++.

You will rarely get everything in one go. Hold ++shift++ to add to what is already selected, or ++ctrl++ to remove from it, just for one
selection. When you have many to make, set this in the **Selection mode** group instead, beside the tools: the next selection can replace the
one before, add to it, or remove from it. The last button of the group also takes what is hidden behind.

Drawing is not always the quickest way.

- To take everything of one colour, use **the eyedropper**. **Distance from the colour** says how far to go from the colour you chose: at 0,
  only that exact colour is taken, and higher up, the colours close to it are taken too.
- To take [a tree, a house or somebody](groups.md#whole) with one click, use **Whole thing**.

When the selection is in the way, ++h++ hides it and ++shift+h++ shows everything again. To find it again later, turn it into a
[group](groups.md) with ++ctrl+g++.

There is more under a **right-click in the view**, as long as you do not move the mouse. **Export the selection…** writes [a file](export.md)
with these points only, without changing the splat. **Import a splat…** adds [another splat](groups.md#import) to this one.

And if you deleted too much, ++ctrl+z++ brings back the points you have just deleted. Even much later, **Edit > Bring back every deleted point**
brings them all back.

### With a box or a sphere { #inside }

![A box around the subject, with the outside chosen](images/inside.png)

To keep a subject and remove everything around it, this is the best way: you put a box around it, and delete what is outside.

1. Choose **Box** or **Sphere** in the bar at the bottom.
2. Place it: ++t++ moves it, ++r++ rotates the box and ++s++ changes its size. To be exact, you can
   [type or drag the numbers](shortcuts.md#numbers).
3. Press **Inside** or **Outside**. The points on that side are selected and turn yellow. You can still move the box, and the selection follows.
4. Press **Delete** or ++del++.

When one box is not enough, choose **add** in the **Selection mode** group, then press **Inside** at each place you put the box.

## Save a picture { #picture }

![The strip of the picture, at the bottom of the view](images/picture.png)

1. Frame the view, with the display and the effects you want.
2. Press **Picture…**, at the top right.
3. Choose **PNG** or **JPEG**, then the size: that of the view, twice or four times as large.
4. Press **Save…**.

You get what you see in the view, without the grid or the tools.

To lay the picture over another one, choose PNG and **Transparent background**: what is empty stays transparent. On a black background, its
brightest edges can look slightly darker.

A size that cannot be chosen is too large for the graphics card.

## The picture in the list

A splat gets its small picture the first time you open it. To choose it yourself, press **Thumbnail**, frame the view in the square, then press
**Take the picture**.

## Right-click in the list { #list-menu }

| Choice | What it does |
| --- | --- |
| **Rename…**, **Duplicate** | Another name, or a copy to try something |
| **Go back to the original splat…** | Forgets your changes and gives back the converted splat |
| **Open the complete version** | With the very distant points that the conversion removes by itself |
| **Show in Explorer** | Opens its folder |
| **Remove from the list** | Hides it here and deletes nothing. **File > Back in the list** brings it back |
| **Move to the recycle bin…** | Deletes the splat, which you can still put back |

## Your work is kept

Press ++ctrl+s++ to save. Your project goes next to the splat, in a `.gsproj` file, and the original splat is never changed. To try something
else without losing this version, press ++ctrl+shift+s++: it saves a copy under another name.

A deleted splat is not lost either, because it goes to the Windows recycle bin. Open **File > Show the recycle bin**, or press ++f8++, to put it
back or to delete it for good.

You will find [every shortcut](shortcuts.md) on a page of its own.
