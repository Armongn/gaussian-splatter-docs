---
icon: material/web
---


# Un splat dans une page web

Un seul fichier `.html` contient la scène et sa vue 3D : rien à installer pour qui l'ouvre.

1. [Nettoyez](../clean.md) la scène. **Alléger** réduit le fichier.
2. Appuyez sur **Exporter…** et choisissez **.html, page à ouvrir dans un navigateur**.
3. Dans **Reflets**, **Aucun, le plus petit fichier** suffit souvent.
4. Choisissez le dossier, puis **Exporter**.
5. Double-cliquez sur le fichier pour l'essayer.

Pour la mettre en ligne, envoyez le fichier sur votre site comme n'importe quelle page. Pour la montrer dans une de vos pages :

```html
<iframe src="mon-splat.html" style="width: 100%; height: 600px; border: 0" allowfullscreen></iframe>
```

!!! tip "La taille du fichier"
    Vos visiteurs téléchargent toute la scène avant de la voir. Restez en dessous de quelques dizaines de mégaoctets.
