---
icon: material/broom
---

# Limpiar

![Antes de limpiar](images/before.png){ .pc-shot }

Un splat recién hecho suele flotar en una bruma de puntos sueltos. **Limpiar** los quita mientras usted mira.

1. Presione **Limpiar**, la escoba del grupo **Limpieza**, en la barra de abajo.
2. Presione **Automático**, o mueva usted mismo el control de lo que deba irse. En 0, un control no quita nada. La vista muestra el resultado de
   inmediato.
3. Presione **Aplicar**.

![La banda de Limpiar](images/clean.png)

| Control | Quita |
|---|---|
| **Aislados** | Los puntos que no tienen casi nada alrededor |
| **Overdraw conservado** | En el extremo izquierdo, lo que cuelga en el vacío. En el derecho, los puntos amontonados, para un archivo más ligero |
| **Fuera de contexto (cielo, bruma)** | Lo que flota lejos de todo lo que las imágenes pudieron medir |
| **Muy borrosos** | Los puntos demasiado grandes para mostrar algún detalle |

**Fuera de contexto** solo aparece en los splats que conservaron sus tomas.

Para cada control, **Automático** busca el ajuste más fuerte que deja la escena como se filmó. Tarda unos segundos, y nada se quita hasta que usted
presiona **Aplicar**.

!!! tip "Mire antes de aplicar"
    Un muro liso o un vidrio puede irse con **Muy borrosos** y **Fuera de contexto**. Si aparecen agujeros en el suelo o en un muro, baje el control, hasta 0 si hace falta. ++ctrl+z++ recupera todo.

Para conservar solo el tema, quite todo lo que está [fuera de una caja o una esfera](view.md#inside). Lo que quede por quitar se puede seleccionar a
mano, y las [cuatro vistas](view.md#four-views) ayudan mucho.

## Aligerar { #lighten }

**Aligerar**, junto a **Limpiar**, conserva menos puntos, para un archivo más pequeño. La vista sigue el control, y la banda dice cuánto pesará el
archivo.

## Solo una parte { #only-a-part }

Cuando hay puntos seleccionados, **Limpiar** y **Aligerar** solo tocan esos. La banda dice entonces **Quitar de la selección**.

## Conservar un muro { #wall }

![Un muro encontrado con un clic](images/wall.png)

1. Presione **Muro**, en el mismo grupo, y haga clic en un muro.
2. Ajuste **Profundidad conservada** lo suficiente para incluir sus ventanas y los marcos.
3. Presione **Delante** o **Detrás** para seleccionar lo que no es el muro, y luego ++del++.

**Derecho, de frente** gira toda la escena para que el muro quede vertical y de cara a usted en la vista de frente.
