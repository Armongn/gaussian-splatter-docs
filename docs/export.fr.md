---
icon: material/export-variant
---

# Exporter

1. Appuyez sur **Exporter…**, ou ++ctrl+shift+e++.
2. Choisissez le format et le dossier.

Si vous ne savez pas quel format prendre, gardez `.ply`, que tous les logiciels de splats lisent. Les autres ont chacun leur raison d'être :

| Format | Pour |
|---|---|
| `.ply` | Tous les logiciels de splats. Le plus gros fichier |
| `.sog` | Le web : un fichier bien plus petit |
| `.spz` | Un petit fichier, pour les logiciels qui le lisent |
| `.html` | [Une page à ouvrir dans un navigateur](tutorials/web-page.md), avec sa propre vue 3D : un seul fichier à envoyer |
| Dossier pour un site web | [Montrer le splat dans une page de votre site](tutorials/web-page.md#site) |
| `.obj` ou `.fbx`, maillage | [Un objet 3D avec sa texture](#maillage), pour Blender, Unreal et les autres |
| `.fbx`, caméra | Seulement le mouvement de la caméra qui a filmé, pour un logiciel 3D |

Rien ne vous oblige à tout exporter. Sous **Contenu**, choisissez tout le splat, ce qui est affiché,
[la sélection](view.md#selectionner-et-effacer) ou un seul [groupe](groups.md). Les points que vous avez effacés ne sont pas exportés, mais la taille et la
position que vous avez réglées sont gardées.

Vous ne risquez pas d'écraser quelque chose par accident. Si l'un des fichiers de l'export, même sa texture, est déjà dans le dossier, **Exporter** devient
**Remplacer**. Et si un export échoue ou est arrêté, les fichiers qui étaient là restent comme ils étaient.

L'onglet [File d'attente](convert.md#file) garde la liste des exports, avec leur dossier, pour le jour où vous ne savez plus où vous avez mis un fichier.

## Un maillage avec sa texture { #maillage }

Pour un logiciel 3D, vous pouvez transformer le splat en une surface faite de facettes, avec une seule image de texture. Le calcul prend une à trois minutes,
et vous pouvez continuer à travailler pendant ce temps.

| Réglage | Effet |
|---|---|
| **Facettes** | De 5 000, très léger, à 500 000, très lourd |
| **Texture** | De 1k à 8k, carrée |
| **Couleurs** | **Des photos**, plus net, ou **Du splat** |
| **Arrondir** | Adoucit la surface, un peu ou beaucoup |
| **Facettes à quatre côtés, régulières** | Coché : des carrés, plus faciles à retoucher. Décoché : des triangles, plus serrés là où la forme est compliquée |
| **Relief et rugosité estimée** | Deux images de plus, pour que l'objet réagisse à la lumière. La rugosité est une estimation |

L'objet est en mètres si la scène a sa [vraie taille](measure.md#donner-la-vraie-taille). Si elle ne l'a pas, la fenêtre vous prévient. Dans l'objet, l'axe Y
pointe vers le haut. N'y cherchez pas le ciel, ni ce que la caméra n'a pas vu : ils n'y sont pas.

Quand il est prêt, vous pouvez [regarder l'objet et le nettoyer](objects.md). La prochaine fois, vous préférerez peut-être
[le faire directement](convert.md#objet) depuis une vidéo.
