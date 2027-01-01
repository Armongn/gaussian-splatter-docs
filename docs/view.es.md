---
icon: material/rotate-orbit
---

# Ver y editar

![La pestaña Ver y editar](images/view.png){ .pc-shot }

Recorra la escena, seleccione lo que estorba y bórrelo. La barra de abajo tiene las herramientas, en cuatro grupos: historial, selección,
colocación y limpieza. A la izquierda, la lista muestra una imagen pequeña de cada splat. En una ventana angosta, los botones de arriba solo
muestran su icono: deje el puntero sobre uno para leer qué hace.

## Moverse { #move-around }

| Gesto | Efecto |
|---|---|
| Botón central | Desplazar |
| Rueda, o Alt + botón derecho | Zoom |
| Alt + botón izquierdo | Girar alrededor |
| Doble clic | Girar alrededor de ese punto |
| Clic y luego ++period++ o ++f++ | Acercarse a lo que está bajo el puntero y girar a su alrededor |

Un splat se abre en la parte que más se filmó. ++shift+f++ regresa a esa vista. Mientras la aplicación siga abierta, cada escena vuelve como la
dejó.

El teclado numérico funciona como en Blender: 1 muestra la escena de frente, 3 de lado y 7 desde arriba, y 5 pone o quita la perspectiva. Vea
[la lista completa](shortcuts.md).

**Ortográfica** quita la perspectiva, para poder comparar longitudes. Se conserva al girar.

## Cambiar lo que se muestra { #display }

![Las cuatro maneras de ver una misma escena](images/display.png)

De ++shift+1++ a ++shift+5++ se pasa de una a otra, en este orden:

| Vista | Muestra |
|---|---|
| **Splats** | La imagen final |
| **Puntos** | El centro de cada gaussiana |
| **Líneas** | Su mayor longitud |
| **Contornos** | Su borde |
| **Profundidad** | La distancia a la cámara, en blanco y negro |

**Tamaño** hace más grande o más fino lo que se dibuja. Una marca señala el tamaño normal: el control se engancha ahí al pasar, y el botón a su derecha regresa a él.
**Armónicos** va de 0, que muestra el color liso, a 3, que muestra todos los reflejos. Nada de esto cambia el archivo exportado.

**Ver > Histograma de los puntos** y **Ver > Colores y posición en números** abren dos paneles para un trabajo más fino.

## Desenfoque y profundidad { #effects }

![La misma vista con el desenfoque de objetivo y después en profundidad](images/effects.png)

El botón del ojo, a la derecha de la vista, abre las opciones de lo que se muestra. Los **Efectos** están hasta arriba. No cambian el splat, y la
cuadrícula se oculta mientras se muestra alguno.

**Desenfoque de objetivo** vuelve borroso lo que está más cerca o más lejos que el lugar nítido, como en una foto. Ajuste su **Intensidad** y luego
el lugar nítido:

- **Elegir en la vista**: haga clic en lo que debe quedar nítido. Si arrastra, la vista gira.
- **Distancia nítida**: escriba la distancia a la cámara.
- **Centro de la vista**: lo que está en el centro siempre queda nítido, incluso al moverse.

**Profundidad** muestra en blanco lo que está cerca y en negro lo que está lejos. Con **Automático**, los grises se adaptan a lo que usted ve. Sin
él, usted elige las dos distancias, **Blanco a** y **Negro a**. **Invertir** intercambia el blanco y el negro.

## Cuatro vistas { #four-views }

![Arriba, perspectiva, frente y lado a la vez](images/four.png)

**4 vistas**, o ++q++, muestra la escena desde arriba, en perspectiva, de frente y de lado. Las cuatro se mueven juntas, cada una con su propia
cuadrícula. Todas las herramientas funcionan en la vista que está bajo el puntero, lo que ayuda a seleccionar lo que flota sin tocar el tema.

## Volver a ver el video { #film }

**Cámara**, o el 0 del teclado numérico, muestra la escena como la filmó la cámara. ++space++ reproduce y pone en pausa.

En la línea de tiempo, la rueda amplía donde está el puntero, y un doble clic muestra otra vez todo el video. **−1** y **+1**, o las flechas
++left++ y ++right++, avanzan o retroceden una imagen.

El control **Video** pone la imagen del video encima del splat, justo donde se grabó: con 0 % se ve solo el splat, y con 100 %, solo el video.
Así se ve enseguida lo que le falta al splat.

