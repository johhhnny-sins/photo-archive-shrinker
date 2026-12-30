# Photo Archive Shrinker: comprime una carpeta de fotos JPG, con opción de deshacer

![Una foto antigua de una moto delante de las palabras Photo Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · **Español** · [العربية](README.ar.md) · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Photo Archive Shrinker reduce a cerca de un tercio las fotos JPG que ya entregaste, para que tu archivo ocupe menos. Usa el codificador jpegli de Google en tu propio PC con Windows. Conserva el tamaño en píxeles, los datos EXIF, las valoraciones y el perfil de color, y mueve cada original a una carpeta aparte.

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="Descargar para Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Deja una propina" height="46"></a>
</p>

**Por qué esta**

- **Deshacer para toda la carpeta**: los originales se apartan y un comando los devuelve
- **Rápida y compacta**: 1,6 veces más rápida que Caesium en mi prueba, con archivos un 10% más pequeños a una calidad medida casi igual
- **Segura por defecto**: primero simula y conserva los datos EXIF

> [!NOTE]
> **Versión inicial (0.1).** Compara algunas muestras al 100 % antes de reducir un archivo entero.

![Demostración: Photo Archive Shrinker](images/demo.gif)

## Qué se ha probado

| Configuración | Resultado |
| --- | --- |
| 90 fotos editadas, Nikon Z 6II, 24 megapíxeles | De 0,75 GB a 0,20 GB en 14 segundos. Los metadatos no cambiaron y, al deshacer, los archivos volvieron idénticos. |
| 36.606 fotos entregadas, con mi script anterior y los mismos ajustes del codificador | De 148,7 GB a 39,4 GB, sin errores |
| Fotos de otras cámaras | Sin probar |

## Qué hace

- Busca en todas las subcarpetas los JPG guardados con calidad muy alta.
- Los vuelve a guardar con calidad 80. Al compararlos al 100 %, me costó mucho ver la diferencia.
- Omite las fotos que ya son pequeñas, así que nunca las comprime dos veces.
- Omite los archivos dañados, las fotos en movimiento y las que no bajarían al menos un 10 %.

## Requisitos y dependencias

| Qué | ¿Obligatorio? | Cómo conseguirlo |
| --- | --- | --- |
| Windows 10 / 11 | Sí | Probado en Windows 11 |
| cjpegli 0.11.2 | Sí | Incluido en el ZIP. Si usas el código, `get-cjpegli.ps1` lo descarga de la versión oficial de libjxl (52 MB). |
| Espacio libre | Sí | Alrededor de un tercio de lo que ocupan las fotos, hasta que borres los originales |
| Python 3.11+ | No | Solo para ejecutar el código: Python 3.11 o posterior. El ZIP no lo necesita. |

## Inicio rápido

![Cuatro pasos: comparar, simular, reducir y deshacer](images/steps.png)

1. Descarga el ZIP, extráelo y abre **shrink.exe**.
2. Arrastra la carpeta de fotos a la ventana y pulsa Intro. Este primer recuento no cambia nada.
3. Escribe `YES` para reducir las fotos.
4. Revisa el resultado. Cuando estés conforme, borra tú la carpeta `_originals`: solo entonces se libera el espacio.

## Qué protege tus datos

- Los originales pasan a `<carpeta>_originals`. La herramienta nunca los borra.
- `--undo` los devuelve a su sitio. Si editaste una foto después de reducirla, no la toca.
- Puedes parar cuando quieras y volver a ejecutarla para continuar.
- No se sube nada a internet.

## Línea de comandos

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## Úsalo con Claude Code, Codex u otra IA de terminal

[`AGENTS.md`](AGENTS.md) le indica al agente cómo trabajar de forma segura. Abre tu herramienta en la carpeta clonada y pega:

> Lee AGENTS.md. Ejecuta la simulación, explícame el resultado y pregúntame antes de cambiar nada.

## Comparación con otras herramientas

| Herramienta | Precio | Descarga para Windows |
|---|---|---|
| **Photo Archive Shrinker** | **Gratis** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | Gratis | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | $59, sin descuentos | – |

Comprobado el 30 de diciembre de 2026. Caesium y JPEGmini tienen ventana y admiten más formatos. Photo Archive Shrinker está pensado para archivos JPG completos: aparta los originales y un solo comando los devuelve.

Prueba de velocidad: 40 fotos de 24 megapíxeles, 340 MB. Photo Archive Shrinker tardó 4,9 s y generó 40 MB. Caesium (línea de comandos 1.5.0, calidad 83) tardó 7,6 s y generó 44 MB, con una calidad casi igual medida con SSIMULACRA2. AMD Ryzen 5 5600X, Windows 11.

## Preguntas frecuentes

**¿Se pierde calidad?** Sí, un poco: la compresión JPG no se puede revertir. Guarda los originales de las fotos que vayas a imprimir en grande o a editar de nuevo.

**¿Por qué no tengo más espacio en el disco?** Los originales siguen ahí. El espacio se libera cuando revisas las fotos y borras la carpeta `_originals`.

**¿Funciona con archivos RAW?** No, solo con JPG.

**¿Puedo elegir la calidad?** Sí, de `--quality 60` a `95`. El valor predeterminado es 80.

## Más herramientas gratuitas

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.es.md): Copia tarjetas SD a dos discos y verifica cada archivo
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.es.md): Exposición y balance de blancos por lotes en Lightroom Classic, aprendidos de tus propias ediciones
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.es.md): Encuentra las fotos RAW que nunca exportaste y las aparta
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.es.md): Copia fotos de un móvil Android al PC por USB, con verificación
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.es.md): Desactiva el bloatware de Android por ADB, sin root y reversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.es.md): Libera memoria en un televisor LG webOS con root
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.es.md): Convierte la radio extranjera en texto en tu PC, con un servidor MCP para Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.es.md): Guarda en Git el historial de tus páginas y entradas de WordPress

## Contribuir

Abre un [issue](../../issues) con el modelo de tu cámara, el programa que exportó el JPG y el mensaje que apareció. No publiques fotos de clientes.

¿Tienes una pregunta o una idea? Escríbela en [Discussions](../../discussions).

## Licencia

[PolyForm Noncommercial 1.0.0](LICENSE). Gratis, también para tus propios trabajos de foto y vídeo pagados. Si quieres venderlo, ofrecerlo como servicio o incluirlo en un producto comercial, pregunta antes en un [issue](../../issues). Proyecto independiente, sin relación con Google, Adobe, Nikon. Úsalo bajo tu propia responsabilidad. El ZIP incluye cjpegli, de libjxl, con su propia licencia BSD.

El banner usa dos fotos de Pixabay ([foto principal](https://pixabay.com/photos/bike-porto-portugal-3875191/), [pulgar hacia arriba](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), que siguen sujetas a la [licencia de contenido de Pixabay](https://pixabay.com/service/license-summary/).
