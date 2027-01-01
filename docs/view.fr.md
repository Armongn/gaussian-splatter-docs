---
icon: material/rotate-orbit
---

# Voir et modifier

![L'onglet Voir et modifier](images/view.png){ .pc-shot }

C'est ici que vous vous promenez dans la scène, que vous sélectionnez ce qui gêne et que vous l'effacez. Vos splats sont dans la liste, à
gauche, chacun avec une petite image. Les outils sont dans la barre du bas, en quatre groupes : historique, sélection, placement et nettoyage.
Quand la fenêtre est étroite, les boutons du haut ne montrent que leur icône : laissez le pointeur sur l'un d'eux pour lire ce qu'il fait.

## Se déplacer

Si vous ne retenez qu'un geste aujourd'hui, que ce soit le double-clic : il choisit le point autour duquel vous tournez.

| Geste | Effet |
|---|---|
| Clic du milieu | Déplacer la vue |
| Molette, ou Alt + clic droit | Zoomer |
| Alt + clic gauche | Tourner |
| Double-clic | Tourner autour de ce point |
| Clic, puis ++period++ ou ++f++ | S'approcher de ce qui est sous la souris et tourner autour |

Un splat s'ouvre sur la partie la plus filmée de la scène. Quand vous ne savez plus où vous êtes, ++shift+f++ vous ramène à cette vue. Et tant
que l'application reste ouverte, vous retrouvez chaque scène comme vous l'avez laissée.

Le pavé numérique marche comme dans Blender : 1 montre la scène de face, 3 de côté et 7 de dessus, et 5 met ou retire la perspective. Les autres
touches sont dans [la liste complète](shortcuts.md).

Avec la perspective, il est difficile de comparer deux longueurs. **Orthographique** la retire, et elle ne revient pas quand vous tournez.

## Changer l'affichage { #affichage }

![Les quatre affichages d'une même scène](images/display.png)

L'image finale ne dit pas comment le splat est fait. Pour le voir, changez d'affichage avec ++shift+1++ à ++shift+5++, dans cet ordre :

| Affichage | Montre |
|---|---|
| **Splats** | L'image finale |
| **Points** | Le milieu de chaque gaussienne |
| **Traits** | Sa plus grande longueur |
| **Contours** | Son bord |
| **Profondeur** | La distance à la caméra, en noir et blanc |

Ce qui est dessiné peut aussi devenir plus gros ou plus fin, avec **Taille**. Un trait marque la taille normale : le curseur s'y accroche au
passage, et le bouton à sa droite y revient. **Harmoniques** concerne les reflets : à 0, vous voyez la couleur seule, et à 3, tous les reflets. Essayez sans crainte : le
fichier exporté ne change pas.

Pour un travail plus fin, le menu a deux autres panneaux : **Affichage > Histogramme des points** et
**Affichage > Couleurs et position en chiffres**.

## Flou et profondeur { #effets }

![La même vue avec le flou d'objectif, puis en profondeur](images/effects.png)

Appuyez sur le bouton en forme d'œil, à droite de la vue, pour ouvrir les options d'affichage. Les **Effets** sont tout en haut. Ils changent
seulement ce que vous voyez, jamais le splat, et la grille est cachée tant que l'un d'eux est affiché.

**Flou d'objectif** donne le même effet que sur une photo : un endroit est net, et ce qui est plus près ou plus loin devient flou. Réglez sa
**Force**, puis dites où se trouve l'endroit net.

- **Choisir dans la vue** est le plus direct : cliquez sur ce qui doit être net. Glisser tourne toujours la vue.
- **Distance nette** sert quand vous connaissez sa distance à la caméra : tapez-la.
- **Milieu de la vue** garde net ce qui est au centre, même quand vous vous déplacez.

Dans **Profondeur**, ce qui est proche est blanc et ce qui est loin est noir. Avec **Automatique**, les gris s'adaptent à ce que vous voyez.
Sans, vous choisissez vous-même les deux distances, **Blanc à** et **Noir à**. **Inverser** échange le noir et le blanc.

## Quatre vues { #quatre-vues }

![Dessus, perspective, face et côté en même temps](images/four.png)

Appuyez sur **4 vues**, ou ++q++, pour voir la scène de dessus, en perspective, de face et de côté, tout à la fois. Les quatre bougent ensemble,
chacune avec sa grille.

Tous les outils marchent dans la vue sous la souris. C'est pratique quand quelque chose flotte devant le sujet : sélectionnez-le dans la vue où
il en est séparé.

## Revoir le film { #film }

Appuyez sur **Caméra**, ou sur le 0 du pavé numérique, et vous voyez la scène comme la caméra l'a filmée. ++space++ lance et arrête la lecture.

Sur la ligne de temps, la molette agrandit là où est la souris, et un double-clic montre de nouveau tout le film. Pour avancer ou reculer d'une
image, servez-vous de **−1** et **+1**, ou des flèches ++left++ et ++right++.

Le curseur **Film** pose l'image du film par-dessus le splat, exactement là où elle a été prise. À 0 %, vous voyez le splat seul ; à 100 %, le
film seul. C'est le moyen le plus rapide de voir ce qui manque au splat.

Quand vous tombez sur [un passage du film](convert.md#passage) qui manque de netteté, **Ajouter du détail d'ici** le rend plus net.

## Sélectionner et effacer

1. Choisissez un outil de sélection dans la barre du bas : rectangle, cercle, lasso, polygone, couleur, sphère ou boîte.
2. Entourez les points.
3. Appuyez sur ++del++.

Il est rare de tout prendre du premier coup. Maintenez ++shift++ pour ajouter à ce qui est déjà sélectionné, ou ++ctrl++ pour en retirer, le
temps d'une sélection. Quand vous en avez beaucoup à faire, réglez-le plutôt dans le groupe **Mode de sélection**, à côté des outils : la
sélection suivante peut remplacer la précédente, s'y ajouter ou en retirer. Le dernier bouton du groupe prend aussi ce qui est caché derrière.

Entourer n'est pas toujours le plus rapide.

- Pour prendre tout ce qui est d'une couleur, servez-vous de **la pipette**. **Éloignement de la couleur** dit jusqu'où aller à partir de la
  couleur choisie : à 0, seule cette couleur exacte est prise, et plus haut, celles qui s'en approchent le sont aussi.
- Pour prendre [un arbre, une maison ou quelqu'un](groups.md#entier) d'un seul clic, servez-vous d'**Objet entier**.

Quand la sélection vous gêne, ++h++ la cache et ++shift+h++ remontre tout. Pour la retrouver plus tard, faites-en un [groupe](groups.md) avec
++ctrl+g++.

Un **clic droit dans la vue**, sans bouger la souris, propose encore deux choses. **Exporter la sélection…** écrit [un fichier](export.md) avec
ces points seulement, sans changer le splat. **Importer un splat…** ajoute [un autre splat](groups.md#importer) à celui-ci.

Et si vous en avez trop effacé, ++ctrl+z++ remet les points que vous venez de supprimer. Même bien plus tard,
**Modifier > Rétablir tous les points supprimés** les remet tous.

### Avec une boîte ou une sphère { #interieur }

![Une boîte autour du sujet, l'extérieur choisi](images/inside.png)

Pour garder un sujet et retirer tout ce qui l'entoure, c'est le plus simple : vous mettez une boîte autour, et vous supprimez ce qui est dehors.

1. Choisissez **Boîte** ou **Sphère** dans la barre du bas.
2. Placez-la : ++t++ la déplace, ++r++ tourne la boîte et ++s++ change sa taille. Pour être précis, vous pouvez
   [taper ou tirer les nombres](shortcuts.md#nombres).
3. Appuyez sur **Intérieur** ou **Extérieur**. Les points de ce côté sont sélectionnés et deviennent jaunes. Vous pouvez encore déplacer la
   boîte, la sélection suit.
4. Appuyez sur **Supprimer** ou ++del++.

Quand une boîte ne suffit pas, choisissez **ajouter** dans le groupe **Mode de sélection**, puis appuyez sur **Intérieur** à chaque endroit où
vous placez la boîte.

## Enregistrer une image { #image }

![La bande d'outils de l'image, en bas de la vue](images/picture.png)

1. Cadrez la vue, avec l'affichage et les effets que vous voulez.
2. Appuyez sur **Image…**, en haut à droite.
3. Choisissez **PNG** ou **JPEG**, puis la taille : celle de la vue, le double ou le quadruple.
4. Appuyez sur **Enregistrer…**.

Vous obtenez ce que vous voyez dans la vue, sans la grille ni les outils.

Pour poser l'image sur une autre, choisissez PNG et **Fond transparent** : ce qui est vide reste transparent. Sur un fond noir, ses bords les
plus clairs peuvent paraître un peu plus sombres.

Une taille qui ne peut pas être choisie est trop grande pour la carte graphique.

## L'image dans la liste

Un splat reçoit sa petite image la première fois que vous l'ouvrez. Pour la choisir vous-même, appuyez sur **Vignette**, cadrez la vue dans le
carré, puis appuyez sur **Prendre l'image**.

## Clic droit dans la liste { #list-menu }

| Choix | Ce qu'il fait |
| --- | --- |
| **Renommer…**, **Dupliquer** | Un autre nom, ou une copie pour faire un essai |
| **Revenir au splat d'origine…** | Oublie vos modifications et rend le splat tel que converti |
| **Ouvrir la version complète** | Avec les points très lointains que la conversion retire d'elle-même |
| **Montrer dans l'Explorateur** | Ouvre son dossier |
| **Retirer de la liste** | Le cache ici, sans rien effacer. **Fichier > Remettre dans la liste** le fait revenir |
| **Mettre à la corbeille…** | Supprime le splat, que vous pouvez encore remettre en place |

## Votre travail est gardé

Appuyez sur ++ctrl+s++ pour enregistrer. Votre projet va à côté du splat, dans un fichier `.gsproj`, et le splat d'origine n'est jamais modifié.
Pour essayer autre chose sans perdre cette version, ++ctrl+shift+s++ enregistre une copie sous un autre nom.

Un splat supprimé n'est pas perdu non plus, car il va dans la corbeille de Windows. Ouvrez **Fichier > Afficher la corbeille**, ou appuyez sur
++f8++, pour le remettre en place ou l'effacer pour de bon.

[Tous les raccourcis](shortcuts.md) sont sur une page à eux.
