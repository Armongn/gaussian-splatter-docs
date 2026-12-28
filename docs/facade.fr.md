---
icon: material/office-building-outline
dev: true
---

# Façade

![Une façade exportée, avec sa texture](images/dev-facade-angle.jpg)

Un splat de bâtiment peut devenir un objet 3D propre, avec des murs plats, des arêtes nettes et les vitres en retrait. C'est la base qu'il
faut pour du vidéo mapping ou pour reprendre le bâtiment dans un logiciel 3D.

## Ce que ça change

Sans la case **Façade**, le maillage suit chaque bosse du splat : le mur ondule, et les vitres et les plantes y font des trous.
Avec elle, le mur est plat, et chaque fenêtre ou porte est un rectangle en retrait. Les deux objets restent exactement au même endroit.

Faites glisser la limite pour comparer :

<div class="compare" style="--at: 50%">
  <img src="../../images/dev-facade-before.jpg" alt="Sans la case Façade : un mur qui ondule, des fenêtres trouées">
  <img src="../../images/dev-facade-after.jpg" alt="Avec la case Façade : un mur plat et treize ouvertures nettes, au même endroit">
  <span class="compare-left">Sans</span>
  <span class="compare-right">Avec</span>
  <input type="range" min="0" max="100" value="50" step="0.5" aria-label="Comparer sans et avec la case Façade" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

Le maillage suit le mur : des carrés réguliers, et une arête droite autour de chaque fenêtre.

<div class="compare" style="--at: 45%">
  <img src="../../images/dev-facade-mesh-before.jpg" alt="Le maillage de près, sans la case Façade : des facettes tordues autour des fenêtres">
  <img src="../../images/dev-facade-mesh.jpg" alt="Le maillage de près, avec la case Façade : une grille régulière et des bords droits">
  <span class="compare-left">Sans</span>
  <span class="compare-right">Avec</span>
  <input type="range" min="0" max="100" value="45" step="0.5" aria-label="Comparer le maillage sans et avec la case Façade" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

## Filmer le bâtiment

- Marchez le long de la façade, de face, puis filmez-la de biais depuis chacun de ses deux angles. Un mur vu d'un seul endroit reste mou.
- Gardez toujours dans l'image une grande partie de ce qui s'y trouvait déjà : avancez doucement, sans tourner sur place.
- Un temps couvert vaut mieux que le soleil : il n'y a pas d'ombre dure dans la texture, et moins de reflets dans les vitres.
- Ce que la caméra n'a pas vu, comme le haut du toit quand vous filmez depuis le sol, ne sera pas propre.

Le reste est comme pour n'importe quel splat : voir [Bien filmer](film.md).

## Préparer le splat

1. [Convertissez](convert.md) la vidéo.
2. Redressez la scène : utilisez [**Remettre droit**](measure.md#la-redresser-et-la-placer), ou **Aligner le sol ou un mur** avec trois points du mur.
3. Donnez [sa vraie taille](measure.md#donner-la-vraie-taille) : la hauteur d'une porte suffit.
4. Ne gardez que le bâtiment : placez [une boîte](view.md#interieur) autour de lui, appuyez sur **Extérieur**, puis ++del++. Coupez les arbres et
   les buissons qui le touchent.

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

Dans la texture, la façade entière tient en une seule image droite, fenêtres comprises, ce qui permet de la retoucher facilement dans un
logiciel d'image.

![La façade de face, avec sa texture : murs, volets et fenêtres dans une seule image](images/dev-facade-texture.jpg)

## Ce qui reste à la main

![La même façade sans sa texture : les morceaux à part se voient au pied du mur, à la gouttière et aux lucarnes](images/dev-facade-side.jpg)

- **Ce qui dépasse du mur**, comme la gouttière, les plantes ou un pot de fleurs, forme des morceaux à part, posés devant. Entourez-les avec
  [un outil de sélection](objects.md), puis appuyez sur ++del++.
- **Un trou** peut rester là où une plante cachait complètement le mur.
- **Le toit** est plat, et son contour s'arrête là où la caméra ne l'a plus vu. Les côtés des lucarnes restent grossiers.
- **Une façade courbe**, ou très en relief, n'est pas reconnue. L'export vous le dit, et fait alors le maillage habituel.
