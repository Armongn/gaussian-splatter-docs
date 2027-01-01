---
icon: material/cube-scan
---

# Convertir

![La pestaña Fuentes](images/convert.png){ .pc-shot }

Un video da un splat. Una carpeta de fotos también, e incluso una sola foto. Todo empieza en la pestaña **Fuentes**.

1. Suelte videos, fotos o una carpeta en el recuadro de la izquierda.
2. Marque lo que quiere convertir.
3. Elija **Baja**, **Media** o **Alta**. El tiempo previsto aparece debajo de cada una.
4. Presione **Convertir**. La pestaña **Cola** muestra el avance en porcentaje.

La imagen de la derecha se vuelve más nítida a medida que se calcula la escena. Puede ampliarla con la rueda.

Empiece con **Baja**: si la escena es buena, después puede [agregarle detalle](#add-detail).

| Calidad | Para |
|---|---|
| Baja | Comprobar en unos minutos que el video sirve |
| Media | La mayoría de las escenas |
| Alta | Una escena grande, o una que verá muy de cerca |

## Un objeto 3D directamente { #object }

En **Convertir en**, elija **Un objeto 3D (.obj)** o **(.fbx)** en lugar de **Un splat**. La conversión termina entonces haciendo la malla y
su textura, lo que toma de uno a tres minutos más.

**Ajustes…** abre [los ajustes del objeto](export.md#mesh). Si la casilla **Conservar también el splat** no está marcada, al final solo queda el
objeto. Si el objeto no se puede hacer, el splat se conserva.

Después puede [ver el objeto 3D y limpiarlo](objects.md).

## Poner en pausa y reanudar { #pause-and-resume }

**Pausa** libera la tarjeta gráfica y conserva todo lo ya calculado. **Reanudar** sigue desde ahí, aunque haya cerrado la aplicación entre
tanto.

## Terminar antes { #stop }

Si el splat ya es suficientemente bueno, **Terminar aquí y conservarlo** acaba la conversión en ese momento, con un breve acabado. Más tarde, un
clic derecho en ese splat le permite **continuar** en calidad media o alta desde donde se detuvo.

Se conserva lo último que la aplicación guardó; lo hace con regularidad. Deje el puntero sobre el botón: indica de qué paso se trata y cuánto
falta para que el splat esté listo.

## Mientras calcula { #while }

Se puede trabajar de dos maneras. Se elige una debajo de las calidades, y puede cambiarla cuando quiera.

Con **Ver cómo se construye el splat**, aparece una imagen nueva cada pocos segundos, y la vista 3D sigue abierta. Con **Terminar lo más rápido
posible**, toda la tarjeta gráfica se dedica al cálculo, sin imagen ni vista 3D hasta el final.

## La cola { #queue }

![La pestaña Cola](images/queue.png)

La pestaña **Cola** muestra todo lo que se está calculando (conversiones, detalle que se agrega, exportaciones) y después lo que acaba de
terminar.

Arrastre una línea para cambiar el orden, o haga clic en su cruz para quitarla. **Convertir**, en la línea de una fuente, la pone antes que todas las
demás.

La pestaña misma indica el avance de toda la cola: **62 % · 3/4** significa que va en la tercera conversión de cuatro.

**Cancelar la cola** quita todo lo que espera. Nada de lo ya calculado se pierde, y **Recuperar la cola**, en el mensaje que aparece, la trae de
regreso.

## Agregar detalle { #add-detail }

1. Haga clic derecho en un splat de la lista.
2. Elija **Agregar detalle a todo el splat** y luego la calidad.

El entrenamiento sigue desde ese splat con imágenes más grandes, y las posiciones de la cámara no se vuelven a calcular. El primer splat se
queda en la lista.

Si el menú dice **(desde el principio)**, ese splat no conservó sus tomas, así que se rehace toda la conversión.

Debajo de la vista 3D, una banda muestra el avance. **Detener** libera la tarjeta gráfica y conserva lo hecho. Al final, el nuevo splat se abre
solo, visto desde donde usted estaba.

### Solo en un grupo { #group }

Puede afinar una sola cosa, como una puerta, sin cambiar el resto del splat.

1. Selecciónela con una herramienta o [con un clic](groups.md#whole).
2. Elija **Edición > Agregar detalle solo a la selección…**. La selección se convierte en un [grupo](groups.md). Si ya tiene un grupo, haga clic
   derecho en él y elija **Agregar detalle solo a este grupo…**.
3. La ventana nombra el grupo y dice cuánto tardará, muchas veces menos de cinco minutos. Confirme.

La aplicación elige las imágenes que muestran esa cosa de cerca, y toma más del video cuando son muy pocas. La nueva versión del grupo ocupa
entonces el lugar de la anterior, que ++ctrl+z++ recupera.

### Solo en una parte del video { #part }

![Una parte del video elegida en la línea de tiempo](images/part.png)

1. En **Ver y editar**, presione **Cámara**: verá la escena a través de la cámara que la filmó.
2. Recorra el video hasta llegar a lo que no está bastante nítido y presione **Agregar detalle desde aquí**.
3. Ajuste la duración de la parte en la línea de tiempo. Un clic derecho agrega otra parte.
4. Presione **Aplicar**.

Solo recibe más detalle lo que muestra esa parte, así que bastan unos minutos.

En la línea de tiempo, unas rayas señalan los momentos del video que no encontraron su lugar en la escena: elija una parte junto a ellas. Si falla al
agregar el detalle, **Cambiar…** vuelve a abrir sus ajustes.

### Quedarse dentro de lo que conservó { #stay-inside-what-you-kept }

Si borró una parte del splat, la ventana ofrece **Quedarse dentro de lo que conservé**, ya marcado. Cada punto va entonces a lo que queda, y el
fondo no regresa. Hay dos maneras de fijar el límite:

- **La forma exacta**: nada vuelve a crecer donde usted borró.
- **Una caja recta**: ajústela en la vista 3D con **Mover**, **Girar** y **Cambiar el tamaño**, y presione **Agregar el detalle**. Lo que había borrado dentro de la caja puede volver.

## Convertir otra vez { #again }

Si vuelve a convertir una escena en mejor calidad, sus modificaciones pasan al nuevo splat: lo que eliminó, sus grupos, su posición, sus colores y
el tamaño de la escena.

- **Reemplazar** envía después el splat anterior a la papelera.
- **Conservar los dos** lo deja en la lista, con un número.

Si los dos splats no coinciden, el anterior se conserva siempre, con sus modificaciones, y la aplicación se lo indica.

## Una foto, o unas cuantas { #photos }

Una sola foto da una escena con profundidad, justo frente a usted: puede asomarse, pero no rodearla. De dos a nueve fotos tomadas a un paso de
distancia dan más. El cálculo tarda alrededor de un minuto.

Un clic derecho en un conjunto de fotos permite **agregar imágenes**, incluso de otra carpeta, y **sacar** algunas. Los archivos se quedan donde
están. Después, convierta de nuevo el conjunto.

Una foto que no se puede leer, porque está vacía o dañada, se deja fuera y se muestra su nombre. Las demás se convierten.

Las fotos tomadas aquí y allá, en días distintos o con teléfonos distintos, no siempre encajan a la primera. En conjuntos de hasta 100 fotos, la
aplicación las compara entonces con más cuidado, lo que toma unos 5 minutos más para 40 fotos. Las que aun así no encajan se dejan fuera, y se
muestran sus nombres.

Si quiere rodear todo un tema, mejor fílmelo.

## El cielo { #sky }

En una escena filmada al aire libre, el cielo se pone muy atrás, en lugar de flotar como una bruma alrededor del tema. Si no lo quiere, desmarque
**Ajustes avanzados > Poner el cielo muy detrás de la escena**.

## Quitar de la lista { #remove }

Haga clic derecho en un splat y elija **Quitar de la lista**. Ya no se muestra, pero sus archivos se quedan. **Archivo > Volver a poner en la
lista** lo trae de regreso.

## Archivos aceptados { #files-accepted }

- Videos: `.mp4`, `.mov`, `.m4v`, `.mkv`, `.avi`, `.webm`, `.mts`, `.m2ts`, `.insv`, `.wmv`, `.3gp`.
- Fotos: `.jpg`, `.png`, `.heic`, `.webp`, `.tif`, `.bmp`, `.avif`.
- Los paquetes `.zip` de [splatVincent Camera](phone.md).
