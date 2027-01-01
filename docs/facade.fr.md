---
icon: material/office-building-outline
---

# Façade

!!! note "Avec la prochaine version"
    Les outils décrits ici ne sont pas encore dans la version à télécharger. Ils arrivent avec la prochaine.

![Une façade exportée, avec sa texture](images/facade-angle.jpg)

Vous avez filmé un bâtiment, et vous voulez vous en servir pour du vidéo mapping ou le reprendre dans un logiciel 3D. Un splat ne suffit pas
pour cela : il vous faut un objet 3D propre, avec des murs plats, des arêtes nettes et les vitres en retrait. Cette page explique comment
l'obtenir.

## Ce que ça change

D'habitude, le maillage suit chaque bosse du splat. Le mur ondule, et les vitres et les plantes y font des trous. Cochez la case **Façade**, et
le mur est plat, et chaque fenêtre ou porte est un rectangle en retrait. Les deux objets restent exactement au même endroit.

Faites glisser la limite pour comparer :

<div class="compare" style="--at: 50%">
  <img src="../../images/facade-before.jpg" alt="Sans la case Façade : un mur qui ondule, des fenêtres trouées">
  <img src="../../images/facade-after.jpg" alt="Avec la case Façade : un mur plat et treize ouvertures nettes, au même endroit">
  <span class="compare-left">Sans</span>
  <span class="compare-right">Avec</span>
  <input type="range" min="0" max="100" value="50" step="0.5" aria-label="Comparer sans et avec la case Façade" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

Le maillage lui-même est plus soigné. Il suit le mur en carrés réguliers, avec une arête droite autour de chaque fenêtre.

<div class="compare" style="--at: 45%">
  <img src="../../images/facade-mesh-before.jpg" alt="Le maillage de près, sans la case Façade : des facettes tordues autour des fenêtres">
  <img src="../../images/facade-mesh.jpg" alt="Le maillage de près, avec la case Façade : une grille régulière et des bords droits">
  <span class="compare-left">Sans</span>
  <span class="compare-right">Avec</span>
  <input type="range" min="0" max="100" value="45" step="0.5" aria-label="Comparer le maillage sans et avec la case Façade" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

## Filmer le bâtiment

Marchez le long de la façade, de face, puis filmez-la de biais depuis chacun de ses deux angles. Un mur vu d'un seul endroit reste mou. Avancez
doucement, sans tourner sur place, pour qu'une grande partie de ce qui était déjà dans l'image y reste toujours.

Si vous pouvez choisir le jour, un temps couvert vaut mieux que le soleil : il n'y a pas d'ombre dure dans la texture, et moins de reflets dans
les vitres.

Ce que la caméra n'a pas vu ne sera pas propre. Quand vous filmez depuis le sol, c'est souvent le haut du toit.

Pour le reste, une façade se filme comme n'importe quel sujet, et [Bien filmer](film.md) vous dit comment.

## Préparer le splat

1. [Convertissez](convert.md) la vidéo.
2. Redressez la scène, avec [**Remettre droit**](measure.md#la-redresser-et-la-placer), ou avec **Aligner le sol ou un mur** et trois points du
   mur.
3. Donnez [sa vraie taille](measure.md#donner-la-vraie-taille). La hauteur d'une porte suffit.
4. Ne gardez que le bâtiment : placez [une boîte](view.md#interieur) autour de lui, appuyez sur **Extérieur**, puis ++del++. Coupez les arbres
   et les buissons qui le touchent.

!!! tip "Votre splat entier reste là"
    ++ctrl+shift+s++ enregistre la façade seule sous un autre nom. L'original n'est jamais modifié.

## Exporter

1. Appuyez sur **Exporter…** et choisissez `.fbx` ou `.obj`, maillage.
2. Cochez **Façade : murs plats, arêtes nettes, vitres en retrait**.
3. Réglez le reste, puis appuyez sur **Exporter**.

| Réglage | Pour une façade |
|---|---|
| **Facettes** | 50 000 suffisent : un mur plat n'en demande pas plus |
| **Texture** | 4k, ou 8k pour projeter en grand |
| **Couleurs** | **Des photos** |
| **Facettes à quatre côtés, régulières** | Coché, pour déformer le mur avec une carte de déplacement |
| **Relief et rugosité estimée** | Coché, pour retrouver les pierres sous une lumière 3D |

La texture montre toute la façade en une seule image droite, fenêtres comprises. Il est donc facile de la retoucher dans un logiciel d'image.

![La façade de face, avec sa texture : murs, volets et fenêtres dans une seule image](images/facade-texture.jpg)

## Ce qui reste à la main

![La même façade sans sa texture : les morceaux à part se voient au pied du mur, à la gouttière et aux lucarnes](images/facade-side.jpg)

Tout n'est pas automatique. Voici ce qu'il vous restera peut-être à reprendre.

- **Ce qui dépasse du mur**, comme la gouttière, les plantes ou un pot de fleurs, forme des morceaux à part, posés devant. Pour les retirer,
  entourez-les avec [un outil de sélection](objects.md), puis appuyez sur ++del++.
- **Un trou** peut rester là où une plante cachait complètement le mur.
- **Le toit** est plat, et son contour s'arrête là où la caméra ne l'a plus vu. Les côtés des lucarnes restent grossiers.
- **Une façade courbe**, ou très en relief, n'est pas reconnue. L'export vous le dit, et fait alors le maillage habituel.
