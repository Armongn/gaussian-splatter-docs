---
icon: material/cube-scan
---

# Convertir

![L'onglet Sources](images/convert.png){ .pc-shot }

Une vidéo donne un splat. Un dossier de photos aussi, et même une seule photo. Tout commence dans l'onglet **Sources**.

1. Déposez des vidéos, des photos ou un dossier dans le cadre de gauche.
2. Cochez ce que vous voulez convertir.
3. Choisissez **Basse**, **Moyenne** ou **Haute**. La durée prévue est indiquée dessous.
4. Appuyez sur **Convertir**. L'onglet **File d'attente** indique l'avancement en pourcentage.

L'image de droite se précise à mesure que la scène se calcule. Vous pouvez l'agrandir avec la molette.

| Qualité | Pour |
|---|---|
| Basse | Vérifier que la vidéo convient, en quelques minutes |
| Moyenne | La plupart des scènes |
| Haute | Une grande scène, ou une scène à regarder de près |

Commencez par **Basse** : si la scène est bonne, vous pourrez lui [ajouter du détail](#ajouter-du-detail).

## Un objet 3D directement { #objet }

Sous **Convertir en**, choisissez **Un objet 3D (.obj)** ou **(.fbx)** au lieu d'**Un splat**. La conversion se termine alors par la
fabrication du maillage et de sa texture, ce qui prend une à trois minutes de plus.

- **Réglages…** ouvre [les réglages de l'objet](export.md#maillage).
- **Garder aussi le splat** : si cette case n'est pas cochée, seul l'objet reste à la fin. Si l'objet ne peut pas être fait, le splat est gardé.

Voir aussi : [regarder et nettoyer un objet 3D](objects.md).

## Mettre en pause et reprendre

**Mettre en pause** libère la carte graphique et garde tout ce qui est déjà calculé. **Reprendre** repart de là, même si vous avez fermé
l'application entre-temps.

## Arrêter plus tôt { #arreter }

Si le splat est déjà assez bon, **Arrêter là et garder** termine la conversion tout de suite, avec une courte finition. Plus tard, un clic
droit sur ce splat permet de **Continuer** jusqu'à la qualité moyenne ou haute, à partir de là où il s'est arrêté.

## Pendant le calcul { #pendant }

Il y a deux façons de faire. Vous en choisissez une sous les qualités, et vous pouvez en changer quand vous voulez :

- **Voir le splat se construire** : une nouvelle image s'affiche toutes les quelques secondes, et la vue 3D reste ouverte.
- **Finir au plus vite** : toute la carte graphique sert au calcul, sans image ni vue 3D avant la fin.

## La file d'attente { #file }

![L'onglet File d'attente](images/queue.png)

L'onglet **File d'attente** montre tout ce qui est en cours de calcul (les conversions, les ajouts de détail, les exports), puis ce qui
vient de finir.

- Faites glisser une ligne pour changer l'ordre, ou cliquez sur sa croix pour la retirer.
- L'onglet lui-même montre l'avancement de toute la file : **62 % · 3/4** veut dire que la troisième conversion sur quatre est en cours.
- **Convertir**, sur la ligne d'une source, la fait passer devant toutes les autres.
- **Annuler la file** retire tout ce qui attend. Rien de ce qui est déjà calculé n'est perdu, et **Remettre la file**, dans le message qui
  s'affiche, la fait revenir.

## Ajouter du détail { #ajouter-du-detail }

1. Faites un clic droit sur un splat de la liste.
2. Choisissez **Ajouter du détail à tout le splat**, puis la qualité.

L'entraînement continue depuis ce splat avec des images plus grandes, et les positions de caméra ne sont pas recalculées. Le premier splat
reste dans la liste.

Si le menu dit **(depuis le début)**, c'est que ce splat n'a pas gardé ses prises de vue : toute la conversion est alors refaite.

Sous la vue 3D, une bande montre l'avancement. **Arrêter** libère la carte graphique et garde ce qui est fait. À la fin, le nouveau splat
s'ouvre automatiquement, vu de l'endroit où vous étiez.

### Sur un groupe seulement { #groupe }

Vous pouvez refaire plus finement un seul élément, comme une porte, sans changer le reste du splat.

1. Sélectionnez-le, avec un outil ou [d'un seul clic](groups.md#entier).
2. Choisissez **Modifier > Ajouter du détail à la sélection seulement…**. La sélection devient un [groupe](groups.md). Si vous avez déjà un
   groupe, faites un clic droit dessus et choisissez **Ajouter du détail à ce groupe seulement…**.
3. La fenêtre donne le nom du groupe et le temps qu'il faudra, souvent moins de cinq minutes. Confirmez.

L'application choisit les images qui montrent cet élément de près, et en reprend d'autres dans la vidéo s'il n'y en a pas assez. La nouvelle
version du groupe prend ensuite la place de l'ancienne, que ++ctrl+z++ permet de retrouver.

### Sur un passage du film { #passage }

![Un passage du film choisi sur la ligne de temps](images/part.png)

1. Dans **Voir et modifier**, appuyez sur **Caméra** : vous voyez la scène à travers la caméra qui l'a filmée.
2. Avancez dans le film jusqu'à l'endroit qui manque de netteté, puis appuyez sur **Ajouter du détail d'ici**.
3. Réglez la longueur du passage sur la ligne de temps. Un clic droit ajoute un autre passage.
4. Appuyez sur **Appliquer**.

Seul ce que montre ce passage gagne en détail, donc quelques minutes suffisent. Sur la ligne de temps, des rayures marquent les moments du
film qui n'ont pas trouvé leur place dans la scène : choisissez un passage à côté. Si l'ajout échoue, **Modifier…** rouvre ses réglages.

### Rester dans ce que vous avez gardé

Si vous avez effacé une partie du splat, la fenêtre propose **Rester dans ce que j'ai gardé**, qui est déjà coché. Tous les points vont
alors dans ce qui reste, et le fond ne revient pas. Il y a deux façons de fixer la limite :

- **La forme exacte** : rien ne repousse là où vous avez effacé.
- **Une boîte droite** : réglez-la dans la vue 3D, avec **Déplacer**, **Tourner** et **Agrandir**, puis appuyez sur **Ajouter le détail**.

## Une photo, ou quelques-unes { #photos }

Une seule photo donne une scène en relief, juste devant vous : vous pouvez vous y pencher, mais pas en faire le tour. De deux à neuf photos
prises à un pas l'une de l'autre donnent davantage. Le calcul prend environ une minute.

Un clic droit sur une suite de photos permet d'en **ajouter**, même depuis un autre dossier, et d'en **retirer**. Les fichiers restent où
ils sont. Convertissez-les ensuite à nouveau.

Une photo illisible, parce qu'elle est vide ou abîmée, est laissée de côté et son nom est affiché. Les autres sont converties.

Des photos prises çà et là, à des jours différents ou avec plusieurs téléphones, ne se raccordent pas toujours du premier coup. Jusqu'à 100
photos, l'application les compare alors de plus près, ce qui prend environ 5 minutes de plus pour 40 photos. Celles qui ne se raccordent
toujours pas sont laissées de côté, et leurs noms sont affichés.

Si vous voulez faire le tour d'un sujet, filmez-le plutôt.

## Le ciel { #ciel }

Dans une scène filmée dehors, le ciel est posé très loin derrière, au lieu de flotter en brume autour du sujet. Si vous ne le voulez pas,
décochez **Réglages avancés > Poser le ciel très loin derrière la scène**.

## Retirer de la liste { #retirer }

Faites un clic droit sur un splat et choisissez **Retirer de la liste**. Il n'est plus affiché, mais ses fichiers restent. **Fichier >
Remettre dans la liste** le ramène.

## Fichiers acceptés

- Vidéos : `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos : `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- Les paquets `.zip` de [easySplatCamera](phone.md).
