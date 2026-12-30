---
icon: material/select-group
---

# Groupes

![Les groupes d'un splat, à droite de la vue](images/groups.png){ .pc-shot }

Vous voulez cacher un arbre, déplacer un meuble, ou exporter une porte sans le reste de la maison ? Mettez ses points dans un groupe, et vous pourrez faire
tout cela à cet élément seul.

## Faire un groupe

1. [Sélectionnez les points](view.md#selectionner-et-effacer), ou [un objet entier d'un seul clic](#entier).
2. Appuyez sur ++ctrl+g++. La liste des groupes s'ouvre à droite.

Il suffit maintenant de cliquer sur le groupe, dans la liste, pour sélectionner ses points. ++shift++ ajoute un autre groupe, et ++ctrl++ le retire. Si un
groupe vous gêne, appuyez sur **l'œil** pour le cacher. Avec ++alt++, c'est tout le reste qui est caché. Ce qui est caché n'est ni sélectionné, ni effacé,
ni exporté avec le reste.

Un point ne peut être que dans un seul groupe. Ceux qui ne sont dans aucun groupe sont dans **Le reste**.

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

Entourer un arbre à la main demande de la patience. Il est plus rapide de cliquer dessus.

1. Appuyez sur **Objet entier**, dans le groupe **Nettoyage** de la barre du bas.
2. Cliquez sur un arbre, une maison ou quelqu'un. La vue en fait le tour, puis l'objet devient jaune.
3. Si la sélection en prend trop, ou pas assez, essayez **Partie**, **Objet** ou **Ensemble**. Vous pouvez aussi ajouter un autre objet avec ++shift++ +
   clic, et le retirer avec ++ctrl++ + clic.
4. Appuyez sur **Créer un groupe**.

## Déplacer, tourner, agrandir { #transformations }

Sélectionnez d'abord le groupe, car si rien n'est sélectionné, c'est toute la scène qui bouge. Appuyez ensuite sur ++t++ pour le déplacer, ++r++ pour le
tourner ou ++s++ pour l'agrandir.

La liste montre alors sa position, sa rotation et sa taille, sous son nom. Changez un nombre si vous voulez être précis, ou effacez-le avec la croix pour
remettre le groupe comme il était.

Quand tout est à sa place, choisissez **Modifier > Appliquer les transformations…**. Le placement actuel devient le nouveau point de départ : les nombres
reviennent à zéro et rien ne bouge. La même fenêtre peut aussi supprimer pour de bon les points effacés, ce qui rend le splat plus léger.

## Ajouter un autre splat { #importer }

Vous pouvez réunir deux splats, par exemple une maison et un arbre filmé un autre jour. Appuyez sur **Importer un splat…**, en haut de la liste, ou faites
un clic droit dans la vue.

Le nouveau venu arrive sous la forme d'un groupe. S'il vient de la même scène, il est déjà à sa place. Sinon, il se trouve au milieu de la vue, et vous le
placez avec ++t++, ++r++ et ++s++. Le fichier que vous avez importé ne change pas.
