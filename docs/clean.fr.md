---
icon: material/broom
---

# Nettoyer

![Avant le nettoyage](images/before.png){ .pc-shot }

Un splat tout neuf flotte souvent dans une brume de points perdus. **Nettoyer** les retire sous vos yeux.

1. Appuyez sur **Nettoyer**, le balai du groupe **Nettoyage** de la barre du bas.
2. Appuyez sur **Automatique**, ou montez vous-même le curseur de ce qui doit partir. À 0, il ne retire rien. La vue montre aussitôt le résultat.
3. Appuyez sur **Appliquer**.

![La bande Nettoyer](images/clean.png)

| Curseur | Retire |
|---|---|
| **Isolés** | Les points qui n'ont presque rien autour d'eux |
| **Overdraw gardé** | Le bout de gauche : ce qui flotte dans le vide. Le bout de droite : les points empilés, pour un fichier plus léger |
| **Hors contexte (ciel, brume)** | Ce qui flotte loin de tout ce que les images ont pu mesurer |
| **Très flous** | Les points trop grands pour montrer un détail |

**Hors contexte** n'est là que pour les splats qui ont gardé leurs prises de vue.

**Automatique** cherche, pour chaque curseur, le réglage le plus fort qui laisse la scène telle qu'elle a été filmée. Quelques secondes, et rien
n'est retiré avant **Appliquer**.

!!! tip "Regardez avant d'appliquer"
    Si des trous apparaissent dans le sol ou dans un mur, baissez le curseur, jusqu'à 0 s'il le faut. ++ctrl+z++ remet tout.

Pour ne garder que le sujet, retirez tout ce qui est [hors d'une boîte ou d'une sphère](view.md#interieur). Le reste se sélectionne à la main :
les [quatre vues](view.md#quatre-vues) aident beaucoup.

## Alléger

**Alléger**, à côté de **Nettoyer**, garde moins de points, pour un fichier plus petit. La vue suit le curseur, et la bande dit combien pèsera le
fichier.

## Une partie seulement

Quand des points sont sélectionnés, **Nettoyer** et **Alléger** ne touchent qu'à eux. La bande le dit : **Retirer de la sélection**.

## Garder un mur seul { #mur }

![Un mur trouvé d'un clic](images/wall.png)

1. Appuyez sur **Mur**, dans le même groupe, puis cliquez sur un mur.
2. Réglez **Épaisseur gardée** : assez pour ses fenêtres et leurs rebords.
3. Appuyez sur **Devant** ou **Derrière** pour sélectionner ce qui n'est pas le mur, puis ++del++.

**Droit et de face** tourne toute la scène : le mur devient vertical, et la vue de face le montre.
