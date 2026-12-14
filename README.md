# Ziguu · web

Landing de Ziguu. Es un sitio estático: un `index.html` y la carpeta `img/`. No necesita build ni dependencias.

## Publicar

Subí la carpeta tal cual a cualquier hosting estático (Nginx, Apache, Netlify, Vercel, Cloudflare Pages, S3, etc.) con `index.html` en la raíz. Todas las rutas internas son relativas, así que funciona en la raíz del dominio o en una subcarpeta.

Para verla en local: `python3 -m http.server` y abrir http://localhost:8000.

## Antes de publicar en el dominio final

En el `<head>` de `index.html`:

1. **URL absolutas**: `og:url`, `og:image` y `<link rel="canonical">` apuntan hoy a `https://web.temacy.com/ziguu/`. Cambialas por la URL final (la imagen OG tiene que ser una URL absoluta para que WhatsApp/LinkedIn la muestren).
2. **Indexación**: tiene `<meta name="robots" content="noindex">`. Sacalo cuando quieras que Google la indexe.

Ya incluye favicon (`img/favicon.png`, `img/apple-touch-icon.png`), meta description e imagen para compartir (`img/og-image.jpg`, 1200×630). Mantenelos siempre.

## Notas

- Las fuentes (Space Grotesk, Inter, JetBrains Mono) se cargan desde Google Fonts.
- Versión actual publicada en https://web.temacy.com/ziguu/ (repo `SoyMatiLucero/temacy-webs`, carpeta `ziguu/`).

## Correos transaccionales

Las plantillas de correo de la app están en `emails/` (ver `emails/README.md`). No forman parte de la landing: si subís la carpeta al hosting, podés excluir `emails/`.
