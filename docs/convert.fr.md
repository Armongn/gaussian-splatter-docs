---
icon: material/cube-scan
---

# Convertir

![L'onglet Sources](images/convert.png){ .pc-shot }

Une vidéo donne un splat. Un dossier de photos aussi, et même une seule photo. Tout commence dans l'onglet **Sources**.

1. Déposez des vidéos, des photos ou un dossier dans le cadre de gauche.
2. Cochez ce que vous voulez convertir.
3. Choisissez **Basse**, **Moyenne** ou **Haute**. La durée prévue est écrite dessous.
4. Appuyez sur **Convertir**. L'onglet **File d'attente** dit où en est le calcul, en pourcentage.

L'image de droite, que la molette agrandit, se précise à mesure que la scène se calcule.

| Qualité | Pour |
|---|---|
| Basse | Vérifier que la vidéo convient, en quelques minutes |
| Moyenne | La plupart des scènes |
| Haute | Une grande scène, ou un regard de près |

Commencez par **Basse** : si la scène est bonne, vous pourrez lui [ajouter du détail](#ajouter-du-detail).

## Un objet 3D directement { #objet }

Sous **Ce qu'on obtient**, choisissez **Un objet 3D (.obj)** ou **(.fbx)** au lieu d'**Un splat**. La conversion se termine alors par le maillage et sa
texture, une à trois minutes de plus.

- **Réglages…** ouvre [les réglages de l'objet](export.md#maillage).
- **Garder aussi le splat** : sans cette case, seul l'objet reste à la fin. S'il ne peut pas être fait, le splat est gardé.

Voir aussi : [regarder et nettoyer un objet 3D](objects.md).

## Mettre en pause et reprendre

**Mettre en pause** libère la carte graphique et garde tout ce qui est déjà calculé. **Reprendre** repart de là, même après avoir
fermé l'application.

## Arrêter plus tôt { #arreter }

Le splat est déjà assez bon ? **Arrêter là et garder** le termine tout de suite, avec une courte finition. Un clic droit dessus permet ensuite de
**Continuer** jusqu'à la qualité moyenne ou haute, de là où il en est.

## Pendant le calcul { #pendant }

Deux façons de faire, à choisir sous les qualités, et à changer quand vous voulez :

- **Voir le splat se construire** : une image toutes les quelques secondes, et la vue 3D reste ouverte.
- **Finir au plus vite** : toute la carte graphique pour le calcul, ni image ni vue 3D avant la fin.

## La file d'attente { #file }

![L'onglet File d'attente](images/queue.png)

L'onglet **File d'attente** montre tout ce qui se calcule : les conversions, le détail qui s'ajoute, les exports, puis ce qui vient de finir.

- Faites glisser une ligne pour changer l'ordre. La croix la retire.
- L'onglet montre l'avancement de toute la file : **62 % · 3/4** veut dire que la troisième conversion sur quatre est en cours.
- **Convertir**, sur la ligne d'une source, la fait passer devant toutes les autres.
- **Annuler la file** retire tout ce qui attend. Rien de ce qui est déjà calculé n'est perdu.

## Ajouter du détail { #ajouter-du-detail }

1. Faites un clic droit sur un splat de la liste.
2. Choisissez **Ajouter du détail à tout le splat**, puis la qualité.

L'entraînement continue depuis ce splat avec des images plus grandes : les positions de caméra ne sont pas recalculées. Le
premier splat reste dans la liste.

Si le menu dit **(depuis le début)**, ce splat n'a pas gardé ses prises de vue : toute la conversion est refaite.

Sous la vue 3D, une bande suit le calcul. **Arrêter** libère la carte graphique et garde ce qui est fait. À la fin, le nouveau splat s'affiche
tout seul, vu de l'endroit où vous étiez.

### Sur un groupe seulement { #groupe }

Pour refaire plus finement une seule chose, comme une porte. Le reste du splat ne change pas.

1. Sélectionnez-la, avec un outil ou [d'un seul clic](groups.md#entier).
2. Choisissez **Modifier > Ajouter du détail à la sélection seulement…**. Elle devient un [groupe](groups.md). Pour un groupe déjà fait : clic droit sur lui,
   **Ajouter du détail à ce groupe seulement…**.
3. La fenêtre nomme le groupe et dit combien de temps il faut, souvent moins de cinq minutes. Confirmez.

L'application choisit les images qui montrent cette chose de près, et en reprend d'autres dans la vidéo s'il en manque. Le groupe retrouve ensuite sa
place, et ++ctrl+z++ remet l'ancien.

### Sur un passage du film { #passage }

![Un passage du film choisi sur la ligne de temps](images/part.png)

1. Dans **Voir et modifier**, appuyez sur **Caméra** : la scène est vue par la caméra qui a filmé.
2. Avancez dans le film jusqu'à ce qui manque de netteté, puis appuyez sur **Ajouter du détail d'ici**.
3. Réglez la longueur du passage sur la ligne de temps. Un clic droit en ajoute un autre.
4. Appuyez sur **Appliquer**.

Seul ce que ce passage montre gagne du détail : quelques minutes suffisent. Les rayures marquent les moments du film qui n'ont pas trouvé leur
place dans la scène, choisissez à côté. Si un ajout échoue, **Modifier…** rouvre ses réglages.

### Rester dans ce que vous avez gardé

Si vous avez effacé une partie du splat, la fenêtre propose **Rester dans ce que j'ai gardé**, coché d'avance. Tous les points vont alors
dans ce qui reste, et le fond ne revient pas. Deux façons de limiter :

- **La forme exacte** : rien ne repousse là où vous avez effacé.
- **Une boîte droite** : réglez-la dans la vue 3D, avec **Déplacer**, **Tourner** et **Agrandir**, puis appuyez sur **Ajouter le détail**.

## Une photo, ou quelques-unes { #photos }

Une seule photo donne une scène en relief, juste devant vous : on peut s'y pencher, pas en faire le tour. De deux à neuf photos prises à un pas
l'une de l'autre donnent davantage. Environ une minute de calcul.

Un clic droit sur une suite de photos permet d'en **ajouter**, même d'un autre dossier, et d'en **retirer**. Les fichiers restent où ils sont.
Convertissez ensuite à nouveau.

Une photo illisible, vide ou abîmée, est laissée de côté, et son nom est affiché. Les autres sont converties.

Jusqu'à 100 photos prises çà et là, à des jours différents ou avec plusieurs téléphones, sont comparées de plus près quand elles ne se
raccordent pas du premier coup : environ 5 minutes de plus pour 40 photos. Celles qui ne se raccordent toujours pas sont laissées de côté, et
leurs noms sont affichés.

Pour faire le tour d'un sujet, filmez-le.

## Le ciel { #ciel }

Dans une scène filmée dehors, le ciel est posé très loin derrière, au lieu de flotter en brume autour du sujet. **Réglages avancés > Poser le ciel
très loin derrière la scène** l'évite.

## Retirer de la liste { #retirer }

Clic droit sur un splat, **Retirer de la liste** : il n'est plus montré, mais ses fichiers restent. **Fichier > Remettre dans la liste** le
ramène.

## Fichiers acceptés

- Vidéos : `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos : `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- Les paquets `.zip` de [easySplatCamera](phone.md).
