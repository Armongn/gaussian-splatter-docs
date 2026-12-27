---
icon: material/select-group
---

# Groups

![The groups of a splat, on the right of the view](images/groups.png){ .pc-shot }

A group holds the points of one thing: a door, a tree, a piece of furniture. It can be hidden, moved and exported on its own.

## Make a group

1. [Select the points](view.md#select-and-delete), or [a whole thing with one click](#whole).
2. Press ++ctrl+g++. The list of groups opens on the right.

A point is in one group only. Those without any are in **The rest**.

- **A click** on a group selects its points. ++shift++ adds another one, ++ctrl++ removes it.
- **The eye** hides it. With ++alt++, it hides all the rest.

What is hidden is not selected, deleted or exported with the rest.

## Right-click a group

| Choice | Does |
|---|---|
| **Show only this one** | Hides all the rest |
| **Add the selection to it**, **Take the selection out of it** | Changes its points |
| **Rename** | Gives it another name |
| **Add detail to this group only…** | [Makes it finer](convert.md#group); the rest does not change |
| **Save as a splat of its own…** | A new splat, with this group alone |
| **Export…** | [A file](export.md), with this group alone |
| **Merge the selected groups** | One group, named after the first |
| **Undo the group** | Its points stay. Also with ++ctrl+shift+g++ |

## Select a whole thing { #whole }

![A thing selected with one click](images/whole.png)

1. Press **Whole thing**, in the **Cleaning** group of the bar at the bottom.
2. Click a tree, a house, somebody. The view goes round it, then the thing turns yellow.
3. Too much, or not enough? **Part**, **Thing** and **Larger** change what is taken. ++shift++ + click adds another thing, ++ctrl++ + click removes it.
4. Press **Make a group**.

## Move, rotate, scale { #transformations }

Select a group, then press ++t++, ++r++ or ++s++. With nothing selected, the whole scene moves.

Under its name, the list then shows its position, its rotation and its size. Change a number, or clear it with the cross: the group goes back.

**Edit > Apply the transformations…** makes today's place the new start: the numbers go back to zero and nothing moves. The same window can also take the
deleted points out for good, for a lighter splat.

## Add another splat { #import }

**Import a splat…**, at the top of the list or with a right-click in the view, makes another splat a group of this one. A splat of the same scene comes at its place; any other, in the middle
of the view. Place it with ++t++, ++r++ and ++s++. Its file does not change.
