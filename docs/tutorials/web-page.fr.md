---
icon: material/web
---


# Un splat dans une page web

Vos visiteurs devront télécharger la scène : commencez donc par la rendre légère. [Nettoyez-la](../clean.md), utilisez ensuite **Alléger**, et
restez en dessous de quelques dizaines de mégaoctets.

## Dans une page de votre site { #site }

1. Appuyez sur **Exporter…** et choisissez **Dossier pour un site web**.
2. Regardez **Reflets** : **Aucun, le plus petit fichier** suffit souvent.
3. Choisissez le dossier et le nom, puis appuyez sur **Exporter**.
4. Quand c'est fini, appuyez sur **Copier la ligne**, en bas de la fenêtre.
5. Mettez le dossier entier sur votre site, à côté de votre page.
6. Collez la ligne dans la page, là où le splat doit apparaître :

```html
<iframe src="mon-splat/index.html" title="mon-splat" style="width: 100%; aspect-ratio: 16 / 9; border: 0" allow="fullscreen; xr-spatial-tracking" loading="lazy"></iframe>
```

Tout ce qu'il faut à la page est dans ce dossier : la vue 3D, le splat et `exemple.html`, une page qui le montre. Rien n'est chargé depuis un
autre site.

Quand vous modifiez la scène et l'exportez de nouveau, choisissez le même dossier. Seuls les fichiers de l'export sont remplacés, et ceux que vous y avez
ajoutés restent. En revanche, splatVincent refuse d'écrire dans un dossier déjà rempli qu'il n'a pas fait lui-même.

!!! note "Sur le disque, la page reste vide"
    C'est normal : un navigateur ne charge ce dossier que depuis un site. Pour essayer la scène sans site, prenez l'autre format, juste en
    dessous.

## Un seul fichier à envoyer { #file }

1. Appuyez sur **Exporter…** et choisissez **.html, page à ouvrir dans un navigateur**.
2. Double-cliquez sur le fichier pour l'essayer.

La scène et sa vue 3D sont dedans : la personne qui ouvre le fichier n'a rien à installer. En contrepartie, il est un tiers plus lourd que le
dossier.
