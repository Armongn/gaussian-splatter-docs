---
icon: material/cube-outline
---

# Objets 3D

![Un objet 3D et sa texture](images/object.png){ .pc-shot }

Un objet 3D est une surface faite de facettes, avec une texture : c'est ce que lisent Blender, Unreal et les autres logiciels 3D.

## En faire un

- Depuis un splat ouvert : appuyez sur **Exporter…**, puis choisissez `.obj` ou `.fbx`. Voir [les réglages](export.md#maillage).
- Directement depuis une vidéo : choisissez-le dans l'onglet **Sources**, sous **Convertir en**. Voir [Convertir](convert.md#objet).

## Le regarder

Vous pouvez l'ouvrir depuis la liste, où il se trouve sous son splat, ou avec **Fichier > Ouvrir un splat ou un objet 3D…**. Tous les `.obj`
et `.fbx` conviennent, même faits ailleurs.

- **Ce qui est montré** passe de l'objet au splat dont il vient, au même endroit, pour que vous puissiez les comparer.
- **Affichage de l'objet** montre sa texture, son maillage, les deux, ou sa profondeur en noir et blanc. ++shift+1++ à ++shift+4++ passent
  de l'un à l'autre.
- Le [flou d'objectif](view.md#effets) et [l'image à enregistrer](view.md#image) marchent aussi sur un objet.

## Le nettoyer { #nettoyer }

![Les outils d'un objet 3D](images/object-tools.png)

Quand un objet est ouvert, la barre du bas a d'autres outils. Chaque outil montre son résultat avant que vous appuyiez sur **Appliquer**, et
++ctrl+z++ revient en arrière.

| Outil | Effet |
|---|---|
| **Petits morceaux** | Efface ce qui flotte sans être attaché au reste |
| **Facettes gardées (%)** | Réduit le nombre de facettes, surtout là où l'objet est plat. La texture est ensuite reposée dessus |
| **Carrés plus fins** | Découpe les facettes en carrés réguliers, sans changer la forme |
| **Taille des trous** | Bouche les trous jusqu'à cette taille |
| **Noms** | Donne un nom à une partie, comme un mur, une vitre ou une porte. Les autres logiciels le retrouvent |
| **Écart au splat** | Colore l'objet : bleu près du splat, rouge loin de lui |

Un clic choisit une surface plate entière. Vous pouvez aussi entourer des facettes avec un outil de sélection, puis appuyer sur ++del++ pour
les effacer.

<!-- dev -->
La version DEV a quatre outils de plus, pour les [façades](facade.md) :

| Outil | Effet |
|---|---|
| **Aplatir** | Transforme les murs, les toits et les sols en plans |
| **Aplatir ici** | Fait la même chose, mais seulement sur le mur cliqué |
| **Arêtes nettes** | Fait une arête droite entre deux plans |
| **Aligner les fenêtres** | Rend les ouvertures rectangulaires et les met au même niveau |
<!-- /dev -->

## L'enregistrer

++ctrl+s++, ou **Enregistrer**, écrit l'objet à la place de son fichier : la version précédente est remplacée. ++ctrl+z++ marche encore ensuite.

**Exporter…** l'écrit sous un nouveau nom, et laisse le fichier ouvert comme il est.
