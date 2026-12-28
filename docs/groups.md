---
icon: material/select-group
---

# Groups

![The groups of a splat, on the right of the view](images/groups.png){ .pc-shot }

A group holds the points of one thing, such as a door, a tree or a piece of furniture. It can be hidden, moved and exported on its own.

## Make a group

1. [Select the points](view.md#select-and-delete), or [a whole thing with one click](#whole).
2. Press ++ctrl+g++. The list of groups opens on the right.

A point can only be in one group. The points that are in no group are in **The rest**.

- **A click** on a group selects its points. ++shift++ adds another group, and ++ctrl++ removes it.
- **The eye** hides it. With ++alt++, it hides all the rest.

What is hidden is not selected, deleted or exported with the rest.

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

1. Press **Whole thing**, in the **Cleaning** group of the bar at the bottom.
2. Click a tree, a house or somebody. The view goes round it, then the thing turns yellow.
3. If too much is taken, or not enough, change it with **Part**, **Thing** and **Larger**. ++shift++ + click adds another thing, and
   ++ctrl++ + click removes it.
4. Press **Make a group**.

## Move, rotate, scale { #transformations }

Select a group, then press ++t++, ++r++ or ++s++. With nothing selected, the whole scene moves.

The list then shows the position, the rotation and the size of the group under its name. You can change a number, or clear it with the cross
to put the group back as it was.

**Edit > Apply the transformations…** makes the current placement the new starting point: the numbers go back to zero and nothing moves. In
the same window, you can also take the deleted points out for good, which makes the splat lighter.

## Add another splat { #import }

**Import a splat…**, at the top of the list or with a right-click in the view, adds another splat to this one, as a group. A splat of the
same scene arrives in its right place, and any other one in the middle of the view. You can then place it with ++t++, ++r++ and ++s++. The
imported file does not change.
