---
icon: material/web
---


# A splat on a web page

Your visitors will have to download the scene, so make it light before anything else. [Clean](../clean.md) it, then **Lighten** it, and keep it
under a few tens of megabytes.

## In a page of your site { #site }

1. Press **Export…** and choose **Folder for a website**.
2. Look at **Reflections**: **None, the smallest file** is often enough.
3. Choose the folder and the name, then press **Export**.
4. When it is done, press **Copy the line**, at the bottom of the window.
5. Put the whole folder on your site, next to your page.
6. Paste the line into the page, where you want the splat to appear:

```html
<iframe src="my-splat/index.html" title="my-splat" style="width: 100%; aspect-ratio: 16 / 9; border: 0" allow="fullscreen; xr-spatial-tracking" loading="lazy"></iframe>
```

Everything the page needs is in that folder: the 3D view, the splat and `example.html`, a page that shows it. Nothing is loaded from another
site.

When you change the scene and export it again, choose the same folder. Only the files of the export are replaced, and the ones you added
there stay. splatVincent will not write, however, into a folder that already holds files and that it did not make itself.

!!! note "On your disk, the page stays empty"
    That is normal: a browser only loads this folder from a website. To try the scene without a site, use the other format, just below.

## A single file to send { #file }

1. Press **Export…** and choose **.html, a page to open in a browser**.
2. Double-click the file to try it.

The scene and its 3D view are both inside, so the person who opens the file has nothing to install. In return, it is a third larger than the
folder.
