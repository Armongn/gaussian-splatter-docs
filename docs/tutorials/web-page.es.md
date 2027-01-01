---
icon: material/web
---


# Un splat en una página web

Primero [limpie](../clean.md) la escena y después use **Aligerar**, porque sus visitantes tendrán que descargarla. Que no pase de unas decenas de megabytes.

## En una página de su sitio { #site }

1. Presione **Exportar…** y elija **Carpeta para un sitio web**.
2. En **Reflejos**, **Ninguno, el archivo más pequeño** suele bastar.
3. Elija la carpeta y el nombre, y presione **Exportar**.
4. Presione **Copiar la línea**, abajo de la ventana.
5. Ponga toda la carpeta en su sitio, junto a su página.
6. Pegue la línea en la página, donde quiera que aparezca el splat:

```html
<iframe src="my-splat/index.html" title="my-splat" style="width: 100%; aspect-ratio: 16 / 9; border: 0" allow="fullscreen; xr-spatial-tracking" loading="lazy"></iframe>
```

La carpeta lo contiene todo: la vista 3D, el splat y una página de ejemplo que lo muestra. Nada se carga desde otro sitio. Para exportar otra vez la misma
escena, elija la misma carpeta: solo se reemplazan los archivos de la exportación, y los que usted agregó se quedan. En cambio, splatVincent no escribe en una carpeta con archivos que no haya creado él mismo.

!!! note "En su disco, la página queda vacía"
    Un navegador solo carga esta carpeta desde un sitio web. Para probarla sin un sitio, use el otro formato, que se describe abajo.

## Un solo archivo para enviar { #file }

1. Presione **Exportar…** y elija **.html, una página para abrir en un navegador**.
2. Haga doble clic en el archivo para probarlo.

Este archivo contiene la escena y su vista 3D, así que quien lo abre no tiene nada que instalar. Pesa un tercio más que la carpeta.
