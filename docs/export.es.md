---
icon: material/export-variant
---

# Exportar

1. Presione **Exportar…**, o ++ctrl+shift+e++.
2. Elija el formato y la carpeta.

| Formato | Para |
|---|---|
| `.ply` | Todos los programas de splats. El archivo más pesado |
| `.sog` | La web: un archivo mucho más pequeño |
| `.spz` | Un archivo pequeño, para los programas que lo leen |
| `.html` | [Una página para abrir en un navegador](tutorials/web-page.md), con su propia vista 3D: un solo archivo para enviar |
| Carpeta para un sitio web | [Mostrar el splat en una página de su sitio](tutorials/web-page.md#site) |
| `.obj` o `.fbx`, malla | [Un objeto 3D con su textura](#mesh), para Blender, Unreal y otros |
| `.fbx`, cámara | Solo el movimiento de la cámara que filmó, para un programa 3D |

En **Contenido**, elija todo el splat, lo que se muestra, [la selección](view.md#select-and-delete) o un solo [grupo](groups.md). Los puntos borrados
no se exportan, pero el tamaño y la posición que usted dio se conservan.

Si uno de los archivos de la exportación, incluso su textura, ya está en la carpeta, **Exportar** se convierte en **Reemplazar**: nada se reemplaza sin
que usted lo sepa. Si una exportación falla o se detiene, los archivos que estaban ahí se quedan como estaban.

La pestaña [Cola](convert.md#queue) guarda la lista de las exportaciones, con su carpeta.

## Una malla con su textura { #mesh }

El splat se convierte en una superficie hecha de caras, con una sola imagen de textura. Tarda de uno a tres minutos, y mientras tanto usted puede seguir
trabajando.

| Ajuste | Efecto |
|---|---|
| **Caras** | De 5 000, muy ligero, a 500 000, muy pesado |
| **Textura** | De 1k a 8k, cuadrada |
| **Colores** | **De las imágenes**, más nítidos, o **Del splat** |
| **Redondeo** | Suaviza la superficie, poco o mucho |
| **Caras regulares de cuatro lados** | Marcada: cuadrados, más fáciles de editar. Sin marcar: triángulos, más juntos donde la forma es compleja |
| **Relieve y rugosidad estimada** | Dos imágenes más, para que el objeto reaccione a la luz. La rugosidad es una estimación |

En el objeto, el eje Y apunta hacia arriba. El objeto está en metros en cuanto se conoce su [tamaño real](measure.md#set-the-real-size), y la ventana le
avisa cuando no se conoce. El cielo y lo que la cámara no vio se dejan fuera.

Siguiente: [ver el objeto y limpiarlo](objects.md). También puede [hacerlo directamente desde un video](convert.md#object).
