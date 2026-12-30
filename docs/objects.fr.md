---
icon: material/cube-outline
---

# Objets 3D

![Un objet 3D et sa texture](images/object.png){ .pc-shot }

Pour emporter votre scène dans Blender, Unreal ou un autre logiciel 3D, il vous faut un objet 3D : une surface faite de facettes, avec une texture.

## En faire un

Si le splat est ouvert, appuyez sur **Exporter…**, puis choisissez `.obj` ou `.fbx`. Tous [les réglages](export.md#maillage) sont expliqués à la page sur
l'export.

Si vous partez d'une vidéo, vous pouvez sauter cette étape : choisissez l'objet dans l'onglet **Sources**, sous **Convertir en**, et
[la conversion le fabrique](convert.md#objet) à la fin.

## Le regarder

L'objet se trouve dans la liste, sous son splat. Avec **Fichier > Ouvrir un splat ou un objet 3D…**, vous pouvez aussi en ouvrir un fait ailleurs, du moment
que c'est un `.obj` ou un `.fbx`.

Pour voir si l'objet est proche du splat dont il vient, servez-vous de **Ce qui est montré** : vous passez de l'un à l'autre, au même endroit, ce qui permet de
les comparer.

**Affichage de l'objet** montre sa texture, son maillage, les deux, ou sa profondeur en noir et blanc. ++shift+1++ à ++shift+4++ font la même chose au
clavier. Le [flou d'objectif](view.md#effets) et [l'image à enregistrer](view.md#image) marchent ici comme sur un splat.

## Le nettoyer { #nettoyer }

![Les outils d'un objet 3D](images/object-tools.png)

Quand un objet est ouvert, la barre du bas a d'autres outils. Vous pouvez tous les essayer : chacun montre son résultat avant que vous appuyiez sur
**Appliquer**, et ++ctrl+z++ revient en arrière.

| Outil | Effet |
|---|---|
| **Petits morceaux** | Efface ce qui flotte sans être attaché au reste |
| **Facettes gardées (%)** | Réduit le nombre de facettes, surtout là où l'objet est plat. La texture est ensuite reposée dessus |
| **Carrés plus fins** | Découpe les facettes en carrés réguliers, sans changer la forme |
| **Taille des trous** | Bouche les trous jusqu'à cette taille |
| **Noms** | Donne un nom à une partie, comme un mur, une vitre ou une porte. Les autres logiciels le retrouvent |
| **Écart au splat** | Colore l'objet : bleu près du splat, rouge loin de lui |

Ce que les outils ont laissé, vous pouvez l'effacer à la main. Cliquez pour choisir une surface plate entière, ou entourez des facettes avec un outil de
sélection, puis appuyez sur ++del++.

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

Attention à ++ctrl+s++ et à **Enregistrer** : ils écrivent l'objet à la place de son fichier, et la version précédente est remplacée. ++ctrl+z++ marche encore
ensuite.

Si vous tenez à garder cette version précédente, choisissez plutôt **Exporter…**. L'objet est écrit sous un nouveau nom, et le fichier ouvert reste comme il
est.
