---
icon: material/broom
---

# Clean

![Before cleaning](images/before.png){ .pc-shot }

A fresh splat often floats in a haze of stray points. **Clean** removes them while you watch.

1. Press **Clean**, the brush in the **Cleaning** group of the bar at the bottom.
2. Press **Automatic**, or move the slider for what must go yourself. At 0, a slider removes nothing. The view shows the result at once.
3. Press **Apply**.

![The Clean strip](images/clean.png)

| Slider | Removes |
|---|---|
| **Alone** | Points with almost nothing around them |
| **Overdraw kept** | At the left end, what hangs in the void. At the right end, the points piled up on each other, for a lighter file |
| **Out of context (sky, haze)** | What floats far from everything the pictures could measure |
| **Very blurry** | Points too large to show any detail |

**Out of context** only appears for splats that kept their shots.

For each slider, **Automatic** looks for the strongest setting that leaves the scene as it was filmed. This takes a few seconds, and nothing
is removed until you press **Apply**.

!!! tip "Look before you apply"
    If holes appear in the ground or in a wall, move the slider down, to 0 if need be. ++ctrl+z++ brings everything back.

To keep only the subject, remove everything [outside a box or a sphere](view.md#inside). Whatever is left to remove can be selected by hand,
and the [four views](view.md#four-views) help a lot.

## Lighten

**Lighten**, next to **Clean**, keeps fewer points, for a smaller file. The view follows the slider, and the strip says how large the file will be.

## Only a part

When points are selected, **Clean** and **Lighten** only touch those. The strip then says **Remove from the selection**.

## Keep one wall { #wall }

![A wall found with one click](images/wall.png)

1. Press **Wall**, in the same group, then click a wall.
2. Set **Depth kept** deep enough to include its windows and their sills.
3. Press **In front** or **Behind** to select what is not the wall, then press ++del++.

**Straight, facing** turns the whole scene so that the wall is upright and faces you in the front view.
