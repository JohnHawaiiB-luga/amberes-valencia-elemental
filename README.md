# Valencia Elemental · Amberes 2026

Sitio digital de la exposición **AMBERES · Una respiración en 16 tiempos**, perteneciente a **Valencia Elemental**, de **Begoña Arlin**.

## Proyecto

La experiencia web documenta la selección de 16 obras presentada en Amberes y mantiene visible la estructura completa de **Valencia Elemental · 32 obras**. El recorrido principal se organiza como una única respiración en dieciséis tiempos.

La web funciona como acompañamiento editorial y curatorial de la exposición. Las visualizaciones digitales no sustituyen la obra física ni constituyen documentación técnica de producción o impresión.

## Sitio público

Dominio de producción:

- `https://valenciaelemental.begonaarlin.art/`

Acceso directo a las 16 fichas digitales:

- `#tiempo-01` → La luz de la Albufera
- `#tiempo-02` → Naranjos de Valencia
- `#tiempo-03` → Azulejos de mi tierra
- `#tiempo-04` → Capazo en el Mercado
- `#tiempo-05` → Patio en Penumbra
- `#tiempo-06` → Sombra de Persiana
- `#tiempo-07` → Atardecer en el Carmen
- `#tiempo-08` → Calle del Atardecer
- `#tiempo-09` → Chispa sobre la ciudad
- `#tiempo-10` → Rostro de ninot
- `#tiempo-11` → Pólvora
- `#tiempo-12` → Después del humo
- `#tiempo-13` → Paseo marítimo
- `#tiempo-14` → Suelo hidráulico antiguo
- `#tiempo-15` → Puerto en la niebla
- `#tiempo-16` → Mar de invierno

La portada general es la raíz del dominio y será el destino del QR general de la exposición.

## Arquitectura

Sitio estático, sin framework ni backend:

- `index.html` — experiencia editorial y navegación completa.
- `assets/` — imágenes web optimizadas de la colección.
- `favicon.svg` y `icon-*.png` — identidad de navegador y dispositivos.
- `site.webmanifest` — metadatos de instalación y apariencia.
- `robots.txt` y `sitemap.xml` — indexación básica.
- `404.html` — salida segura para rutas inexistentes.
- `CNAME` — dominio personalizado de GitHub Pages.
- `.nojekyll` — publicación estática directa sin transformación de Jekyll.

## Accesibilidad y UX

La interfaz incorpora navegación por teclado, estados de foco visibles, navegación móvil, objetivos táctiles mínimos en controles principales, enlace para saltar al contenido, reducción de movimiento cuando el sistema lo solicita y semántica de navegación/landmark compatible con lectores de pantalla.

El diseño se mantiene deliberadamente sobrio: papel, tinta, acento burdeos y dorado envejecido, con prioridad sobre la obra y la lectura curatorial.

## Derechos de autor

**Obra artística, imágenes, textos curatoriales e identidad: © Begoña Arlin · 2026. Todos los derechos reservados.**

Este repositorio es público únicamente para servir el sitio web. La publicación del código o de los recursos gráficos en GitHub **no concede licencia para reutilizar, reproducir, distribuir, modificar, entrenar modelos, comercializar o volver a publicar las obras o imágenes**.

No se incluye una licencia open-source para los recursos artísticos.

## Despliegue

El sitio se publica mediante **GitHub Pages** desde la rama `main`, raíz `/`, con dominio personalizado:

`valenciaelemental.begonaarlin.art`

El DNS del subdominio debe resolver mediante CNAME al host de GitHub Pages correspondiente a la cuenta que publica el repositorio. HTTPS debe permanecer forzado una vez que GitHub valide el DNS y emita el certificado.

Los QR impresos deben generarse únicamente contra la URL HTTPS definitiva y después de verificar los 16 fragmentos `#tiempo-01` … `#tiempo-16` y la portada general.
