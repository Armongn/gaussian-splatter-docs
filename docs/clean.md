---
icon: material/broom
---

# Clean

![Before cleaning](images/before.png){ .pc-shot }

A fresh splat often floats in a haze of stray points. **Clean** removes them while you watch.

1. Press **Clean**, the brush in the **Cleaning** group of the bar at the bottom.
2. Press **Automatic**, or move the slider of what must go yourself. At 0, it removes nothing. The view shows the result at once.
3. Press **Apply**.

![The Clean strip](images/clean.png)

| Slider | Removes |
|---|---|
| **Alone** | Points with almost nothing around them |
| **Low overdraw** | What hangs in the void |
| **High overdraw (piled up)** | Points piled up on one another, for a lighter file |
| **Out of context (sky, haze)** | What floats far from everything the pictures could measure |
| **Very blurry** | Points too large to show any detail |

**Out of context** is there only for splats that kept their shots.

**Automatic** looks, for each slider, for the strongest setting that leaves the scene as it was filmed. It takes a few seconds, and nothing is
removed before **Apply**.

!!! tip "Look before you apply"
    If holes appear in the ground or in a wall, move the slider down, to 0 if need be. ++ctrl+z++ brings everything back.

To keep only the subject, remove everything [outside a box or a sphere](view.md#inside). What is left can be selected by hand: the
[four views](view.md#four-views) help a lot.

## Lighten

**Lighten**, next to **Clean**, keeps fewer points, for a smaller file. The view follows the slider, and the strip says how large the file will be.
