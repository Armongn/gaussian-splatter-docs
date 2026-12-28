---
icon: material/export-variant
---

# Exporter

1. Appuyez sur **Exporter…**, ou ++ctrl+shift+e++.
2. Choisissez le format et le dossier.

| Format | Pour |
|---|---|
| `.ply` | Tous les logiciels de splats. Le plus gros fichier |
| `.sog` | Le web : un fichier bien plus petit |
| `.spz` | Un petit fichier, pour les logiciels qui le lisent |
| `.html` | [Une page à ouvrir dans un navigateur](tutorials/web-page.md), avec sa propre vue 3D : un seul fichier à envoyer |
| Dossier pour un site web | [Montrer le splat dans une page de votre site](tutorials/web-page.md#site) |
| `.obj` ou `.fbx`, maillage | [Un objet 3D avec sa texture](#maillage), pour Blender, Unreal et les autres |
| `.fbx`, caméra | Seulement le mouvement de la caméra qui a filmé, pour un logiciel 3D |

Sous **Contenu**, choisissez tout le splat, ce qui est affiché, [la sélection](view.md#selectionner-et-effacer) ou un seul
[groupe](groups.md). Les points effacés ne sont pas exportés, mais la taille et la position que vous avez réglées sont gardées. L'onglet
[File d'attente](convert.md#file) garde la liste des exports, avec leur dossier.

Si l'un des fichiers de l'export, même sa texture, est déjà dans le dossier, **Exporter** devient **Remplacer** : rien n'est remplacé sans
que vous le sachiez. Si un export échoue ou est arrêté, les fichiers qui étaient là restent comme ils étaient.

## Un maillage avec sa texture { #maillage }

Le splat devient une surface faite de facettes, avec une seule image de texture. Le calcul prend une à trois minutes, et vous pouvez
continuer à travailler pendant ce temps.

| Réglage | Effet |
|---|---|
| **Facettes** | De 5 000, très léger, à 500 000, très lourd |
| **Texture** | De 1k à 8k, carrée |
| **Couleurs** | **Des photos**, plus net, ou **Du splat** |
| **Arrondir** | Adoucit la surface, un peu ou beaucoup |
| **Facettes à quatre côtés, régulières** | Coché : des carrés, plus faciles à retoucher. Décoché : des triangles, plus serrés là où la forme est compliquée |
| **Relief et rugosité estimée** | Deux images de plus, pour que l'objet réagisse à la lumière. La rugosité est une estimation |

Dans l'objet, l'axe Y pointe vers le haut. L'objet est en mètres une fois sa [vraie taille](measure.md#donner-la-vraie-taille) connue, et la
fenêtre vous prévient quand elle ne l'est pas. Le ciel et ce que la caméra n'a pas vu n'y sont pas.

Ensuite : [regarder et nettoyer l'objet](objects.md). Vous pouvez aussi [le faire directement](convert.md#objet) depuis une vidéo.