**Agregar detalle desde aquí** vuelve más nítida [una parte del video](convert.md#part).

## Seleccionar y borrar { #select-and-delete }

1. Elija una herramienta de selección en la barra de abajo: rectángulo, círculo, lazo, polígono, color, esfera o caja.
2. Rodee los puntos.
3. Presione ++del++.

El grupo **Modo de selección**, junto a las herramientas, dice qué hace la siguiente selección: reemplazar la anterior, sumarse a ella o quitarle
puntos. ++shift++ suma y ++ctrl++ quita, solo por una selección. Con el último botón también se selecciona lo que está oculto detrás.

- **El cuentagotas** elige un color. **Distancia al color** dice hasta dónde alejarse de él: en 0 solo se toma el color exacto, y más arriba también
  los colores parecidos.
- **Objeto entero** toma [un árbol, una casa o una persona](groups.md#whole) con un clic.

++h++ oculta la selección, y ++shift+h++ vuelve a mostrar todo. Para convertir una selección en [grupo](groups.md), presione ++ctrl+g++.

Con un **clic derecho en la vista**, sin mover el mouse, hay dos opciones más. **Exportar la selección…** escribe [un archivo](export.md) solo con esos
puntos, y el splat no cambia. **Importar un splat…** agrega [otro splat](groups.md#import) a este.

++ctrl+z++ recupera los puntos que acaba de borrar. **Edición > Recuperar todos los puntos borrados** los trae a todos de regreso, incluso mucho
después.

### Con una caja o una esfera { #inside }

![Una caja alrededor del tema, con el exterior elegido](images/inside.png)

Es la mejor manera de conservar un tema y quitar todo lo que lo rodea.

1. Elija **Caja** o **Esfera** en la barra de abajo.
2. Colóquela: ++t++ la mueve, ++r++ gira la caja y ++s++ cambia su tamaño. También puede [escribir o arrastrar los números](shortcuts.md#numbers).
3. Presione **Interior** o **Exterior**. Los puntos de ese lado quedan seleccionados y se vuelven amarillos. Si mueve la caja, la selección la sigue.
4. Presione **Borrar** o ++del++.

Para seleccionar con varias cajas, elija **Añadir** en el grupo **Modo de selección** y presione **Interior** en cada lugar donde ponga la caja.

## Guardar una imagen { #picture }

![La banda de la imagen, abajo de la vista](images/picture.png)

1. Encuadre la vista, con lo que quiera mostrar y los efectos que quiera.
2. Presione **Imagen…**, arriba a la derecha.
3. Elija **PNG** o **JPEG** y luego el tamaño: el de la vista, dos o cuatro veces más grande.
4. Presione **Guardar…**.

La imagen muestra lo mismo que la vista, sin la cuadrícula ni las herramientas. En un PNG, **Fondo transparente** deja transparente lo que está
vacío. Sobre un fondo negro, sus bordes más claros pueden verse un poco más oscuros. No se puede elegir un tamaño demasiado grande para la tarjeta gráfica.

## La imagen en la lista { #the-picture-in-the-list }

Cada splat recibe una imagen pequeña la primera vez que se abre. Para elegirla usted, presione **Miniatura**, encuadre la vista en el cuadro y
presione **Tomar la imagen**.

## Clic derecho en la lista { #list-menu }

| Opción | Lo que hace |
| --- | --- |
| **Cambiar el nombre…**, **Duplicar** | Otro nombre, o una copia para hacer una prueba |
| **Volver al splat original…** | Olvida sus cambios y devuelve el splat tal como se convirtió |
| **Abrir la versión completa** | Con los puntos muy lejanos que la conversión quita por sí sola |
| **Mostrar en el Explorador** | Abre su carpeta |
| **Quitar de la lista** | Lo oculta aquí sin borrar nada. **Archivo > Volver a poner en la lista** lo trae de vuelta |
| **Mover a la papelera…** | Borra el splat, que todavía puede recuperar |

## Su trabajo se conserva { #your-work-is-kept }

++ctrl+s++ guarda el proyecto junto al splat, en un archivo `.gsproj`. El splat original nunca cambia. ++ctrl+shift+s++ guarda una copia con otro
nombre.

Un splat borrado va a la papelera de reciclaje de Windows. Con **Archivo > Mostrar la papelera**, o ++f8++, puede recuperarlo o borrarlo
definitivamente.

Vea también: [todos los atajos](shortcuts.md).
