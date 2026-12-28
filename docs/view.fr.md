---
icon: material/rotate-orbit
---

# Voir et modifier

![L'onglet Voir et modifier](images/view.png){ .pc-shot }

Déplacez-vous dans la scène, sélectionnez ce qui gêne et effacez-le. La barre du bas contient les outils, en quatre groupes : historique,
sélection, placement et nettoyage. À gauche, la liste montre une petite image de chaque splat. Dans une fenêtre étroite, les boutons du haut
ne montrent que leur icône. Laissez le pointeur sur l'un d'eux pour lire ce qu'il fait.

## Se déplacer

| Geste | Effet |
|---|---|
| Clic du milieu | Déplacer la vue |
| Molette, ou Alt + clic droit | Zoomer |
| Alt + clic gauche | Tourner |
| Double-clic | Tourner autour de ce point |
| Clic, puis ++period++ ou ++f++ | S'approcher de ce qui est sous la souris et tourner autour |

**Orthographique** retire la perspective, pour comparer les longueurs. Ce mode reste actif quand vous tournez.

Le pavé numérique marche comme dans Blender : 1 montre la scène de face, 3 de côté et 7 de dessus, et 5 met ou retire la perspective. Voir
[la liste complète](shortcuts.md).

Un splat s'ouvre sur la partie la plus filmée de la scène. ++shift+f++ revient à cette vue. Tant que l'application reste ouverte, vous
retrouvez chaque scène comme vous l'avez laissée.

## Changer l'affichage { #affichage }

![Les quatre affichages d'une même scène](images/display.png)

| Affichage | Montre |
|---|---|
| **Splats** | L'image finale |
| **Points** | Le milieu de chaque gaussienne |
| **Traits** | Sa plus grande longueur |
| **Contours** | Son bord |
| **Profondeur** | La distance à la caméra, en noir et blanc |

++shift+1++ à ++shift+5++ passent de l'un à l'autre, dans cet ordre.

**Taille** rend plus gros ou plus fin ce qui est dessiné. Le curseur s'arrête sur la taille normale, et le bouton à sa droite y revient.
**Harmoniques** va de 0, qui montre la couleur seule, à 3, qui montre tous les reflets. Rien de cela ne change le fichier exporté.

**Affichage > Histogramme des points** et **Affichage > Couleurs et position en chiffres** ouvrent deux panneaux pour un travail plus fin.

## Flou et profondeur { #effets }

![La même vue avec le flou d'objectif, puis en profondeur](images/effects.png)

Le bouton en forme d'œil, à droite de la vue, ouvre les options d'affichage. Les **Effets** sont tout en haut. Ils ne modifient pas le splat,
et la grille est cachée tant que l'un d'eux est affiché.

**Flou d'objectif** rend flou ce qui est plus près ou plus loin que l'endroit net, comme dans une photo. Réglez sa **Force**, puis l'endroit
net :

- **Choisir dans la vue** : cliquez ensuite sur ce qui doit être net. Glisser tourne toujours la vue.
- **Distance nette** : tapez la distance à la caméra.
- **Milieu de la vue** : ce qui est au centre est toujours net, même quand vous vous déplacez.

**Profondeur** montre ce qui est proche en blanc et ce qui est loin en noir. Avec **Automatique**, les gris s'adaptent à ce que vous voyez.
Sans, vous choisissez les deux distances, **Blanc à** et **Noir à**. **Inverser** échange le noir et le blanc.

## Quatre vues { #quatre-vues }

![Dessus, perspective, face et côté en même temps](images/four.png)

**4 vues**, ou ++q++, montre la scène de dessus, en perspective, de face et de côté. Les quatre bougent ensemble, chacune avec sa grille.
Tous les outils marchent dans la vue sous la souris, ce qui est pratique pour sélectionner ce qui flotte sans toucher au sujet.

## Revoir le film { #film }

**Caméra**, ou le 0 du pavé numérique, montre la scène comme la caméra l'a filmée. ++space++ lance et arrête la lecture.

- Sur la ligne de temps, la molette agrandit là où est la souris. Un double-clic montre de nouveau tout le film.
- **−1** et **+1**, ou les flèches ++left++ et ++right++, avancent ou reculent d'une image.
- **Ajouter du détail d'ici** rend plus net [un passage du film](convert.md#passage).

## Sélectionner et effacer

1. Choisissez un outil de sélection dans la barre du bas : rectangle, cercle, lasso, polygone, couleur, sphère ou boîte.
2. Entourez les points.
3. Appuyez sur ++del++.

Le groupe **Mode de sélection**, à côté des outils, dit ce que fait la sélection suivante : remplacer la précédente, s'y ajouter ou en
retirer. ++shift++ ajoute et ++ctrl++ retire, le temps d'une sélection. Avec le dernier bouton, ce qui est caché derrière est sélectionné
aussi.

- **La pipette** choisit une couleur. **Éloignement de la couleur** dit jusqu'où aller : à 0, seule la couleur exacte est prise, et plus
  haut, celles qui s'en approchent le sont aussi.
- **Objet entier** prend [un arbre, une maison ou quelqu'un](groups.md#entier) d'un seul clic.
- ++h++ cache la sélection, et ++shift+h++ remontre tout.

Pour faire d'une sélection un [groupe](groups.md), appuyez sur ++ctrl+g++.

**Clic droit dans la vue**, sans bouger la souris :

- **Exporter la sélection…** écrit [un fichier](export.md) avec ces points seulement. Le splat ne change pas.
- **Importer un splat…** ajoute [un autre splat](groups.md#importer) à celui-ci.

++ctrl+z++ remet les points que vous venez d'effacer. **Modifier > Rétablir tous les points supprimés** les remet tous, même bien plus tard.

### Avec une boîte ou une sphère { #interieur }

![Une boîte autour du sujet, l'extérieur choisi](images/inside.png)

C'est le plus simple pour garder un sujet et retirer tout ce qui l'entoure.

1. Choisissez **Boîte** ou **Sphère** dans la barre du bas.
2. Placez-la : ++t++ la déplace, ++r++ tourne la boîte et ++s++ change sa taille. Vous pouvez aussi [taper ou tirer les
   nombres](shortcuts.md#nombres).
3. Appuyez sur **Intérieur** ou **Extérieur**. Les points de ce côté sont sélectionnés et deviennent jaunes. Si vous déplacez la boîte, la
   sélection suit.
4. Appuyez sur **Supprimer** ou ++del++.

Pour sélectionner avec plusieurs boîtes, choisissez **ajouter** dans le groupe **Mode de sélection**, puis appuyez sur **Intérieur** à
chaque endroit où vous placez la boîte.

## Enregistrer une image { #image }

![La bande d'outils de l'image, en bas de la vue](images/picture.png)

1. Cadrez la vue, avec l'affichage et les effets que vous voulez.
2. Appuyez sur **Image…**, en haut à droite.
3. Choisissez **PNG** ou **JPEG**, puis la taille : celle de la vue, le double ou le quadruple.
4. Appuyez sur **Enregistrer…**.

L'image montre la même chose que la vue, sans la grille ni les outils. Dans un PNG, **Fond transparent** garde transparent ce qui est vide.
Sur un fond noir, ses bords les plus clairs peuvent paraître un peu plus sombres. Une taille trop grande pour la carte graphique ne peut pas être choisie.

## L'image dans la liste

Chaque splat reçoit une petite image à sa première ouverture. Pour la choisir vous-même, appuyez sur **Vignette**, cadrez la vue dans le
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

++ctrl+s++ enregistre le projet à côté du splat, dans un fichier `.gsproj`. Le splat d'origine n'est jamais modifié. ++ctrl+shift+s++ enregistre une copie sous un autre
nom.

Un splat supprimé va dans la corbeille de Windows. Avec **Fichier > Afficher la corbeille**, ou ++f8++, vous pouvez le remettre en place ou
l'effacer pour de bon.

Voir aussi : [tous les raccourcis](shortcuts.md).
