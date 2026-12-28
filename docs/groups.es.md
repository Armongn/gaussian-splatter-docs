---
icon: material/select-group
---

# Grupos

![Los grupos de un splat, a la derecha de la vista](images/groups.png){ .pc-shot }

Un grupo reúne los puntos de una cosa, como una puerta, un árbol o un mueble. Se puede ocultar, mover y exportar por separado.

## Hacer un grupo { #make-a-group }

1. [Seleccione los puntos](view.md#select-and-delete), o [un objeto entero con un clic](#whole).
2. Presione ++ctrl+g++. La lista de los grupos se abre a la derecha.

Un punto solo puede estar en un grupo. Los puntos que no están en ninguno están en **El resto**.

- **Un clic** en un grupo selecciona sus puntos. ++shift++ suma otro grupo, y ++ctrl++ lo quita.
- **El ojo** lo oculta. Con ++alt++, oculta todo lo demás.

Lo que está oculto no se selecciona, ni se borra, ni se exporta con lo demás.

## Clic derecho en un grupo { #right-click-a-group }

| Opción | Efecto |
|---|---|
| **Mostrar solo este** | Oculta todo lo demás |
| **Agregarle la selección**, **Quitarle la selección** | Cambia sus puntos |
| **Cambiar el nombre** | Le da otro nombre |
| **Agregar detalle solo a este grupo…** | [Lo afina](convert.md#group); lo demás no cambia |
| **Guardar como un splat aparte…** | Hace un splat nuevo solo con este grupo |
| **Exportar…** | Escribe [un archivo](export.md) solo con este grupo |
| **Combinar los grupos seleccionados** | Los convierte en un solo grupo, con el nombre del primero |
| **Deshacer el grupo** | Quita el grupo pero conserva sus puntos. ++ctrl+shift+g++ hace lo mismo |

## Seleccionar un objeto entero { #whole }

![Un objeto seleccionado con un clic](images/whole.png)

1. Presione **Objeto entero**, en el grupo **Limpieza** de la barra de abajo.
2. Haga clic en un árbol, una casa o una persona. La vista da la vuelta y luego el objeto se vuelve amarillo.
3. Si tomó demasiado, o muy poco, cámbielo con **Parte**, **Objeto** y **Conjunto**. ++shift++ + clic suma otro objeto, y ++ctrl++ + clic lo quita.
4. Presione **Hacer un grupo**.

## Mover, girar, cambiar el tamaño { #transformations }

Seleccione un grupo y presione ++t++, ++r++ o ++s++. Sin nada seleccionado, se mueve toda la escena.

La lista muestra entonces, debajo del nombre del grupo, su posición, su rotación y su tamaño. Puede cambiar un número, o borrarlo con la cruz para
dejar el grupo como estaba.

**Edición > Aplicar las transformaciones…** convierte la colocación actual en el nuevo punto de partida: los números vuelven a cero y nada se mueve.
En la misma ventana también puede quitar para siempre los puntos borrados, lo que hace más ligero el splat.

## Agregar otro splat { #import }

**Importar un splat…**, arriba de la lista o con un clic derecho en la vista, agrega otro splat a este, como grupo. Un splat de la misma escena llega a
su lugar exacto, y cualquier otro, al centro de la vista. Después puede colocarlo con ++t++, ++r++ y ++s++. El archivo importado no cambia.
