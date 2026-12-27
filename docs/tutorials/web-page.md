---
icon: material/web
---


# A splat on a web page

First [clean](../clean.md) the scene, then **Lighten** it: your visitors download it. Keep it under a few tens of megabytes.

## In a page of your site { #site }

1. Press **Export…** and choose **Folder for a website**.
2. In **Reflections**, **None, the smallest file** is often enough.
3. Choose the folder and the name, then **Export**.
4. Press **Copy the line**, at the bottom of the window.
5. Put the whole folder on your site, next to your page.
6. Paste the line in the page, where the splat must appear:

```html
<iframe src="my-splat/index.html" title="my-splat" style="width: 100%; aspect-ratio: 16 / 9; border: 0" allow="fullscreen; xr-spatial-tracking" loading="lazy"></iframe>
```

The folder holds everything: the 3D view, the splat and `example.html`, a page that shows it. Nothing is loaded from another site.
To export the same scene again, choose the same folder: only its own files are replaced. A folder that holds something else is refused.

!!! note "On your disk, the page stays empty"
    A browser only loads this folder from a website. To try without a site, use the other format, below.

## A single file to send { #file }

1. Press **Export…** and choose **.html, a page to open in a browser**.
2. Double-click the file to try it.

This file holds the scene and its 3D view: nothing to install for whoever opens it. It is a third larger than the folder.
