---
icon: material/office-building-outline
---

# Fachada

!!! note "Con la próxima versión"
    Las herramientas descritas aquí todavía no están en la versión que puede descargar. Llegan con la próxima.

![Una fachada exportada, con su textura](images/facade-angle.jpg)

El splat de un edificio puede convertirse en un objeto 3D limpio, con muros planos, bordes nítidos y vidrios hundidos. Es la base que se necesita para
el video mapping, o para trabajar el edificio en un programa 3D.

## Lo que cambia { #what-it-changes }

Sin la casilla **Fachada**, la malla sigue cada irregularidad del splat: el muro ondula, y los vidrios y las plantas le hacen agujeros. Con ella, el muro
es plano, y cada ventana o puerta es un rectángulo hundido. Ambos objetos quedan exactamente en el mismo lugar.

Arrastre la línea para comparar:

<div class="compare" style="--at: 50%">
  <img src="../../images/facade-before.jpg" alt="Sin la casilla Fachada: un muro ondulado, ventanas con agujeros">
  <img src="../../images/facade-after.jpg" alt="Con la casilla Fachada: un muro plano y trece aberturas limpias, en el mismo lugar">
  <span class="compare-left">Sin</span>
  <span class="compare-right">Con</span>
  <input type="range" min="0" max="100" value="50" step="0.5" aria-label="Comparar sin y con la casilla Fachada" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

La malla sigue el muro: cuadrados regulares, y un borde recto alrededor de cada ventana.

<div class="compare" style="--at: 45%">
  <img src="../../images/facade-mesh-before.jpg" alt="La malla de cerca, sin la casilla Fachada: caras torcidas alrededor de las ventanas">
  <img src="../../images/facade-mesh.jpg" alt="La malla de cerca, con la casilla Fachada: una cuadrícula regular y bordes rectos">
  <span class="compare-left">Sin</span>
  <span class="compare-right">Con</span>
  <input type="range" min="0" max="100" value="45" step="0.5" aria-label="Comparar la malla sin y con la casilla Fachada" oninput="this.parentNode.style.setProperty('--at', this.value + '%')">
</div>

## Filmar el edificio { #film-the-building }

Camine a lo largo de la fachada, de frente a ella, y luego fílmela en diagonal desde cada una de sus dos esquinas. Un muro visto desde un solo lugar
queda borroso. Conserve siempre en la imagen buena parte de lo que ya se veía: avance despacio y no gire en el mismo lugar.

Un cielo nublado es mejor que el sol: no deja sombras duras en la textura y hay menos reflejos en los vidrios.

Lo que la cámara no vio, como la parte alta del techo cuando se filma desde el suelo, no quedará limpio.

Lo demás es igual que para cualquier splat: vea [Filmar bien](film.md).

## Preparar el splat { #prepare-the-splat }

1. [Convierta](convert.md) el video.
2. Enderece la escena: use [**Enderezar**](measure.md#put-it-upright-and-in-place), o **Alinear el suelo o un muro** con tres puntos del muro.
3. Dele [su tamaño real](measure.md#set-the-real-size): basta la altura de una puerta.
4. Conserve solo el edificio: ponga [una caja](view.md#inside) a su alrededor, presione **Exterior** y luego ++del++. Recorte los árboles y los arbustos
   que lo tocan.

!!! tip "Su splat completo se queda"
    ++ctrl+shift+s++ guarda la fachada sola con otro nombre. El original nunca cambia.

## Exportar { #export }

1. Presione **Exportar…** y elija `.fbx` o `.obj`, malla.
2. Marque **Fachada: muros planos, bordes nítidos, vidrios hundidos**.
3. Ajuste lo demás y presione **Exportar**.

| Ajuste | Para una fachada |
|---|---|
| **Caras** | 50 000 bastan: un muro plano no necesita más |
| **Textura** | 4k, u 8k para una proyección grande |
| **Colores** | **De las imágenes** |
| **Caras regulares de cuatro lados** | Marcada, para deformar el muro con un mapa de desplazamiento |
| **Relieve y rugosidad estimada** | Marcada, para volver a encontrar las piedras bajo una luz 3D |

En la textura, toda la fachada es una sola imagen recta, con las ventanas, lo que facilita retocarla en un programa de imágenes.

![La fachada de frente, con su textura: muros, contraventanas y ventanas en una sola imagen](images/facade-texture.jpg)

## Lo que queda por hacer a mano { #what-is-left-to-do-by-hand }

![La misma fachada sin su textura: los trozos sueltos se ven al pie del muro, a lo largo de la canaleta y en las buhardillas](images/facade-side.jpg)

- **Lo que sobresale del muro**, como la canaleta, las plantas o una maceta, se convierte en trozos sueltos delante de él. Rodéelos con [una herramienta
  de selección](objects.md) y presione ++del++.
- **Un agujero** puede quedar donde una planta tapó el muro por completo.
- **El techo** es plano, y su contorno se detiene donde la cámara dejó de verlo. Los lados de las buhardillas quedan irregulares.
- **Una fachada curva**, o con un relieve profundo, no se reconoce. La exportación se lo dice y hace la malla de siempre.
