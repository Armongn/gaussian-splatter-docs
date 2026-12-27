---
icon: material/select-group
---

# Groupes

![Les groupes d'un splat, à droite de la vue](images/groups.png){ .pc-shot }

Un groupe réunit les points d'une même chose : une porte, un arbre, un meuble. Il se cache, se déplace et s'exporte à part.

## Faire un groupe

1. [Sélectionnez les points](view.md#selectionner-et-effacer), ou [toute une chose d'un seul clic](#entier).
2. Appuyez sur ++ctrl+g++. La liste des groupes s'ouvre à droite.

Un point est dans un seul groupe. Tous ceux qui n'en ont pas sont dans **Le reste**.

- **Un clic** sur un groupe sélectionne ses points. ++shift++ en ajoute un autre, ++ctrl++ le retire.
- **L'œil** le cache. Avec ++alt++, il cache tout le reste.

Ce qui est caché n'est ni sélectionné, ni effacé, ni exporté avec le reste.

## Clic droit sur un groupe

| Choix | Effet |
|---|---|
| **N'afficher que lui** | Cache tout le reste |
| **Y mettre la sélection**, **En retirer la sélection** | Change ses points |
| **Renommer** | Lui donne un autre nom |
| **Ajouter du détail à ce groupe seulement…** | [Le refait plus finement](convert.md#groupe) ; le reste ne change pas |
| **Enregistrer comme un splat à part…** | Un nouveau splat, avec ce groupe seul |
| **Exporter…** | [Un fichier](export.md), avec ce groupe seul |
| **Fusionner les groupes sélectionnés** | Un seul groupe, au nom du premier |
| **Défaire le groupe** | Ses points restent. Aussi avec ++ctrl+shift+g++ |

## Sélectionner une chose entière { #entier }

![Une chose sélectionnée d'un clic](images/whole.png)

1. Appuyez sur **Objet entier**, dans le groupe **Nettoyage** de la barre du bas.
2. Cliquez sur un arbre, une maison, quelqu'un. La vue en fait le tour, puis la chose devient jaune.
3. Trop ou pas assez ? **Partie**, **Objet** et **Ensemble** changent ce qui est pris. ++shift++ + clic ajoute une autre chose, ++ctrl++ + clic la retire.
4. Appuyez sur **Créer un groupe**.

## Déplacer, tourner, agrandir { #transformations }

Sélectionnez un groupe, puis ++t++, ++r++ ou ++s++. Sans rien de sélectionné, toute la scène bouge.

Sous son nom, la liste montre alors sa position, sa rotation et sa taille. Changez un nombre, ou effacez-le avec la croix : le groupe revient.

**Modifier > Appliquer les transformations…** fait de la place d'aujourd'hui le nouveau départ : les nombres reviennent à zéro et rien ne bouge. La
même fenêtre peut supprimer pour de bon les points effacés, pour un splat plus léger.

## Ajouter un autre splat { #importer }

**Importer un splat…**, en haut de la liste ou d'un clic droit dans la vue, fait d'un autre splat un groupe de celui-ci. Un splat de la même scène arrive à sa place ; un
autre, au milieu de la vue. Placez-le avec ++t++, ++r++ et ++s++. Son fichier ne change pas.
