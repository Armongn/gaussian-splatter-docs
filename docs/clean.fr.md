---
icon: material/broom
---

# Nettoyer

![Avant le nettoyage](images/before.png){ .pc-shot }

Ne vous inquiétez pas si votre premier splat flotte dans une brume de points perdus : c'est fréquent, et **Nettoyer** les retire sous vos yeux.

1. Appuyez sur **Nettoyer**, le balai du groupe **Nettoyage** de la barre du bas.
2. Appuyez sur **Automatique**, ou montez vous-même le curseur de ce qui doit partir. La vue montre aussitôt le résultat. À 0, un curseur ne
   retire rien.
3. Appuyez sur **Appliquer**. Jusque-là, rien n'est retiré.

![La bande Nettoyer](images/clean.png)

| Curseur | Retire |
|---|---|
| **Isolés** | Les points qui n'ont presque rien autour d'eux |
| **Overdraw gardé** | Au bout de gauche, ce qui flotte dans le vide. Au bout de droite, les points empilés, pour un fichier plus léger |
| **Hors contexte (ciel, brume)** | Ce qui flotte loin de tout ce que les images ont pu mesurer |
| **Très flous** | Les points trop grands pour montrer un détail |

**Hors contexte** n'apparaît pas quand le splat n'a pas gardé ses prises de vue.

**Automatique** prend quelques secondes, car il essaie d'aller le plus loin possible avec chaque curseur, tout en laissant la scène telle
qu'elle a été filmée.

!!! tip "Regardez avant d'appliquer"
    Un mur lisse ou une vitre peut partir avec **Très flous** et **Hors contexte**. Des trous dans le sol ou dans un mur veulent dire que vous
    en retirez trop. Baissez le curseur, jusqu'à 0 s'il le faut. ++ctrl+z++ remet
    tout.

Pour ne garder que le sujet, inutile de nettoyer tout ce qui l'entoure. Retirez ce qui est
[hors d'une boîte ou d'une sphère](view.md#interieur), puis sélectionnez à la main ce qui reste en trop. Les [quatre vues](view.md#quatre-vues)
aident beaucoup.

## Alléger

Une fois le splat propre, son fichier peut encore être trop gros. **Alléger**, à côté de **Nettoyer**, garde moins de points. La vue suit quand
vous bougez le curseur, et la bande indique combien pèsera le fichier.

## Une partie seulement

Pour nettoyer ou alléger une seule partie sans toucher au reste, sélectionnez d'abord ses points. **Nettoyer** et **Alléger** ne touchent alors
qu'à ceux-là, et la bande affiche **Retirer de la sélection**.

## Garder un mur seul { #mur }

![Un mur trouvé d'un clic](images/wall.png)

1. Appuyez sur **Mur**, dans le même groupe, puis cliquez sur un mur.
2. Réglez **Épaisseur gardée** de façon à inclure ses fenêtres et leurs rebords.
3. Appuyez sur **Devant** ou **Derrière** pour sélectionner ce qui n'est pas le mur, puis sur ++del++.

Pour regarder ce mur bien en face, appuyez sur **Droit et de face**. Toute la scène tourne, pour que le mur soit vertical et que la vue de face
le montre.
