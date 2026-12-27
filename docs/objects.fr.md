---
icon: material/cube-outline
---

# Objets 3D

![Un objet 3D et sa texture](images/object.png){ .pc-shot }

Un objet 3D est une surface faite de facettes, avec une texture : c'est ce que lisent Blender, Unreal et les autres logiciels 3D.

## En faire un

- D'un splat ouvert : **Exporter…**, puis `.obj` ou `.fbx`. [Les réglages](export.md#maillage).
- Directement d'une vidéo : dans l'onglet **Sources**, sous **Ce qu'on obtient**. [Convertir](convert.md#objet).

## Le regarder

Il s'ouvre depuis la liste, sous son splat, ou avec **Fichier > Ouvrir un splat ou un objet 3D…**. Tous les `.obj` et `.fbx` conviennent, même faits
ailleurs.

- **Ce qui est montré** passe de l'objet au splat dont il vient, au même endroit, pour les comparer.
- **Affichage de l'objet** montre sa texture, son maillage, ou les deux.

## Le nettoyer { #nettoyer }

![Les outils d'un objet 3D](images/object-tools.png)

La barre du bas change pour un objet. Chaque outil montre le résultat avant **Appliquer**, et ++ctrl+z++ revient en arrière.

| Outil | Effet |
|---|---|
| **Petits morceaux** | Efface ce qui flotte sans tenir au reste |
| **Facettes gardées (%)** | Moins de facettes, surtout là où c'est plat. La texture est reposée dessus |
| **Carrés plus fins** | Découpe les facettes en carrés réguliers, sans changer la forme |
| **Taille des trous** | Bouche les trous jusqu'à cette taille |
| **Noms** | Donne un nom à une partie : mur, vitre, porte. Les autres logiciels la retrouvent |
| **Écart au splat** | Colore l'objet : bleu près du splat, rouge loin de lui |

Un clic choisit une surface plate entière. Avec un outil de sélection, entourez des facettes, puis ++del++ les efface.

<!-- dev -->
La version DEV a quatre outils de plus, pour les [façades](facade.md) :

| Outil | Effet |
|---|---|
| **Aplatir** | Les murs, les toits et les sols deviennent des plans |
| **Aplatir ici** | Seulement le mur cliqué |
| **Arêtes nettes** | Une arête droite entre deux plans |
| **Aligner les fenêtres** | Des ouvertures rectangulaires, au même niveau |
<!-- /dev -->

## L'enregistrer

**Exporter…** écrit l'objet tel qu'il est montré, sous un nouveau nom. Le fichier ouvert n'est jamais remplacé.
