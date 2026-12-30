---
icon: material/select-group
---

# Groups

![The groups of a splat, on the right of the view](images/groups.png){ .pc-shot }

Suppose you want to hide a tree, move a piece of furniture, or export a door without the rest of the house. Put its points in a group, and you can do all
that to this one thing.

## Make a group

1. [Select the points](view.md#select-and-delete), or [a whole thing with one click](#whole).
2. Press ++ctrl+g++. The list of groups opens on the right.

Now click the group in the list whenever you want to select its points. ++shift++ adds another group, and ++ctrl++ removes it. If a group is in your way,
press **the eye** to hide it. Press it with ++alt++, and it hides all the rest instead. What is hidden is not selected, deleted or exported with the rest.

A point can only be in one group. The points that are in no group are in **The rest**.

## Right-click a group

| Choice | Does |
|---|---|
| **Show only this one** | Hides all the rest |
| **Add the selection to it**, **Take the selection out of it** | Changes its points |
| **Rename** | Gives it another name |
| **Add detail to this group only…** | [Makes it finer](convert.md#group); the rest does not change |
| **Save as a splat of its own…** | Makes a new splat with this group alone |
| **Export…** | Writes [a file](export.md) with this group alone |
| **Merge the selected groups** | Makes them one group, named after the first |
| **Undo the group** | Removes the group but keeps its points. ++ctrl+shift+g++ does the same |

## Select a whole thing { #whole }

![A thing selected with one click](images/whole.png)

Drawing around a tree takes patience. It is quicker to click it.

1. Press **Whole thing**, in the **Cleaning** group of the bar at the bottom.
2. Click a tree, a house or somebody. The view goes round it, then the thing turns yellow.
3. If it takes too much, or not enough, try **Part**, **Thing** or **Larger**. You can also add another thing with ++shift++ + click, and remove it with
   ++ctrl++ + click.
4. Press **Make a group**.

## Move, rotate, scale { #transformations }

Select the group first, because with nothing selected the whole scene moves. Then press ++t++ to move it, ++r++ to rotate it or ++s++ to scale it.

The list then shows its position, its rotation and its size, under its name. Change a number there if you want to be exact, or clear it with the cross to
put the group back as it was.

When everything is where it should be, choose **Edit > Apply the transformations…**. The current placement becomes the new starting point: the numbers go
back to zero and nothing moves. The same window can also take the deleted points out for good, which makes the splat lighter.

## Add another splat { #import }

You can bring two splats together, for example a house and a tree filmed another day. Press **Import a splat…**, at the top of the list, or right-click in
the view.

The new one arrives as a group. If it is from the same scene, it is already in its right place. If not, it is in the middle of the view, and you place it
with ++t++, ++r++ and ++s++. The file you imported does not change.
