---
icon: material/web
---


# Un splat dans une page web

Avant tout, [nettoyez](../clean.md) la scène, puis utilisez **Alléger**, car vos visiteurs devront la télécharger. Restez en dessous de
quelques dizaines de mégaoctets.

## Dans une page de votre site { #site }

1. Appuyez sur **Exporter…** et choisissez **Dossier pour un site web**.
2. Dans **Reflets**, **Aucun, le plus petit fichier** suffit souvent.
3. Choisissez le dossier et le nom, puis appuyez sur **Exporter**.
4. Appuyez sur **Copier la ligne**, en bas de la fenêtre.
5. Mettez le dossier entier sur votre site, à côté de votre page.
6. Collez la ligne dans la page, là où le splat doit apparaître :

```html
<iframe src="mon-splat/index.html" title="mon-splat" style="width: 100%; aspect-ratio: 16 / 9; border: 0" allow="fullscreen; xr-spatial-tracking" loading="lazy"></iframe>
```

Le dossier contient tout : la vue 3D, le splat et `exemple.html`, une page qui le montre. Rien n'est chargé depuis un autre site. Pour
exporter de nouveau la même scène, choisissez le même dossier : seuls les fichiers de l'export sont remplacés. Un dossier qui contient autre
chose est refusé.

!!! note "Sur le disque, la page reste vide"
    Un navigateur ne charge ce dossier que depuis un site. Pour l'essayer sans site, utilisez l'autre format, décrit ci-dessous.

## Un seul fichier à envoyer { #file }

1. Appuyez sur **Exporter…** et choisissez **.html, page à ouvrir dans un navigateur**.
2. Double-cliquez sur le fichier pour l'essayer.

Ce fichier contient la scène et sa vue 3D : la personne qui l'ouvre n'a rien à installer. Il est un tiers plus lourd que le dossier.
