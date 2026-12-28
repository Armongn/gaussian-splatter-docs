---
icon: material/select-group
---

# Groupes

![Les groupes d'un splat, à droite de la vue](images/groups.png){ .pc-shot }

Un groupe réunit les points d'un même élément, comme une porte, un arbre ou un meuble. Vous pouvez le cacher, le déplacer et l'exporter à part.

## Faire un groupe

1. [Sélectionnez les points](view.md#selectionner-et-effacer), ou [un objet entier d'un seul clic](#entier).
2. Appuyez sur ++ctrl+g++. La liste des groupes s'ouvre à droite.

Un point ne peut être que dans un seul groupe. Les points qui ne sont dans aucun groupe sont dans **Le reste**.

- **Un clic** sur un groupe sélectionne ses points. ++shift++ ajoute un autre groupe, et ++ctrl++ le retire.
- **L'œil** le cache. Avec ++alt++, il cache tout le reste.

Ce qui est caché n'est ni sélectionné, ni effacé, ni exporté avec le reste.

## Clic droit sur un groupe

| Choix | Effet |
|---|---|
| **N'afficher que lui** | Cache tout le reste |
| **Y mettre la sélection**, **En retirer la sélection** | Change ses points |
| **Renommer** | Lui donne un autre nom |
| **Ajouter du détail à ce groupe seulement…** | [Le refait plus finement](convert.md#groupe) ; le reste ne change pas |
| **Enregistrer comme un splat à part…** | Fait un nouveau splat avec ce groupe seul |
| **Exporter…** | Écrit [un fichier](export.md) avec ce groupe seul |
| **Fusionner les groupes sélectionnés** | En fait un seul groupe, qui porte le nom du premier |
| **Défaire le groupe** | Supprime le groupe mais garde ses points. ++ctrl+shift+g++ fait la même chose |

## Sélectionner un objet entier { #entier }

![Un objet sélectionné d'un clic](images/whole.png)

1. Appuyez sur **Objet entier**, dans le groupe **Nettoyage** de la barre du bas.
2. Cliquez sur un arbre, une maison ou quelqu'un. La vue en fait le tour, puis l'objet devient jaune.
3. Si la sélection en prend trop, ou pas assez, changez-la avec **Partie**, **Objet** et **Ensemble**. ++shift++ + clic ajoute un autre
   objet, et ++ctrl++ + clic le retire.
4. Appuyez sur **Créer un groupe**.

## Déplacer, tourner, agrandir { #transformations }

Sélectionnez un groupe, puis appuyez sur ++t++, ++r++ ou ++s++. Si rien n'est sélectionné, toute la scène bouge.

La liste montre alors la position, la rotation et la taille du groupe sous son nom. Vous pouvez changer un nombre, ou l'effacer avec la
croix pour remettre le groupe comme il était.

**Modifier > Appliquer les transformations…** fait du placement actuel le nouveau point de départ : les nombres reviennent à zéro et rien ne
bouge. Dans la même fenêtre, vous pouvez aussi supprimer pour de bon les points effacés, ce qui rend le splat plus léger.

## Ajouter un autre splat { #importer }

**Importer un splat…**, en haut de la liste ou d'un clic droit dans la vue, ajoute un autre splat à celui-ci, sous la forme d'un groupe. Un
splat de la même scène arrive à sa place, et tout autre splat au milieu de la vue. Vous pouvez ensuite le placer avec ++t++, ++r++ et ++s++.
Le fichier importé ne change pas.
