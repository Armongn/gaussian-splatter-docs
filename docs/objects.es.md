---
icon: material/cube-outline
---

# Objetos 3D

![Un objeto 3D y su textura](images/object.png){ .pc-shot }

Un objeto 3D es una superficie hecha de caras, con una textura: es lo que leen Blender, Unreal y otros programas 3D.

## Hacer uno { #make-one }

- Desde un splat abierto: presione **Exportar…** y elija `.obj` o `.fbx`. Vea [los ajustes](export.md#mesh).
- Directamente desde un video: elíjalo en la pestaña **Fuentes**, en **Convertir en**. Vea [Convertir](convert.md#object).

## Verlo { #look-at-it }

Puede abrirlo desde la lista, donde está debajo de su splat, o con **Archivo > Abrir un splat o un objeto 3D…**. Sirve cualquier `.obj` o `.fbx`,
incluso uno hecho con otro programa.

- **Lo que se muestra** pasa del objeto al splat de donde viene, en el mismo lugar, para que pueda compararlos.
- **Cómo se muestra el objeto** enseña su textura, su malla, ambas, o su profundidad en blanco y negro. De ++shift+1++ a ++shift+4++ se pasa de una a
  otra.
- El [desenfoque de objetivo](view.md#effects) y [guardar una imagen](view.md#picture) también funcionan con un objeto.

## Limpiarlo { #clean }

![Las herramientas de un objeto 3D](images/object-tools.png)

Cuando hay un objeto abierto, la barra de abajo tiene otras herramientas. Cada una muestra su resultado antes de que usted presione **Aplicar**, y
++ctrl+z++ regresa un paso.

| Herramienta | Efecto |
|---|---|
| **Trozos pequeños** | Borra lo que flota sin estar unido al resto |
| **Caras conservadas (%)** | Reduce el número de caras, sobre todo donde el objeto es plano. Después se le vuelve a poner la textura |
| **Cuadrados más finos** | Corta las caras en cuadrados regulares, sin cambiar la forma |
| **Tamaño de los agujeros** | Cierra los agujeros hasta ese tamaño |
| **Nombres** | Da un nombre a una parte, como un muro, un vidrio o una puerta. Los otros programas lo encuentran |
| **Distancia al splat** | Colorea el objeto: azul cerca del splat, rojo lejos de él |

Un clic elige toda una superficie plana. También puede rodear caras con una herramienta de selección y presionar ++del++ para borrarlas.

<!-- dev -->
La versión DEV tiene cuatro herramientas más, para las [fachadas](facade.md):

| Herramienta | Efecto |
|---|---|
| **Aplanar** | Convierte muros, techos y suelos en planos |
| **Aplanar aquí** | Hace lo mismo, pero solo en el muro donde usted hace clic |
| **Aristas nítidas** | Hace una arista recta entre dos planos |
| **Alinear las ventanas** | Vuelve rectangulares las aberturas y las pone a la misma altura |
<!-- /dev -->

## Guardarlo { #save-it }

++ctrl+s++, o **Guardar**, escribe el objeto sobre su propio archivo: la versión anterior se reemplaza. ++ctrl+z++ sigue funcionando después.

**Exportar…** lo escribe con un nombre nuevo y deja el archivo abierto como está.
