# Web de Huertas Films

## Qué es
Web personal de filmmaking. Publicada con GitHub Pages
desde la rama main. Todo lo que llega a main se publica.
Dominio propio: https://huertasfilms.com (archivo CNAME; DNS en Cloudflare,
registros A a GitHub Pages y www como CNAME a niteedo.github.io).

## Estructura
- index.html: página principal
- img/trabajos/<proyecto>/: fotogramas de cada trabajo, en JPG
  (frame-NN.jpg a 1920 px y frame-NN-thumb.jpg a 800 px).
  Los originales están en E:\PROYECTO HUERTAS FILMS\STILLS\<PROYECTO>;
  no subas los PNG originales (pesan 11–17 MB cada uno).
  Sin capturas propias se usan los fotogramas automáticos de YouTube
  (i.ytimg.com/vi/<id>/maxres1-3.jpg), recortados para quitar subtítulos.
- img/: favicon-32.png, apple-touch-icon.png y og-image.jpg (vista previa
  al compartir), generados desde E:\PROYECTO HUERTAS FILMS\HUERTAS FILMS LOGO BLANCO.png.
- Los vídeos se reproducen en la ventana flotante (youtube-nocookie) solo
  en la web publicada; abriendo index.html en local enlazan a YouTube.
- video/: reel de portada (+ .jpg de póster), 10,29 s, sin audio. Mantener cada
  MP4 por debajo de ~3 MB.
  - reel-vertical.mp4 720x1280 (móvil): de E:\PROYECTO HUERTAS FILMS\ARKANO -
    LEVANTAR HIERRO - PROMO REEL.mov, cortando antes del cartel final.
  - reel-horizontal.mp4 1920x1080 (ordenador, logo centrado encima): los mismos planos sacados del máster
    E:\PROYECTO HUERTAS FILMS\Videos\ARKANO - LEVANTAR HIERRO VERSION FINAL 3
    SEPTIEMBRE.mov (4K, 24 fps): fotogramas 1548–1582 + 1002–1213.
- Para probar en local con vídeo, usar un servidor (python -m http.server),
  no abrir el archivo directamente.
- 404.html: página de error con estética de rodaje (rutas absolutas /img/...).
- robots.txt y sitemap.xml: actualizar lastmod del sitemap al cambiar la web.
- index.html lleva datos estructurados (JSON-LD en el <head>): el negocio y un
  VideoObject por cada trabajo. Al añadir un trabajo, añadir también su VideoObject.
- Cada trabajo (<article class="work" data-category="...">) tiene ficha con
  estreno, visualizaciones y rol solo si es seguro (p. ej. "Shot by" en el
  título). La cifra va en <dd data-views="ID_DE_YOUTUBE">: la actualiza a diario
  scripts/sync_visualizaciones.py (.github/workflows/visualizaciones.yml), junto
  con el total de la franja "Han confiado en mí" (data-views-total). Al añadir un
  trabajo, poner su data-views y añadir el artista a esa franja. El filtro por categorías aparece solo
  cuando hay 2 o más categorías distintas.
- La vista previa al pasar el ratón usa los fotogramas -thumb de cada trabajo.
- Tarifas (#tarifas): packs de videoclip Básico 300 / Pro 450 / Premium 650 €
  (precios decididos por mí; lo que incluye cada pack sale de la tabla antigua) y
  fotografía de eventos 150 € + IVA (hasta 2 h). Referencia:
  E:\PROYECTO HUERTAS FILMS\Tarifario_Maestro_Huertas_Films_2026.pdf.
  Ese PDF es interno: no subirlo ni
  publicar el presupuesto de jardinería, kilometraje, urgencias ni las otras
  tarifas antiguas (corporativo, One Shot, interiorismo) sin que yo lo pida.
- Reservas: los botones Reservar (menú, servicios y tarifas) abren la ventana
  #booking con un calendario propio: días pasados y ocupados bloqueados, el día
  elegido se añade al mensaje de WhatsApp. El botón flotante y Contacto van
  directos a WhatsApp.
- data/disponibilidad.json: días ocupados (solo fechas). Lo genera
  scripts/sync_disponibilidad.py desde el calendario público de Google
  "Disponibilidad Huertas Films" (solo libre/ocupado), y lo ejecuta cada hora
  .github/workflows/disponibilidad.yml, que hace commit en main si cambia.
  Haz git pull antes de trabajar: las dos tareas automáticas hacen commits en main.
- video/verticales/: vídeos verticales bajo los trabajos (576x1024, con audio,
  < 3 MB cada uno, + .jpg de póster). Originales en
  E:\PROYECTO HUERTAS FILMS\VIDEOS\VERTICAL. Se reproducen en silencio al
  verse; cada uno tiene botón de sonido.
- (añade aquí carpetas como css/ cuando existan)

## Estilo
- Estética cinematográfica, minimalista, fondo oscuro.
- Textos en español, tono cercano y profesional.
- HTML y CSS sin frameworks salvo que yo lo pida.

## Reglas de trabajo
- Explícame el plan antes de hacer cambios grandes.
- No hagas push sin preguntarme.
- Commits pequeños con mensajes claros en español.
