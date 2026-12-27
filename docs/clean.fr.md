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
| **Overdraw faible** | Ce qui flotte dans le vide |
| **Overdraw fort (superposés)** | Les points empilés les uns sur les autres, pour un fichier plus léger |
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
