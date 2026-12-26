# Nettoyer

Un splat tout neuf flotte souvent dans une brume de points perdus.

![Avant le nettoyage](images/before.png)

1. Appuyez sur **Nettoyer**, le balai de la barre du bas.
2. Cochez ce qui doit partir, et réglez le curseur de chaque case. La vue montre aussitôt le résultat.
3. Appuyez sur **Appliquer**.

![La bande Nettoyer](images/clean.png)

| Case | Retire |
|---|---|
| **Isolés** | Les points qui n'ont presque rien autour d'eux |
| **Overdraw faible** | Ce qui flotte dans le vide |
| **Overdraw fort (superposés)** | Les points empilés les uns sur les autres, pour un fichier plus léger |
| **Hors contexte (ciel, brume)** | Ce qui flotte loin de tout ce que les images ont pu mesurer |
| **Très flous** | Les points trop grands pour montrer un détail |

**Hors contexte** n'est là que pour les splats qui ont gardé leurs prises de vue.

!!! tip "Regardez avant d'appliquer"
    Si des trous apparaissent dans le sol ou dans un mur, baissez le curseur ou décochez la case. ++ctrl+z++ remet tout.

Le reste se sélectionne à la main : les [quatre vues](view.md#quatre-vues) aident beaucoup.

## Alléger

**Alléger**, à côté de **Nettoyer**, garde moins de points, pour un fichier plus petit.
