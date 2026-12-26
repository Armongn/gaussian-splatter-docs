---
icon: material/cube-scan
---

# Convertir

![L'onglet Convertir](images/convert.png){ .pc-shot }

Une vidéo donne un splat. Un dossier de photos donne un splat.

1. Déposez des vidéos, des photos ou un dossier dans le cadre de gauche.
2. Cochez ce que vous voulez convertir.
3. Choisissez **Basse**, **Moyenne** ou **Haute**. La durée prévue est écrite dessous.
4. Appuyez sur **Convertir**.

L'image de droite, que la molette agrandit, se précise à mesure que la scène se calcule.

| Qualité | Pour |
|---|---|
| Basse | Vérifier que la vidéo convient, en quelques minutes |
| Moyenne | La plupart des scènes |
| Haute | Une grande scène, ou un regard de près |

Commencez par **Basse** : si la scène est bonne, vous pourrez lui [ajouter du détail](#ajouter-du-detail).

## Mettre en pause et reprendre

**Mettre en pause** libère la carte graphique et garde tout ce qui est déjà calculé. **Reprendre** repart de là, même après avoir
fermé l'application.

## Changer l'ordre { #file }

- **Convertir**, sur la ligne d'une source, la fait passer devant toutes les autres.
- **Voir la file** montre ce qui attend : monter, descendre, mettre en premier ou retirer.
- **Annuler la file** retire tout ce qui attend. Rien de ce qui est déjà calculé n'est perdu.

## Ajouter du détail { #ajouter-du-detail }

1. Faites un clic droit sur un splat de la liste.
2. Choisissez **Ajouter du détail**, puis la qualité.

L'entraînement continue depuis ce splat avec des images plus grandes : les positions de caméra ne sont pas recalculées. Le
premier splat reste dans la liste.

Si le menu dit **(depuis le début)**, ce splat n'a pas gardé ses prises de vue : toute la conversion est refaite.

### Rester dans ce que vous avez gardé

Si vous avez effacé une partie du splat, la fenêtre propose **Rester dans ce que j'ai gardé**, coché d'avance. Tous les points vont alors
dans ce qui reste, et le fond ne revient pas. Deux façons de limiter :

- **La forme exacte** : rien ne repousse là où vous avez effacé.
- **Une boîte droite** : réglez-la dans la vue 3D, avec **Déplacer**, **Tourner** et **Agrandir**, puis appuyez sur **Ajouter le détail**.

## Priorité à la conversion

Cochez-la pour donner toute la carte graphique à la conversion : ni image ni 3D pendant le calcul.

## Fichiers acceptés

- Vidéos : `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Photos : `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- Les paquets `.zip` de [Splatter Camera](phone.md).
