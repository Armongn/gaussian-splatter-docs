---
icon: material/office-building-outline
dev: true
---

# Façade

![La façade avec sa texture](images/dev-facade-texture.jpg)

Un splat de bâtiment peut devenir un objet 3D propre, avec des murs plats, des arêtes nettes et les vitres en retrait. C'est la base qu'il
faut pour du vidéo mapping ou pour reprendre le bâtiment dans un logiciel 3D.

## Ce que ça change

Sans la case **Façade**, le maillage suit chaque bosse du splat : le mur ondule, et le verre et la vigne y font des trous.

![Sans la case Façade : un mur qui ondule, des fenêtres trouées](images/dev-facade-before.jpg)

Avec cette case, le mur est plat, et chaque fenêtre ou porte est un rectangle en retrait.

![Avec la case Façade : un mur plat, dix ouvertures nettes](images/dev-facade-after.jpg)

## Filmer le bâtiment

- Marchez le long de la façade, de face, puis revenez par les deux angles. Un mur vu d'un seul endroit reste mou.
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

## Ce qui reste à la main

![La même façade, vue de biais](images/dev-facade-side.jpg)

- **Le toit et les lucarnes** sont étirés là où la caméra ne les a pas vus.
- **Le pied du mur**, caché par l'herbe ou les plantes, garde des morceaux à effacer.
- **Une façade courbe**, ou très en relief, n'est pas reconnue. L'export vous le dit, et fait alors le maillage habituel.
