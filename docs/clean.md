---
icon: material/broom
---

# Clean

![Before cleaning](images/before.png){ .pc-shot }

Do not worry if your first splat floats in a haze of stray points: it often happens, and **Clean** removes them while you watch.

1. Press **Clean**, the brush in the **Cleaning** group of the bar at the bottom.
2. Press **Automatic**, or choose what must go yourself by moving its slider. The view shows the result at once. At 0, a slider removes nothing.
3. Press **Apply**. Until then, nothing is removed.

![The Clean strip](images/clean.png)

| Slider | Removes |
|---|---|
| **Alone** | Points with almost nothing around them |
| **Overdraw kept** | At the left end, what hangs in the void. At the right end, the points piled up on each other, for a lighter file |
| **Out of context (sky, haze)** | What floats far from everything the pictures could measure |
| **Very blurry** | Points too large to show any detail |

**Out of context** does not appear when the splat did not keep its shots.

**Automatic** takes a few seconds, because it tries to go as far as possible with each slider while leaving the scene as it was filmed.

!!! tip "Look before you apply"
    A smooth wall or a window pane can go with **Very blurry** and **Out of context**. Holes in the ground or in a wall mean that too much is
    being removed. Move the slider down, to 0 if need be. ++ctrl+z++ brings everything back.

To keep only the subject, do not bother cleaning everything around it. Remove what is [outside a box or a sphere](view.md#inside), then select
by hand whatever is left. The [four views](view.md#four-views) help a lot with that.

## Lighten

Once the splat is clean, you may still find its file too large. **Lighten**, next to **Clean**, keeps fewer points. The view follows as you move
the slider, and the strip says how large the file will be.

## Only a part

To clean or lighten one part and leave the rest alone, select its points first. **Clean** and **Lighten** then only touch those, and the strip
says **Remove from the selection**.

## Keep one wall { #wall }

![A wall found with one click](images/wall.png)

1. Press **Wall**, in the same group, then click a wall.
2. Set **Depth kept** deep enough to include its windows and their sills.
3. Press **In front** or **Behind** to select what is not the wall, then press ++del++.

To look at this wall straight on, press **Straight, facing**. The whole scene turns, so that the wall is upright and faces you in the front
view.
