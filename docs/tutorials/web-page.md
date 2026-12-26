---
icon: material/web
---


# A splat on a web page

One `.html` file holds the scene and its 3D view: nothing to install for whoever opens it.

1. [Clean](../clean.md) the scene. **Lighten** makes the file smaller.
2. Press **Export…** and choose **.html, a page to open in a browser**.
3. In **Reflections**, **None, the smallest file** is often enough.
4. Choose the folder, then **Export**.
5. Double-click the file to try it.

To put it online, upload the file to your site like any other page. To show it inside a page of yours:

```html
<iframe src="my-splat.html" style="width: 100%; height: 600px; border: 0" allowfullscreen></iframe>
```

!!! tip "The size of the file"
    Visitors download the whole scene before they see it. Keep it under a few tens of megabytes.
