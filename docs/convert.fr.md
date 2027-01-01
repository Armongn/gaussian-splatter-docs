---
icon: material/cube-scan
---

# Convertir

![L'onglet Sources](images/convert.png){ .pc-shot }

Donnez une vidéo à splatVincent, et vous obtenez un splat. Un dossier de photos marche aussi, et même une seule photo. Tout commence dans l'onglet
**Sources**.

1. Déposez vos vidéos, vos photos ou un dossier entier dans le cadre de gauche.
2. Cochez ce que vous voulez convertir.
3. Choisissez **Basse**, **Moyenne** ou **Haute**. Le temps qu'il faudra est indiqué dessous.
4. Appuyez sur **Convertir**. L'onglet **File d'attente** vous dit où en est le calcul, en pourcentage.

Pendant ce temps, l'image de droite se précise à mesure que la scène se calcule. Tournez la molette dessus pour la voir en plus grand.

Vous hésitez sur la qualité ? Commencez par **Basse**, puis [ajoutez du détail](#ajouter-du-detail) si la scène est bonne.

| Qualité | Pour |
|---|---|
| Basse | Vérifier que la vidéo convient, en quelques minutes |
| Moyenne | La plupart des scènes |
| Haute | Une grande scène, ou une scène à regarder de près |

## Un objet 3D directement { #objet }

Ce qu'il vous faut à la fin n'est peut-être pas un splat, mais un maillage pour un logiciel 3D. Demandez-le tout de suite : sous
**Convertir en**, choisissez **Un objet 3D (.obj)** ou **(.fbx)** au lieu d'**Un splat**. La conversion se termine alors par la fabrication du
maillage et de sa texture. Comptez une à trois minutes de plus.

**Réglages…** permet de choisir [comment l'objet est fait](export.md#maillage). Cochez **Garder aussi le splat** pour avoir les deux, sinon seul
l'objet reste à la fin. Et si l'objet ne peut pas être fait, il vous reste le splat.

L'étape suivante, c'est de [regarder l'objet et le nettoyer](objects.md).

## Mettre en pause et reprendre

Quand vous avez besoin de la carte graphique pour autre chose, appuyez sur **Mettre en pause**. Tout ce qui est déjà calculé est gardé, et
**Reprendre** repart de là, même si vous avez fermé l'application entre-temps.

## Arrêter plus tôt { #arreter }

Il arrive que le splat vous plaise avant la fin. Dans ce cas, appuyez sur **Arrêter là et garder** : la conversion se termine tout de suite,
avec une courte finition. Ce choix n'est pas définitif. Plus tard, un clic droit sur ce splat permet de **Continuer** jusqu'à la qualité moyenne
ou haute, à partir de là où il s'est arrêté.

Ce qui est gardé, c'est la dernière sauvegarde, et l'application en fait régulièrement. Laissez la souris sur le bouton : il vous dit de
quelle étape il s'agit, et dans combien de temps le splat sera prêt.

## Pendant le calcul { #pendant }

Certains aiment regarder, d'autres veulent seulement que ce soit fait. Vous choisissez sous les qualités, et vous pouvez changer d'avis quand
vous voulez.

Avec **Voir le splat se construire**, une nouvelle image s'affiche toutes les quelques secondes et la vue 3D reste ouverte. Avec
**Finir au plus vite**, toute la carte graphique sert au calcul : vous n'avez donc ni image ni vue 3D avant la fin.

## La file d'attente { #file }

![L'onglet File d'attente](images/queue.png)

Conversions, ajouts de détail, exports : tout ce qui est en cours de calcul se trouve dans l'onglet **File d'attente**, suivi de ce qui vient de
finir.

Faites glisser une ligne pour changer l'ordre, ou cliquez sur sa croix pour la retirer. Quand quelque chose ne peut pas attendre, appuyez sur
**Convertir**, sur la ligne de cette source : elle passe devant toutes les autres.

Pas besoin d'ouvrir l'onglet pour savoir où on en est, car son titre montre l'avancement de toute la file. **62 % · 3/4** veut dire que la
troisième conversion sur quatre est en cours.

**Annuler la file** retire tout ce qui attend, mais rien de ce qui est déjà calculé n'est perdu. Pour revenir en arrière, appuyez sur
**Remettre la file** dans le message qui s'affiche.

## Ajouter du détail { #ajouter-du-detail }

Un bon splat peut encore manquer un peu de finesse. Inutile de le convertir à nouveau : donnez-lui plus de détail.

1. Faites un clic droit dessus dans la liste.
2. Choisissez **Ajouter du détail à tout le splat**, puis la qualité.

Le calcul reprend à partir de ce splat, avec des images plus grandes. splatVincent sait déjà où était la caméra, et n'a donc pas à le chercher de
nouveau. Vous obtenez un nouveau splat, et le premier reste dans la liste.

Si le menu dit **(depuis le début)**, c'est que ce splat n'a pas gardé ses prises de vue : toute la conversion est alors à refaire.

Une bande, sous la vue 3D, montre l'avancement. Son bouton **Arrêter** libère la carte graphique avant la fin, et garde ce qui est fait. Quand
c'est terminé, le nouveau splat s'ouvre tout seul, vu de l'endroit où vous étiez.

### Sur un groupe seulement { #groupe }

Parfois, un seul élément compte vraiment, comme une porte. Refaites celui-là plus finement : le reste du splat ne change pas.

1. Sélectionnez-le, avec un outil ou [d'un seul clic](groups.md#entier).
2. Choisissez **Modifier > Ajouter du détail à la sélection seulement…**. La sélection devient un [groupe](groups.md). Si vous avez déjà un
   groupe, faites un clic droit dessus et choisissez **Ajouter du détail à ce groupe seulement…**.
3. La fenêtre donne le nom du groupe et le temps qu'il faudra, souvent moins de cinq minutes. Confirmez.

splatVincent cherche les images qui montrent cet élément de près, et retourne en prendre d'autres dans la vidéo s'il n'y en a pas assez. La version
plus fine prend ensuite la place de l'ancienne. Si vous préfériez l'ancienne, ++ctrl+z++ la ramène.

### Sur un passage du film { #passage }

![Un passage du film choisi sur la ligne de temps](images/part.png)

1. Dans **Voir et modifier**, appuyez sur **Caméra**. Vous voyez maintenant la scène à travers la caméra qui l'a filmée.
2. Avancez dans le film jusqu'à l'endroit qui manque de netteté, puis appuyez sur **Ajouter du détail d'ici**.
3. Réglez la longueur du passage sur la ligne de temps. Un clic droit ajoute un autre passage.
4. Appuyez sur **Appliquer**.

Quelques minutes suffisent, car seul ce que montre ce passage gagne en détail.

Vous verrez peut-être des rayures sur la ligne de temps. Elles marquent les moments du film qui n'ont pas trouvé leur place dans la scène :
choisissez un passage à côté. Si l'ajout échoue, **Modifier…** rouvre ses réglages.

### Rester dans ce que vous avez gardé

Vous avez effacé le fond, et vous n'avez pas envie de le voir revenir avec le nouveau détail. C'est à cela que sert
**Rester dans ce que j'ai gardé**. Quand vous avez effacé une partie du splat, la fenêtre vous le propose, déjà coché, et tous les points vont
alors dans ce qui reste. Il faut seulement lui dire où est la limite.

- **La forme exacte** suit ce que vous avez effacé : rien ne repousse à ces endroits.
- **Une boîte droite** se règle dans la vue 3D, avec **Déplacer**, **Tourner** et **Agrandir**. Appuyez sur **Ajouter le détail** quand elle est
  en place. Ce que vous aviez effacé à l'intérieur de la boîte peut revenir.

## Convertir à nouveau { #a-nouveau }

Vous avez commencé en basse qualité, rangé la scène, et vous voulez maintenant la qualité moyenne ? Vos modifications vous suivent : ce que vous
avez effacé, vos groupes, leur place, leurs couleurs et la taille de la scène se retrouvent sur le nouveau splat.

- **Remplacer** met ensuite l'ancien splat à la corbeille.
- **Garder les deux** le laisse dans la liste, avec un numéro.

Si les deux splats ne se superposent pas, l'ancien reste toujours, avec vos modifications, et l'application vous le dit.

## Une photo, ou quelques-unes { #photos }

Avec une seule photo, vous obtenez une scène en relief, juste devant vous. Vous pouvez vous y pencher, mais pas en faire le tour. De deux à neuf
photos prises à un pas l'une de l'autre en montrent davantage. Le calcul prend environ une minute.

Pour une photo oubliée, ou une photo de trop, un clic droit sur la suite de photos permet d'en **ajouter**, même depuis un autre dossier, et
d'en **retirer**. Les fichiers restent où ils sont. Convertissez ensuite ces photos à nouveau.

Une photo vide ou abîmée n'arrête pas les autres : splatVincent la laisse de côté, vous montre son nom et convertit le reste.

Des photos prises çà et là, à des jours différents ou avec plusieurs téléphones, ne se raccordent pas toujours du premier coup. Jusqu'à 100
photos, splatVincent les compare alors de plus près : comptez environ 5 minutes de plus pour 40 photos. Celles qui ne se raccordent toujours pas
sont laissées de côté, et vous voyez leurs noms.

Pour faire le tour d'un sujet, mieux vaut un film.

## Le ciel { #ciel }

Quand vous filmez dehors, splatVincent pose le ciel très loin derrière la scène. Sans cela, il flotterait en brume autour du sujet. Si vous ne le
voulez pas, décochez **Réglages avancés > Poser le ciel très loin derrière la scène**.

## Retirer de la liste { #retirer }

Quand la liste devient longue, faites un clic droit sur un splat et choisissez **Retirer de la liste**. Vous ne le voyez plus, mais ses fichiers
sont toujours là, et **Fichier > Remettre dans la liste** le ramène.

## Fichiers acceptés

- Vidéos : `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos : `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- Les paquets `.zip` de [splatVincent Camera](phone.md).
